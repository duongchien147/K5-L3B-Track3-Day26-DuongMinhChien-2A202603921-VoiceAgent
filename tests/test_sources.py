"""Pin the actual source boundaries of the LAB dataset."""

from __future__ import annotations

import json
import re
from urllib.parse import urlsplit

from voice_agent.config import PROJECT_ROOT
from voice_agent.knowledge import KnowledgeBase


def test_every_active_faq_entry_has_an_official_source():
    kb = KnowledgeBase.from_file(PROJECT_ROOT / "knowledge/faq.md")
    manifest = json.loads((PROJECT_ROOT / "knowledge/sources.json").read_text(encoding="utf-8"))
    urls = {row["url"] for row in manifest}
    assert len(kb) >= 15
    for row in manifest:
        assert urlsplit(row["url"]).hostname == "elitefitness.com.vn"
        assert row["retrieved_at"].startswith("2026-12-12")
        assert re.fullmatch(r"[0-9a-f]{64}", row["sha256_response"])
    for entry in kb.entries:
        assert any(url in entry.answer for url in urls), entry.question
        assert "FitLife" not in entry.answer


def test_zumba_spoken_query_does_not_resolve_to_cycling():
    kb = KnowledgeBase.from_file(PROJECT_ROOT / "knowledge/faq.md")
    assert "Zumba" in kb.search("Zumba nhảy theo nhạc gì thế")[0].entry.question
