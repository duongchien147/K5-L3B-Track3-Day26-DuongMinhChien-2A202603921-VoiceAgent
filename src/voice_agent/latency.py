"""Đo độ trễ tự động (UserStoppedSpeakingFrame -> BotStartedSpeakingFrame) và thống kê."""

from __future__ import annotations

import glob
import math
import time
from collections.abc import Iterable
from pathlib import Path

from loguru import logger
from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed

from .transcript import TranscriptLogger, read_transcript


def _frame_time_secs(timestamp_ns: int) -> float:
    """Chuyển timestamp nanosecond của Pipecat sang giây; fallback về monotonic."""
    if timestamp_ns > 0:
        return timestamp_ns / 1_000_000_000
    return time.monotonic()


class TurnLatencyObserver(BaseObserver):
    """Ghi latency từ lúc người dùng ngừng nói đến lúc bot bắt đầu phát tiếng vào JSONL."""

    def __init__(self, transcript: TranscriptLogger, **kwargs):
        super().__init__(observe_every_push=False, **kwargs)
        self._transcript = transcript
        self._user_stopped_at: float | None = None

    def clear_pending_turn(self) -> None:
        """Không đo một câu nhắc idle như thể đó là câu trả lời cho người dùng."""
        self._user_stopped_at = None

    async def on_push_frame(self, data: FramePushed) -> None:
        if not data.first_push:
            return
        frame = data.frame
        if isinstance(frame, UserStartedSpeakingFrame):
            self._user_stopped_at = None
        elif isinstance(frame, UserStoppedSpeakingFrame):
            self._user_stopped_at = _frame_time_secs(data.timestamp)
        elif isinstance(frame, BotStartedSpeakingFrame) and self._user_stopped_at is not None:
            bot_started_at = _frame_time_secs(data.timestamp)
            latency_s = max(0.0, round(bot_started_at - self._user_stopped_at, 3))
            self._user_stopped_at = None
            self._transcript.write("latency", f"{latency_s:.3f}s", latency_s=latency_s)
            logger.info("Turn latency: {:.3f}s", latency_s)


def expand_log_paths(patterns: Iterable[str]) -> list[Path]:
    """Mở rộng glob pattern (cần trên Windows PowerShell vì shell không tự expand ``*``)."""
    paths: list[Path] = []
    seen: set[Path] = set()
    for pattern in patterns:
        matched = sorted(glob.glob(pattern))
        if not matched:
            raise ValueError(f"Không tìm thấy transcript: {pattern}")
        candidates = [Path(m) for m in matched] if matched else [Path(pattern)]
        for p in candidates:
            resolved = p.resolve()
            if p.is_file() and resolved not in seen:
                seen.add(resolved)
                paths.append(p)
    return paths


def extract_latencies(paths: Iterable[Path]) -> list[float]:
    """Đọc các giá trị ``latency_s`` từ danh sách file transcript JSONL."""
    values: list[float] = []
    for path in paths:
        for row in read_transcript(path):
            if row.get("role") == "latency" and _valid_latency(row.get("latency_s")):
                values.append(float(row["latency_s"]))
    return values


def _percentile(sorted_vals: list[float], p: float) -> float:
    """Tính phân vị thứ ``p`` (0..100) bằng nội suy tuyến tính."""
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    pos = (len(sorted_vals) - 1) * (p / 100.0)
    lo = int(pos)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = pos - lo
    return sorted_vals[lo] + frac * (sorted_vals[hi] - sorted_vals[lo])


def summarize_latencies(values: list[float]) -> dict[str, float | int]:
    """Tóm tắt số lượt, min, trung bình, p90 và max (đơn vị giây)."""
    if not values:
        raise ValueError("Chưa có dữ liệu latency nào")
    if not all(_valid_latency(value) for value in values):
        raise ValueError("Latency phải là số hữu hạn không âm")
    ordered = sorted(values)
    return {
        "count": len(ordered),
        "min": round(ordered[0], 3),
        "avg": round(sum(ordered) / len(ordered), 3),
        "p90": round(_percentile(ordered, 90.0), 3),
        "max": round(ordered[-1], 3),
    }


def pair_turns(paths: Iterable[Path]) -> list[dict[str, object]]:
    """Ghép cặp câu hỏi người dùng, câu trả lời bot và latency tương ứng từ transcript."""
    turns: list[dict[str, object]] = []
    for path in paths:
        current: dict[str, object] | None = None
        for row in read_transcript(path):
            role = row.get("role")
            if role == "user":
                if current is not None:
                    turns.append(current)
                current = {
                    "session": row.get("session", path.stem),
                    "user": str(row.get("text", "")),
                    "assistant": "",
                    "latency_s": None,
                    "interrupted": False,
                }
            elif role == "latency" and current is not None and current["latency_s"] is None:
                val = row.get("latency_s")
                if _valid_latency(val):
                    current["latency_s"] = round(float(val), 3)
            elif (
                role == "assistant" and current is not None
                and not row.get("greeting") and not row.get("idle")
            ):
                text = str(row.get("text", ""))
                prev = str(current["assistant"])
                current["assistant"] = f"{prev} {text}".strip() if prev else text
                if row.get("interrupted"):
                    current["interrupted"] = True
        if current is not None:
            turns.append(current)
    return turns


def format_evaluation_markdown(turns: list[dict[str, object]]) -> str:
    """Định dạng danh sách lượt hội thoại thành bảng Markdown cho docs/EVALUATION.md."""
    lines = [
        "| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Latency (s) | Ghi chú |",
        "| --- | --- | --- | --- | ---: | --- |",
    ]
    for idx, turn in enumerate(turns, start=1):
        user_txt = _markdown_cell(turn["user"])
        bot_txt = _markdown_cell(turn["assistant"])
        lat = f"{turn['latency_s']:.3f}" if isinstance(turn["latency_s"], float) else "-"
        note = "Bị ngắt lời" if turn.get("interrupted") else ""
        lines.append(f"| {idx} | Chưa đối chiếu | {user_txt} | {bot_txt} | {lat} | {note} |")
    return "\n".join(lines)


def _valid_latency(value: object) -> bool:
    return (
        isinstance(value, (int, float)) and not isinstance(value, bool)
        and math.isfinite(value) and value >= 0
    )


def _markdown_cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\r\n", "\n").replace("\r", "\n").replace(
        "\n", "<br>"
    )
