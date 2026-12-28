from __future__ import annotations

import math
from datetime import datetime, timezone
from typing import Iterable

from .classify import matching_keywords
from .models import Record, load_sources_config

FRONTIER_TERMS = [
    "end-to-end", "vla", "vision-language-action", "world model", "occupancy",
    "bev", "4d radar", "sensor fusion", "robotaxi", "fsd", "waymo",
    "navsim", "carla", "nuscenes", "imitation learning", "closed-loop",
    "foundation model", "diffusion", "llm", "multimodal", "real-time",
]


def _parse_dt(value: str) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def score_record(record: Record, now: datetime | None = None) -> float:
    cfg = load_sources_config().get("scoring", {})
    half_life = float(cfg.get("recency_half_life_days", 10))
    source_w = float(cfg.get("source_weights", {}).get(record.source, 0.8))
    type_w = float(cfg.get("type_weights", {}).get(record.type, 0.9))

    now = now or datetime.now(timezone.utc)
    published = _parse_dt(record.published_at) or now
    age_days = max((now - published).total_seconds() / 86400.0, 0.0)
    recency = math.pow(0.5, age_days / max(half_life, 1.0))

    kw_hits = len(matching_keywords(FRONTIER_TERMS, f"{record.title} {record.abstract}"))
    keyword_score = min(kw_hits / 8.0, 1.0)

    topic_bonus = min(len(record.topics) * 0.05, 0.15)
    raw = 0.55 * recency + 0.35 * keyword_score + topic_bonus
    raw = max(0.0, min(1.0, raw * source_w * type_w))
    return round(raw * 100.0, 1)


def apply_scores(records: Iterable[Record], now: datetime | None = None) -> list[Record]:
    """全量重算 frontier_score。now 缺省取当前 UTC；rescore 传数据水位锚点保证可复现。"""
    now = now or datetime.now(timezone.utc)
    out: list[Record] = []
    for rec in records:
        rec.frontier_score = score_record(rec, now=now)
        out.append(rec)
    return out
