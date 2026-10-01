from __future__ import annotations

import re
from typing import Iterable

from .models import Record, load_topics_config


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").lower())


def keyword_hits(title: str, abstract: str, extra: str = "") -> list[str]:
    """严格命中：返回命中的主题 id（按命中数降序），无命中返回空列表。"""
    cfg = load_topics_config()
    haystack = _normalize(" ".join([title, abstract, extra]))
    hits: list[str] = []
    scores: dict[str, int] = {}
    for topic in cfg["topics"]:
        count = 0
        for kw in topic["keywords"]:
            if _normalize(kw) in haystack:
                count += 1
        if count >= int(cfg.get("min_keyword_hits", 1)):
            hits.append(topic["id"])
            scores[topic["id"]] = count
    hits.sort(key=lambda t: scores.get(t, 0), reverse=True)
    return hits


def classify_topics(title: str, abstract: str, extra: str = "") -> list[str]:
    """按关键词命中打标；多标签并存，无命中时落到 fallback。"""
    hits = keyword_hits(title, abstract, extra)
    if not hits:
        return [load_topics_config().get("fallback_topic", "e2e-vla")]
    return hits


def apply_classification(records: Iterable[Record]) -> list[Record]:
    out: list[Record] = []
    for rec in records:
        rec.topics = classify_topics(rec.title, rec.abstract, rec.meta.get("feed_name", ""))
        out.append(rec)
    return out
