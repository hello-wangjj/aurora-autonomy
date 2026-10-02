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


def domain_hits(title: str, abstract: str, extra: str = "") -> list[str]:
    """领域闸：命中自动驾驶域词才算本库主题内的记录。

    闸是「泛词计数」与「归档」的前置：域外论文（LLM Agent、机器人学等
    检索噪声）即使带 benchmark/planning 这类词，也不许点亮任何真主题。
    """
    cfg = load_topics_config()
    return matching_keywords(cfg.get("domain_keywords", []), f"{title} {abstract} {extra}")


def keyword_hits(title: str, abstract: str, extra: str = "") -> list[str]:
    """严格命中：返回命中的主题 id（按命中数降序），无命中返回空列表。

    泛词档（topic 的 weak_keywords）单独命中不打标——benchmark/evaluation/
    planning/tracking/production 曾以单词独撑大量误标（datasets-sim 一度被
    撑到全库 77%，筛选形同虚设）。泛词在与同主题强词共现、或记录通过领域
    闸（domain_hits，即确属自动驾驶域内论文）时才计入命中数：域内论文的
    "planning" 是真信号，域外的 "benchmark" 不是。
    """
    cfg = load_topics_config()
    text = f"{title} {abstract} {extra}"
    in_domain = bool(domain_hits(title, abstract, extra))
    hits: list[str] = []
    scores: dict[str, int] = {}
    for topic in cfg["topics"]:
        strong = matching_keywords(topic["keywords"], text)
        weak = (
            matching_keywords(topic.get("weak_keywords", []), text)
            if (strong or in_domain)
            else []
        )
        count = len(strong) + len(weak)
        if count >= int(cfg.get("min_keyword_hits", 1)):
            hits.append(topic["id"])
            scores[topic["id"]] = count
    hits.sort(key=lambda t: scores.get(t, 0), reverse=True)
    return hits


def classify_topics(title: str, abstract: str, extra: str = "") -> list[str]:
    """按关键词命中打标；多标签并存，零命中返回空列表（看板归入「未分类」）。

    不做 fallback 顶替：fallback 会把零命中记录（含采集噪声，如混入的
    天体物理论文）染成真实主题，污染打标与筛选——没命中就是没命中。
    """
    return keyword_hits(title, abstract, extra)


def apply_classification(records: Iterable[Record]) -> list[Record]:
    out: list[Record] = []
    for rec in records:
        rec.topics = classify_topics(rec.title, rec.abstract)
        out.append(rec)
    return out
