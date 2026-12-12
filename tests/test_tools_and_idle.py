from __future__ import annotations

import json
from datetime import UTC, datetime

import pytest

from voice_agent.idle import IDLE_GOODBYE_VI, IDLE_PROMPT_VI, IdleHandler
from voice_agent.tools import SCHEDULE_PATH, get_class_schedule, make_schedule_handler
from voice_agent.transcript import TranscriptLogger, read_transcript


def test_project_schedule_json_has_all_seven_days():
    result = get_class_schedule("cả tuần", schedule_path=SCHEDULE_PATH)
    assert result["found"] is True
    assert len(result["schedule"]) == 7
    assert all(day["classes"] for day in result["schedule"])


def test_schedule_resolves_aliases_and_relative_days():
    # 2026-12-12 là Thứ Bảy (weekday() == 5)
    saturday = datetime(2026, 12, 12, 10, 0)
    assert get_class_schedule("hôm nay", now=saturday)["day"] == "Thứ Bảy"
    assert get_class_schedule("ngày mai", now=saturday)["day"] == "Chủ Nhật"
    assert get_class_schedule("t2")["day"] == "Thứ Hai"
    assert get_class_schedule("Thứ 5")["day"] == "Thứ Năm"
    assert get_class_schedule("CN")["day"] == "Chủ Nhật"


def test_schedule_unknown_day_returns_not_found():
    result = get_class_schedule("thứ tám")
    assert result["found"] is False
    assert "valid_days" in result


def test_schedule_relative_day_uses_vietnam_timezone():
    # 18:00 UTC Saturday is 01:00 Sunday in Vietnam.
    instant = datetime(2026, 12, 12, 18, tzinfo=UTC)
    assert get_class_schedule("hôm nay", now=instant)["day"] == "Chủ Nhật"
    assert get_class_schedule("ngày mai", now=instant)["day"] == "Thứ Hai"


@pytest.mark.parametrize("content", [None, "{broken", "[]", '{"thu hai": {}}'])
def test_schedule_unavailable_returns_structured_failure(tmp_path, content):
    path = tmp_path / "schedule.json"
    if content is not None:
        path.write_text(content, encoding="utf-8")
    result = get_class_schedule("thứ hai", schedule_path=path)
    assert result["found"] is False
    assert result["reason"] == "schedule_unavailable"


def test_schedule_empty_day_is_valid_without_classes(tmp_path):
    path = tmp_path / "schedule.json"
    path.write_text(json.dumps({"thu hai": {"label": "Thứ Hai", "classes": []}}))
    result = get_class_schedule("thứ hai", schedule_path=path)
    assert result == {"found": True, "day": "Thứ Hai", "classes": []}


async def test_schedule_handler_records_tool_evidence(tmp_path):
    transcript = TranscriptLogger("tools", log_dir=tmp_path)
    results = []

    class Params:
        arguments = {"day": "thứ hai"}

        @staticmethod
        async def result_callback(result):
            results.append(result)

    await make_schedule_handler(transcript=transcript)(Params())
    row = read_transcript(transcript.path)[0]
    assert row["role"] == "tool"
    assert row["text"] == "get_class_schedule"
    assert row["arguments"] == Params.arguments
    assert row["result"] == results[0]


def test_real_club_directory_resolves_accents_and_partial_names():
    from voice_agent.tools import get_club_info

    result = get_club_info("xuan dieu")
    assert result["found"] is True
    assert result["clubs"][0]["address"] == "51 Xuân Diệu, Tây Hồ, Hà Nội"
    assert result["clubs"][0]["phone"] == "02473020888"
    assert result["source_url"] == "https://elitefitness.com.vn/club/"
    assert len(get_club_info("Đà Nẵng")["clubs"]) == 1
    assert len(get_club_info("tất cả")["clubs"]) == 11
    assert get_club_info("không tồn tại")["found"] is False


async def test_club_handler_logs_evidence_and_returns_failure_for_missing_file(tmp_path):
    from voice_agent.tools import make_club_handler

    transcript = TranscriptLogger("club", log_dir=tmp_path)
    results = []

    class Params:
        arguments = {"club": "Xuân Diệu"}

        @staticmethod
        async def result_callback(result):
            results.append(result)

    await make_club_handler(tmp_path / "missing.json", transcript=transcript)(Params())
    assert results[0]["found"] is False
    assert results[0]["reason"] == "club_directory_unavailable"
    assert read_transcript(transcript.path)[0]["text"] == "get_club_info"


async def test_schedule_handler_callback():
    captured = {}

    class Params:
        arguments = {"day": "thứ 2"}

        @staticmethod
        async def result_callback(result):
            captured.update(result)

    await make_schedule_handler()(Params())
    assert captured["found"] is True
    assert captured["day"] == "Thứ Hai"
    assert len(captured["classes"]) >= 1


def test_idle_handler_prompts_then_ends_and_resets():
    idle = IdleHandler()
    msg1, end1 = idle.next_action()
    assert msg1 == IDLE_PROMPT_VI and end1 is False

    msg2, end2 = idle.next_action()
    assert msg2 == IDLE_GOODBYE_VI and end2 is True

    idle.reset()
    msg3, end3 = idle.next_action()
    assert msg3 == IDLE_PROMPT_VI and end3 is False
