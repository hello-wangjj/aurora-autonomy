"""arXiv 官方 API 采集：主论文源，按查询拉最新提交。

官方 API，≥6s/请求（config/sources.json → rate_limit）。 Atom 结构见
https://info.arxiv.org/help/api/user-manual.html。
"""

from __future__ import annotations

import logging

from ..models import Record, load_sources_config, utc_now_iso
from .common import (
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
    records: list[Record] = []
    for query in cfg["queries"]:
        url = build_query(
            cfg["base_url"],
            {
                "search_query": query,
                "start": 0,
                "max_results": cfg["max_results_per_query"],
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            },
        )
        try:
            entries = parse_atom(http_get(url))
        except Exception as exc:  # 单查询失败不拖垮整源
            log.warning("arxiv query failed (%s): %s", query, exc)
            continue
        for entry in entries:
            published = to_iso_z(entry["published"] or entry["updated"])
            if not within_lookback(published, int(cfg["days_lookback"])):
                continue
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
                    published_at=published,
                    collected_at=utc_now_iso(),
                )
            )
    # 多查询会命中同一篇论文，按 canonical id 去重（保序，先到先得）
    seen: dict[str, Record] = {}
    for r in records:
        seen.setdefault(r.id, r)
    return list(seen.values())
