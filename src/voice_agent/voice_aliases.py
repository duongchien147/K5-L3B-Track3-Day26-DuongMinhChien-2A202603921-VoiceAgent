"""Local Vietnamese reading aids, not new official product names or STT edits."""

from __future__ import annotations

import re

# Input and replacements are normalized, unaccented text. Require the full
# product phrase so a precious-metal question is not turned into a gym package.
_ALIASES = (
    ("goi kim cuong", "goi diamond passport"),
    ("the kim cuong", "the diamond passport"),
    ("goi bach kim", "goi platinum"),
    ("the bach kim", "the platinum"),
    ("goi chi tap the hinh", "goi only gym"),
    ("goi chi tap gym", "goi only gym"),
    ("pi la tet tren tham", "pilates mat"),
    ("pi la tet tham", "pilates mat"),
    ("pi la tet dung may", "pilates reformer"),
    ("pi la tet may", "pilates reformer"),
    ("zum ba", "zumba"),
)


def canonicalize_voice_query(normalized_query: str) -> str:
    """Resolve explicit reading aids; never guess Alice/Ellis means Elite."""
    result = normalized_query
    for alias, name in _ALIASES:
        result = re.sub(r"\b" + re.escape(alias) + r"\b", name, result)
    return result
