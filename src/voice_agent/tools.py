"""Tool (function calling) mà LLM được phép gọi.

Logic tool viết thuần Python (``search_knowledge``) để test offline; phần adapter
cho Pipecat (``knowledge_tool_schema`` + ``make_knowledge_handler``) chỉ là lớp mỏng.
"""

from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from loguru import logger

from .config import PROJECT_ROOT, AgentConfig
from .knowledge import KnowledgeBase, normalize
from .transcript import TranscriptLogger

SEARCH_KNOWLEDGE = "search_knowledge"
GET_CLASS_SCHEDULE = "get_class_schedule"
GET_CLUB_INFO = "get_club_info"
CLUBS_PATH = PROJECT_ROOT / "knowledge" / "clubs.json"
SCHEDULE_PATH = PROJECT_ROOT / "knowledge" / "schedule.json"
VIETNAM_TZ = timezone(timedelta(hours=7))

_WEEKDAY_KEYS = (
    "thu hai",
    "thu ba",
    "thu tu",
    "thu nam",
    "thu sau",
    "thu bay",
    "chu nhat",
)

_DAY_ALIASES = {
    "thu 2": "thu hai",
    "t2": "thu hai",
    "monday": "thu hai",
    "thu 3": "thu ba",
    "t3": "thu ba",
    "tuesday": "thu ba",
    "thu 4": "thu tu",
    "t4": "thu tu",
    "wednesday": "thu tu",
    "thu 5": "thu nam",
    "t5": "thu nam",
    "thursday": "thu nam",
    "thu 6": "thu sau",
    "t6": "thu sau",
    "friday": "thu sau",
    "thu 7": "thu bay",
    "t7": "thu bay",
    "saturday": "thu bay",
    "cn": "chu nhat",
    "sunday": "chu nhat",
}


def search_knowledge(kb: KnowledgeBase, cfg: AgentConfig, query: str) -> dict[str, Any]:
    """Kết quả trả cho LLM. Luôn có ``found``; khi found=false không có dữ liệu để bịa."""
    query = (query or "").strip()
    if not query:
        return {"found": False, "reason": "empty_query", "results": []}
    hits = kb.search(query, top_k=cfg.kb_top_k, min_score=cfg.kb_min_score)
    return {
        "found": bool(hits),
        "query": query,
        "results": [h.as_dict() for h in hits],
    }


def _resolve_day_key(raw_day: str, now: datetime) -> str | None:
    norm = normalize(raw_day)
    if norm in {"", "hom nay", "today", "bay gio"}:
        return _WEEKDAY_KEYS[now.weekday()]
    if norm in {"ngay mai", "mai", "tomorrow"}:
        return _WEEKDAY_KEYS[(now + timedelta(days=1)).weekday()]
    if norm in {"ca tuan", "tuan nay", "all", "moi ngay"}:
        return "all"
    if norm in _WEEKDAY_KEYS:
        return norm
    return _DAY_ALIASES.get(norm)


def get_class_schedule(
    day: str | None = None,
    schedule_path: Path = SCHEDULE_PATH,
    now: datetime | None = None,
) -> dict[str, Any]:
    """Đọc lịch lớp Yoga, Zumba, Pilates, Aqua Fit theo ngày từ ``schedule.json``."""
    try:
        data = json.loads(Path(schedule_path).read_text(encoding="utf-8"))
        _validate_schedule(data)
    except (OSError, ValueError, UnicodeError):
        return {"found": False, "reason": "schedule_unavailable", "classes": []}
    ref_now = now or datetime.now(VIETNAM_TZ)
    if ref_now.tzinfo is not None:
        ref_now = ref_now.astimezone(VIETNAM_TZ)
    key = _resolve_day_key(day or "", ref_now)
    if key is None:
        return {
            "found": False,
            "day": day or "",
            "valid_days": [v["label"] for v in data.values()],
        }
    if key == "all":
        return {
            "found": True,
            "day": "Cả tuần",
            "schedule": [
                {"day": item["label"], "classes": item["classes"]} for item in data.values()
            ],
        }
    entry = data.get(key)
    if not entry:
        return {"found": False, "day": day or "", "classes": []}
    return {"found": True, "day": entry["label"], "classes": entry["classes"]}


def _validate_schedule(data: Any) -> None:
    if not isinstance(data, dict) or not data:
        raise ValueError("Schedule must contain weekday entries")
    for key, entry in data.items():
        if (
            key not in _WEEKDAY_KEYS
            or not isinstance(entry, dict)
            or not isinstance(entry.get("label"), str)
            or not entry["label"].strip()
            or not isinstance(entry.get("classes"), list)
        ):
            raise ValueError("Invalid schedule entry")
        for item in entry["classes"]:
            if not isinstance(item, dict) or any(
                not isinstance(item.get(field), str) or not item[field].strip()
                for field in ("time", "name", "instructor", "room")
            ):
                raise ValueError("Invalid class entry")


