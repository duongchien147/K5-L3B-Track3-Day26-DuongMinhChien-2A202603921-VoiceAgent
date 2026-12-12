from __future__ import annotations

import pytest
from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.processors.frame_processor import FrameDirection

from voice_agent.cli import main as cli_main
from voice_agent.latency import (
    TurnLatencyObserver,
    expand_log_paths,
    extract_latencies,
    format_evaluation_markdown,
    pair_turns,
    summarize_latencies,
)
from voice_agent.transcript import TranscriptLogger, read_transcript


def _push(frame, timestamp_ns: int, first_push: bool = True) -> FramePushed:
    return FramePushed(
        source=None,  # type: ignore[arg-type]
        destination=None,  # type: ignore[arg-type]
        frame=frame,
        direction=FrameDirection.DOWNSTREAM,
        timestamp=timestamp_ns,
        first_push=first_push,
    )


async def test_observer_records_turn_latency(tmp_path):
    transcript = TranscriptLogger("lat01", log_dir=tmp_path)
    observer = TurnLatencyObserver(transcript)

    # Greeting trước khi người dùng nói không được ghi nhận latency.
    await observer.on_push_frame(_push(BotStartedSpeakingFrame(), 500_000_000))
    assert not transcript.path.exists()

    # Lượt 1: dừng nói tại 1.000s, bot nói tại 2.450s -> 1.450s
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame(), 1_000_000_000))
    # Duplicate hop (first_push=False) bị bỏ qua.
    await observer.on_push_frame(_push(BotStartedSpeakingFrame(), 9_000_000_000, first_push=False))
    await observer.on_push_frame(_push(BotStartedSpeakingFrame(), 2_450_000_000))

    # Lượt 2: ngừng nói tại 5.000s, nhưng người dùng nói tiếp tại 5.200s, rồi ngừng tại 6.000s,
    # bot nói tại 7.125s -> 1.125s.
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame(), 5_000_000_000))
    await observer.on_push_frame(_push(UserStartedSpeakingFrame(), 5_200_000_000))
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame(), 6_000_000_000))
    await observer.on_push_frame(_push(BotStartedSpeakingFrame(), 7_125_000_000))

    rows = read_transcript(transcript.path)
    assert [r["role"] for r in rows] == ["latency", "latency"]
    assert [r["latency_s"] for r in rows] == [1.45, 1.125]


async def test_idle_prompt_is_not_counted_as_an_answer_latency(tmp_path):
    transcript = TranscriptLogger("idle-latency", log_dir=tmp_path)
    observer = TurnLatencyObserver(transcript)
    await observer.on_push_frame(_push(UserStoppedSpeakingFrame(), 1_000_000_000))
    observer.clear_pending_turn()
    await observer.on_push_frame(_push(BotStartedSpeakingFrame(), 21_000_000_000))
    assert not transcript.path.exists()


def test_summarize_latencies_computes_avg_and_p90():
    stats = summarize_latencies([1.0, 2.0, 3.0, 4.0, 5.0])
    assert stats == {"count": 5, "min": 1.0, "avg": 3.0, "p90": 4.6, "max": 5.0}


def test_cli_latency_reads_glob_and_prints_summary(tmp_path, capsys):
    t1 = TranscriptLogger("s1", log_dir=tmp_path)
    t1.write("assistant", "Xin chào", greeting=True)
    t1.write("user", "mở cửa mấy giờ")
    t1.write("latency", "1.200s", latency_s=1.2)
    t1.write("assistant", "Mở cửa từ 5 giờ 30 sáng.")
    t2 = TranscriptLogger("s2", log_dir=tmp_path)
    t2.write("user", "giá vé tháng")
    t2.write("latency", "2.000s", latency_s=2.0)
    t2.write("assistant", "Sáu trăm nghìn đồng mỗi tháng.", interrupted=True)

    pattern = str(tmp_path / "transcript-*.jsonl")
    paths = expand_log_paths([pattern])
    assert len(paths) == 2
    assert extract_latencies(paths) == [1.2, 2.0]

    code = cli_main(["latency", "--table", pattern])
    out = capsys.readouterr().out
    assert code == 0
    assert "avg=1.600s" in out
    assert "p90=1.920s" in out
    assert "| 1 | Chưa đối chiếu | mở cửa mấy giờ |" in out
    assert "| Bị ngắt lời |" in out


def test_cli_latency_fails_when_no_data(tmp_path, capsys):
    t1 = TranscriptLogger("empty", log_dir=tmp_path)
    t1.write("user", "xin chào")
    assert cli_main(["latency", str(t1.path)]) == 1
    assert cli_main(["latency", str(tmp_path / "missing-*.jsonl")]) == 1


@pytest.mark.parametrize("value", [-0.1, float("nan"), float("inf"), True])
def test_latency_rejects_invalid_measurements(tmp_path, value):
    log = TranscriptLogger("bad", log_dir=tmp_path)
    log.write("latency", "bad sample", latency_s=value)
    assert extract_latencies([log.path]) == []
    with pytest.raises(ValueError):
        summarize_latencies([value])


def test_pair_turns_excludes_idle_greetings_and_preserves_evidence(tmp_path):
    log = TranscriptLogger("qa", log_dir=tmp_path)
    log.write("user", "gia goi tap")
    log.write("assistant", "Chào bạn", greeting=True)
    log.write("assistant", "Sáu trăm nghìn đồng.")
    log.write("assistant", "Bạn còn ở đó không?", idle=True)
    log.write("assistant", "Tạm biệt!", idle=True, ending=True)
    turns = pair_turns([log.path])
    assert turns[0]["assistant"] == "Sáu trăm nghìn đồng."


def test_markdown_does_not_invent_spoken_question_and_escapes_cells():
    table = format_evaluation_markdown([
        {"user": "STT | text\nnext", "assistant": "a\r\nb", "latency_s": 1.2}
    ])
    assert "Chưa đối chiếu" in table
    assert "STT \\| text<br>next" in table
    assert "a<br>b" in table
    assert len(table.splitlines()) == 3


def test_expand_log_paths_rejects_partial_missing_inputs(tmp_path):
    log = TranscriptLogger("ok", log_dir=tmp_path)
    log.write("user", "hello")
    with pytest.raises(ValueError, match="missing"):
        expand_log_paths([str(log.path), str(tmp_path / "missing.jsonl")])
