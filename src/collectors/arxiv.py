"""arXiv 官方 API 采集：主论文源，按查询拉最新提交。

官方 API，≥6s/请求（config/sources.json → rate_limit）。Atom 结构见
https://info.arxiv.org/help/api/user-manual.html。
"""

from __future__ import annotations

import logging

from ..models import Record, load_sources_config, utc_now_iso
from .common import (
    MAX_QUERY_FAILURES,
    clean_text,
    extract_arxiv_id,
    parse_atom,
    to_iso_z,
    within_lookback,
)
from .http_util import http_get, build_query

log = logging.getLogger("aurora.collectors.arxiv")


def collect_arxiv() -> list[Record]:
    cfg = load_sources_config()["arxiv"]
    max_results = int(cfg["max_results_per_query"])
    lookback = int(cfg["days_lookback"])
    records: list[Record] = []
    fail_streak = 0
    for query in cfg["queries"]:
        url = build_query(
            cfg["base_url"],
            {
                "search_query": query,
                "start": 0,
                "max_results": max_results,
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            },
        )
        try:
            entries = parse_atom(http_get(url))
        except Exception as exc:  # 单查询失败不拖垮整源
            fail_streak += 1
            log.warning("arxiv query failed (%s): %s", query, exc)
            if fail_streak >= MAX_QUERY_FAILURES:
                log.warning("arxiv 连续 %d 个查询失败，放弃剩余查询（网络可能断连）", fail_streak)
                break
            continue
        fail_streak = 0

        window: list[dict] = [
            e for e in entries
            if within_lookback(to_iso_z(e["published"] or e["updated"]), lookback)
        ]
        # 按 submittedDate 降序拉取：若拉满且拉到的全在窗口内，说明窗口内还有更多被截断
        if len(window) == max_results:
            log.warning(
                "arxiv query %r 拉满 %d 条且全部在 %d 天窗口内，可能仍有截断——建议收窄查询或调大 max_results_per_query",
                query, max_results, lookback,
            )
        for entry in window:
            arxiv_id = extract_arxiv_id(entry["id"])
            if not arxiv_id:
                log.warning("arxiv entry without id, skip: %s", entry["title"][:60])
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
                    source="arxiv",
                    published_at=to_iso_z(entry["published"] or entry["updated"]),
                    collected_at=utc_now_iso(),
                )
            )
    # 多查询会命中同一篇论文，按 canonical id 去重（保序，先到先得）
    seen: dict[str, Record] = {}
    for r in records:
        seen.setdefault(r.id, r)
    return list(seen.values())
