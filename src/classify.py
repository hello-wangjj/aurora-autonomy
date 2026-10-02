from __future__ import annotations

import re
from functools import lru_cache
from typing import Iterable

from .models import Record, load_topics_config


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").lower())


@lru_cache(maxsize=None)
def _kw_pattern(keyword: str) -> re.Pattern:
    """关键词 → 单复数变体 + 词边界正则。

    词边界防 'eval' 误中 'retrieval'；单复数变体（-s / -es / y→ies）保证
    'world model' 命中 'world models'、'policy' 命中 'policies'——上一轮
    收紧误报时曾把复数一起拦掉，这里补回调准。
    """
    kw = _normalize(keyword)
    variants = {kw, kw + "s", kw + "es"}
    if kw.endswith("y"):
        variants.add(kw[:-1] + "ies")
    body = "|".join(re.escape(v) for v in sorted(variants, key=len, reverse=True))
    return re.compile(rf"\b(?:{body})\b")


def matching_keywords(keywords: Iterable[str], text: str) -> list[str]:
    """返回 text（小写归一后）中命中的关键词列表，词边界匹配。classify / triage 共用。"""
    haystack = _normalize(text)
    return [kw for kw in keywords if _kw_pattern(kw).search(haystack)]


def keyword_hits(title: str, abstract: str, extra: str = "") -> list[str]:
    """严格命中：返回命中的主题 id（按命中数降序），无命中返回空列表。"""
    cfg = load_topics_config()
    hits: list[str] = []
    scores: dict[str, int] = {}
    for topic in cfg["topics"]:
        count = len(matching_keywords(topic["keywords"], f"{title} {abstract} {extra}"))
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
        rec.topics = classify_topics(rec.title, rec.abstract)
        out.append(rec)
    return out
