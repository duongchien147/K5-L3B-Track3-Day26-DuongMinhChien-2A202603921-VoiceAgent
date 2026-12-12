from __future__ import annotations

import pytest

from voice_agent.config import PROJECT_ROOT
from voice_agent.knowledge import KnowledgeBase


@pytest.mark.parametrize(("query", "expected_name"), [
    ("gói kim cương một tháng giá bao nhiêu", "Diamond Passport một tháng"),
    ("gói kim cương một năm giá bao nhiêu", "Diamond Passport mười hai tháng"),
    ("gói bạch kim một năm giá bao nhiêu", "Platinum"),
    ("gói chỉ tập thể hình một năm giá bao nhiêu", "Only Gym"),
    ("lớp pi la tét trên thảm có nhẹ không", "Pilates Mat"),
    ("lớp pi la tét dùng máy có tác dụng gì", "Pilates Reformer"),
    ("lớp zum ba nhảy theo nhạc gì", "Zumba"),
])
def test_vietnamese_voice_aliases_find_the_correct_product(query, expected_name):
    kb = KnowledgeBase.from_file(PROJECT_ROOT / "knowledge/faq.md")
    hits = kb.search(query, top_k=1, min_score=0.2)
    assert hits and expected_name in hits[0].entry.question


def test_aliases_do_not_relabel_unknown_brands_or_precious_metal_queries():
    from voice_agent.knowledge import normalize
    from voice_agent.voice_aliases import canonicalize_voice_query

    for text in ("Ellis có chi nhánh ở đâu", "Alice Fitness", "giá bạch kim hôm nay"):
        assert canonicalize_voice_query(normalize(text)) == normalize(text)


def test_central_hotline_is_not_interpreted_as_a_branch_name():
    from voice_agent.tools import get_club_info

    for query in ("tổng đài", "hotline", "số tổng đài"):
        result = get_club_info(query)
        assert result["found"] is True
        assert result["hotline"] == "1900 9091"
        assert result["source_url"] == "https://elitefitness.com.vn/club/"


def test_voice_questions_keep_the_same_expected_answers_and_pass_retrieval(base_env):
    from voice_agent.config import load_config
    from voice_agent.evaluation import accuracy, load_cases, run_eval

    original = load_cases(PROJECT_ROOT / "eval/questions.json")
    spoken = load_cases(PROJECT_ROOT / "eval/voice_questions.json")
    assert len(original) == len(spoken) == 24
    assert [case.expect for case in spoken] == [case.expect for case in original]
    cfg = load_config(base_env)
    kb = KnowledgeBase.from_file(PROJECT_ROOT / "knowledge/faq.md")
    assert accuracy(run_eval(kb, cfg, spoken)) == 1.0
