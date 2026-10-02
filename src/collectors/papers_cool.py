"""papers.cool 采集：主通道是 search feed（/arxiv/search/feed?query=...）。

feed 按相关度返回且可能含旧文，入库前必须按 days_lookback 过滤。
只打 feed，不爬列表 HTML；≥5s/请求。
"""

from __future__ import annotations

import logging
import urllib.parse

from ..models import Record, load_sources_config, utc_now_iso
from .common import MAX_QUERY_FAILURES, clean_text, extract_arxiv_id, parse_atom, to_iso_z, within_lookback
from .http_util import http_get

log = logging.getLogger("aurora.collectors.papers_cool")


def collect_papers_cool() -> list[Record]:
    cfg = load_sources_config()["papers_cool"]
    records: list[Record] = []
    fail_streak = 0
    for query in cfg["queries"]:
        url = f"{cfg['search_feed_url']}?{urllib.parse.urlencode({'query': query})}"
        try:
            entries = parse_atom(http_get(url))
        except Exception as exc:
            fail_streak += 1
            log.warning("papers_cool query failed (%s): %s", query, exc)
            if fail_streak >= MAX_QUERY_FAILURES:
                log.warning("papers_cool 连续 %d 个查询失败，放弃剩余查询（网络可能断连）", fail_streak)
                break
            continue
        fail_streak = 0
        for entry in entries:
            published = to_iso_z(entry["published"] or entry["updated"])
            if not within_lookback(published, int(cfg["days_lookback"])):
                continue
            arxiv_id = extract_arxiv_id(entry["id"])
            if not arxiv_id:
                log.warning("papers_cool entry without arxiv id, skip: %s", entry["title"][:60])
                continue
            records.append(
                Record(
                    id=f"arxiv:{arxiv_id}",
                    type="paper",
                    title=clean_text(entry["title"]),
                    authors=entry["authors"],
                    abstract=clean_text(entry["summary"]),
                    url=f"https://arxiv.org/abs/{arxiv_id}",
                    pdf_url=f"https://arxiv.org/pdf/{arxiv_id}",
                    source="papers_cool",
                    published_at=published,
                    collected_at=utc_now_iso(),
                    meta={"feed_query": query},
                )
            )
    # 多查询会命中同一篇论文，按 canonical id 去重（保序，先到先得）
    seen: dict[str, Record] = {}
    for r in records:
        seen.setdefault(r.id, r)
    return list(seen.values())
