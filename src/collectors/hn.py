"""HN 采集：行业热议与产品动态的代理信号。

Algolia search_by_date 按查询词捞故事（tags=story，时间窗下推到
numericFilters）。HN 是全领域社区，打标交给流水线全量重算：命中域词/
主题词的条目才会出现在行业页与周报行业条目，未命中的留档（news 豁免域闸）。
"""

from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from ..models import Record, load_sources_config, utc_now_iso
from .common import MAX_QUERY_FAILURES, clean_text, to_iso_z, within_lookback
from .http_util import CollectorError, build_query, http_get_json

log = logging.getLogger("aurora.collectors.hn")


def collect_hn() -> list[Record]:
    cfg = load_sources_config()["hn"]
    lookback = int(cfg["days_lookback"])
    since_epoch = int((datetime.now(timezone.utc) - timedelta(days=lookback)).timestamp())

    failures = 0
    seen: dict[str, Record] = {}
    for query in cfg["queries"]:
        if failures >= MAX_QUERY_FAILURES:
            log.warning("hn: 连续失败 %d 个查询，放弃剩余（全网断连时不把退避乘以查询数）", failures)
            break
        url = build_query(
            cfg["base_url"],
            {
                "query": query,
                "tags": "story",
                "hitsPerPage": int(cfg["hits_per_page"]),
                "numericFilters": f"created_at_i>{since_epoch}",
            },
        )
        try:
            payload = http_get_json(url)
        except Exception as exc:
            failures += 1
            log.warning("hn query %r failed: %s", query, exc)
            continue
        for hit in payload.get("hits") or []:
            oid = (hit.get("objectID") or "").strip()
            title = clean_text(hit.get("title") or "")
            if not oid or not title:
                continue
            created = to_iso_z(hit.get("created_at") or "")
            if not within_lookback(created, lookback):
                continue
            rec_id = f"hn:{oid}"
            if rec_id in seen:
                continue
            link = (hit.get("url") or "").strip() or f"https://news.ycombinator.com/item?id={oid}"
            meta: dict[str, object] = {}
            if hit.get("points"):
                meta["upvotes"] = hit["points"]
            if hit.get("num_comments"):
                meta["comments"] = hit["num_comments"]
            seen[rec_id] = Record(
                id=rec_id,
                type="news",
                title=title,
                authors=[hit["author"]] if hit.get("author") else [],
                abstract="",
                url=link,
                source="hn",
                published_at=created,
                collected_at=utc_now_iso(),
                meta=meta,
            )
    log.info("hn: kept %d stories across %d queries", len(seen), len(cfg["queries"]))
    return list(seen.values())
