"""精读分诊：按 config/reading_profile.json 的兴趣画像给论文算 relevance。

frontier_score 回答"领域有多热"，relevance 回答"值不值得花一次 reviewer 级
精读"——两个语义分开，不挤在一个数里（与 score.py 并列，collect 时全量重算）。
"""

from __future__ import annotations

import re
from functools import lru_cache
from typing import Any, Iterable

from .models import Record, load_json, CONFIG_DIR


@lru_cache(maxsize=1)
def load_reading_profile() -> dict[str, Any]:
    return load_json(CONFIG_DIR / "reading_profile.json")


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").lower())


# 命中词数达到该值视为该方向满分兴趣（其余按比例）
_FULL_HITS = 4


def relevance_record(record: Record) -> tuple[float, str | None, list[str]]:
    """返回 (relevance 0–100, 主精读方向 id, 命中的兴趣关键词)。

    relevance = 0.6×兴趣命中强度 + 0.3×frontier 热度 + 0.1×可复现性
    （github_url / venue 各 0.5，封顶 1.0——开源代码和会议论文优先精读）。
    """
    profile = load_reading_profile()
    text = _normalize(f"{record.title} {record.abstract}")

    best_id: str | None = None
    best_hits = 0
    best_terms: list[str] = []
    for interest in profile.get("interests", []):
        terms = [kw for kw in interest.get("keywords", []) if _normalize(kw) in text]
        if len(terms) > best_hits:
            best_id, best_hits, best_terms = interest["id"], len(terms), terms
    if best_id is None:
        return 0.0, None, []

    interest_strength = min(best_hits / _FULL_HITS, 1.0)
    repro_bonus = min(
        (1.0 if record.meta.get("github_url") else 0.0)
        + (0.5 if record.meta.get("venue") else 0.0),
        1.0,
    )
    raw = 0.6 * interest_strength + 0.3 * (record.frontier_score / 100.0) + 0.1 * repro_bonus
    return round(raw * 100.0, 1), best_id, best_terms


def apply_relevance(records: Iterable[Record]) -> list[Record]:
    """全量重算 relevance 与主 domain，写入 meta（collect 阶段落库，看板可直接用）。"""
    skipped = set(load_reading_profile().get("skip_ids") or [])
    for rec in records:
        if rec.id in skipped:
            rec.meta["relevance"] = 0.0
            rec.meta["read_domain"] = None
            rec.meta["read_hits"] = []
            continue
        score, domain, terms = relevance_record(rec)
        rec.meta["relevance"] = score
        rec.meta["read_domain"] = domain
        rec.meta["read_hits"] = terms
    return list(records)
