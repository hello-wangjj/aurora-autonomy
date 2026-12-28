"""雷达前沿 feed：records → <site>/feeds/radar.json（只读公开产物，供 autonomous_driving 消费）。

筛选口径（DESIGN §4.3.1）：
  paper + arxiv id
  ∧ quick_filters.radar 命中
  ∧ reading_profile.radar-fusion 命中词数 ≥ MIN_RADAR_HITS
  ∧ published_at 在 anchor 往前 WINDOW_DAYS 天内（含锚点日）
排序 (-relevance, -published_at, id)，截断 MAX_ITEMS。

时间锚点用 data_anchor（数据水位）而非 wall clock；输出不含运行时刻，重跑字节一致。
"""

from __future__ import annotations

import json
import logging
import os
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from ..classify import matching_keywords
from ..models import Record, load_topics_config
from ..triage import load_reading_profile
from .digest import data_anchor

log = logging.getLogger("aurora.generate.radar_feed")

SCHEMA_VERSION = 1
WINDOW_DAYS = 120
MAX_ITEMS = 50
MIN_RADAR_HITS = 2


def _radar_quick_keywords() -> list[str]:
    for f in load_topics_config().get("quick_filters", []):
        if f.get("id") == "radar":
            return list(f.get("keywords", []))
    raise ValueError("config/topics.json 缺 quick_filters[id=radar]")


def _radar_profile_keywords() -> list[str]:
    for interest in load_reading_profile().get("interests", []):
        if interest.get("id") == "radar-fusion":
            return list(interest.get("keywords", []))
    raise ValueError("config/reading_profile.json 缺 interests[id=radar-fusion]")


def _pub_date(rec: Record) -> date | None:
    try:
        return date.fromisoformat(rec.published_at[:10])
    except (ValueError, TypeError):
        return None


def render_radar_feed(records: list[Record], site_dir: Path) -> Path | None:
    """生成 <site>/feeds/radar.json；空库（无数据锚点）返回 None 不写文件。"""
    anchor = data_anchor(records)
    if anchor is None:
        log.info("radar feed: 空库，跳过")
        return None

    qf_keywords = _radar_quick_keywords()
    profile_keywords = _radar_profile_keywords()
    start = anchor - timedelta(days=WINDOW_DAYS - 1)

    rows: list[tuple[tuple, dict[str, Any]]] = []
    for rec in records:
        if rec.type != "paper" or not rec.id.startswith("arxiv:"):
            continue
        text = f"{rec.title} {rec.abstract}"
        quick_hits = matching_keywords(qf_keywords, text)
        if not quick_hits:
            continue
        read_hits = matching_keywords(profile_keywords, text)
        if len(read_hits) < MIN_RADAR_HITS:
            continue
        pub = _pub_date(rec)
        if pub is None or not (start <= pub <= anchor):
            continue
        relevance = float(rec.meta.get("relevance") or 0.0)
        item = {
            "id": rec.id,
            "title": rec.title,
            "published_at": rec.published_at[:10],
            "url": rec.url,
            "pdf_url": rec.pdf_url,
            "topics": list(rec.topics),
            "relevance": relevance,
            "frontier_score": rec.frontier_score,
            "quick_hits": quick_hits,
            "read_hits": read_hits,
            "github_url": rec.meta.get("github_url"),
            "venue": rec.meta.get("venue"),
        }
        rows.append(((-relevance, -pub.toordinal(), rec.id), item))

    rows.sort(key=lambda pair: pair[0])
    items = [item for _, item in rows[:MAX_ITEMS]]
    payload = {
        "schema": SCHEMA_VERSION,
        "anchor": anchor.isoformat(),
        "count": len(items),
        "items": items,
    }

    target = site_dir / "feeds" / "radar.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".json.tmp")
    tmp.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )
    os.replace(tmp, target)
    return target
