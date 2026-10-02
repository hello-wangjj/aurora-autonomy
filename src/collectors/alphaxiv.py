"""alphaXiv 采集：公开富检索接口 /v1/search/paper（免 key，参数 q）。

返回全量摘要、首次发表日期、github_url/stars、metrics——其中开源代码
信号正是「发现→实现」的分诊依据，保留进 meta。结果含旧文，按
days_lookback 过滤；universal_paper_id 就是 arXiv id，canonical 归一。
"""

from __future__ import annotations

import logging

from ..models import Record, load_sources_config, utc_now_iso
from .common import (
    MAX_QUERY_FAILURES,
    author_names,
    clean_text,
    extract_arxiv_id,
    to_iso_z,
    within_lookback,
)
from .http_util import build_query, http_get_json

log = logging.getLogger("aurora.collectors.alphaxiv")


def collect_alphaxiv() -> list[Record]:
    cfg = load_sources_config()["alphaxiv"]
    base = f"{cfg['api_base']}{cfg['search_path']}"
    records: list[Record] = []
    fail_streak = 0
    for query in cfg["queries"]:
        url = build_query(base, {"q": query})
        try:
            items = http_get_json(url)
        except Exception as exc:
            fail_streak += 1
            log.warning("alphaxiv query failed (%s): %s", query, exc)
            if fail_streak >= MAX_QUERY_FAILURES:
                log.warning("alphaxiv 连续 %d 个查询失败，放弃剩余查询（网络可能断连）", fail_streak)
                break
            continue
        fail_streak = 0
        if not isinstance(items, list):
            log.warning("alphaxiv unexpected payload for %r, skip", query)
            continue
        for item in items:
            published = to_iso_z(item.get("first_publication_date") or item.get("publication_date"))
            if not within_lookback(published, int(cfg["days_lookback"])):
                continue
            arxiv_id = extract_arxiv_id(item.get("universal_paper_id") or item.get("canonical_id") or "")
            if not arxiv_id:
                log.warning("alphaxiv item without arxiv id, skip: %s", item.get("title", "")[:60])
                continue
            metrics = item.get("metrics") or {}
            meta = {
                "github_url": item.get("github_url") or "",
                "github_stars": item.get("github_stars"),
                "votes": (metrics.get("public_total_votes") or metrics.get("total_votes") or 0),
                "feed_query": query,
            }
            # 0 是合法信号值（与 merge_records 的字段级合并语义一致），只滤真正的空
            records.append(
                Record(
                    id=f"arxiv:{arxiv_id}",
                    type="paper",
                    title=clean_text(item.get("title") or ""),
                    authors=author_names(item.get("authors") or item.get("full_authors")),
                    abstract=clean_text(item.get("abstract") or ""),
                    url=f"https://arxiv.org/abs/{arxiv_id}",
                    pdf_url=f"https://arxiv.org/pdf/{arxiv_id}",
                    source="alphaxiv",
                    published_at=published,
                    collected_at=utc_now_iso(),
                    meta={k: v for k, v in meta.items() if v not in (None, "", [])},
                )
            )
    # 多查询会命中同一篇论文，按 canonical id 去重（保序，先到先得）
    seen: dict[str, Record] = {}
    for r in records:
        seen.setdefault(r.id, r)
    return list(seen.values())