def get_club_info(club: str = "", directory_path: Path = CLUBS_PATH) -> dict[str, Any]:
    """Tra cứu danh bạ công khai đã thu thập; không suy diễn giờ mở cửa/lịch lớp."""
    try:
        data = json.loads(Path(directory_path).read_text(encoding="utf-8"))
        if (
            not isinstance(data, dict) or not isinstance(data.get("source_url"), str)
            or not isinstance(data.get("retrieved_at"), str)
            or not isinstance(data.get("clubs"), list) or not data["clubs"]
        ):
            raise ValueError("Invalid club directory")
        for item in data["clubs"]:
            if not isinstance(item, dict) or any(
                not isinstance(item.get(field), str) or not item[field].strip()
                for field in ("name", "city", "address", "phone")
            ):
                raise ValueError("Invalid club record")
    except (OSError, ValueError, UnicodeError):
        return {"found": False, "reason": "club_directory_unavailable", "clubs": []}
    query = normalize(club)
    if query in {"tong dai", "hotline", "so tong dai", "hotline elite fitness"}:
        hotline = data.get("hotline")
        return {
            "found": isinstance(hotline, str) and bool(hotline.strip()),
            "hotline": hotline if isinstance(hotline, str) else None,
            "clubs": [], "source_url": data["source_url"],
            "retrieved_at": data["retrieved_at"],
        }
    all_clubs = query in {"", "tat ca", "all", "ca nuoc"}
    matches = [
        item for item in data["clubs"]
        if all_clubs or query in normalize(item["name"]) or query == normalize(item["city"])
    ]
    return {
        "found": bool(matches), "clubs": matches,
        "source_url": data["source_url"], "retrieved_at": data["retrieved_at"],
    }


def club_tool_schema():
    from pipecat.adapters.llm.schemas.function_schema import FunctionSchema

    return FunctionSchema(
        name=GET_CLUB_INFO,
        description="Tra địa chỉ và số điện thoại CLB Elite Fitness theo tên hoặc thành phố.",
        properties={"club": {"type": "string", "description": "Tên CLB, thành phố hoặc 'tất cả'"}},
        required=["club"],
    )


def make_club_handler(
    directory_path: Path = CLUBS_PATH, transcript: TranscriptLogger | None = None
):
    async def handler(params) -> None:
        club = str(params.arguments.get("club", ""))
        result = get_club_info(club, directory_path=directory_path)
        if transcript is not None:
            transcript.write("tool", GET_CLUB_INFO, arguments={"club": club}, result=result)
        await params.result_callback(result)

    return handler


def knowledge_tool_schema():
    from pipecat.adapters.llm.schemas.function_schema import FunctionSchema

    return FunctionSchema(
        name=SEARCH_KNOWLEDGE,
        description=(
            "Tìm câu trả lời trong tài liệu nội bộ. Gọi tool này cho mọi câu hỏi kiến thức "
            "trước khi trả lời."
        ),
        properties={
            "query": {
                "type": "string",
                "description": "Câu hỏi của người dùng, viết lại ngắn gọn, đủ từ khoá.",
            }
        },
        required=["query"],
    )


def schedule_tool_schema():
    from pipecat.adapters.llm.schemas.function_schema import FunctionSchema

    return FunctionSchema(
        name=GET_CLASS_SCHEDULE,
        description=(
            "Xem lịch lớp học cụ thể (Yoga, Zumba, Pilates, Aqua Fit) theo ngày trong tuần, "
            "hôm nay hoặc ngày mai."
        ),
        properties={
            "day": {
                "type": "string",
                "description": (
                    "Ngày cần xem lịch, ví dụ 'hôm nay', 'ngày mai', 'thứ hai', 'thứ 7', "
                    "'chủ nhật' hoặc 'cả tuần'."
                ),
            }
        },
        required=["day"],
    )


def make_knowledge_handler(
    kb: KnowledgeBase, cfg: AgentConfig, transcript: TranscriptLogger | None = None
):
    async def handler(params) -> None:
        query = str(params.arguments.get("query", ""))
        result = search_knowledge(kb, cfg, query)
        if transcript is not None:
            transcript.write("tool", SEARCH_KNOWLEDGE, arguments={"query": query}, result=result)
        logger.info(
            "tool={} query={!r} found={} top_score={}",
            SEARCH_KNOWLEDGE,
            query,
            result["found"],
            result["results"][0]["score"] if result["results"] else None,
        )
        await params.result_callback(result)

    return handler


def make_schedule_handler(
    schedule_path: Path = SCHEDULE_PATH, transcript: TranscriptLogger | None = None
):
    async def handler(params) -> None:
        day = str(params.arguments.get("day", ""))
        result = get_class_schedule(day, schedule_path=schedule_path)
        if transcript is not None:
            transcript.write("tool", GET_CLASS_SCHEDULE, arguments={"day": day}, result=result)
        logger.info(
            "tool={} day={!r} found={}",
            GET_CLASS_SCHEDULE,
            day,
            result["found"],
        )
        await params.result_callback(result)

    return handler
