"""paper-insight 采集：公开 JSON 检索 /search/papers（参数 search）。

条目没有 arXiv id 也没有外链，只有站内 hash（id=pi:<hash>）；published_at
取 created_at（站内入库时间，近似发表时间）。价值在会议 venue 与
code_status/code_url 等初筛元数据，全部保留进 meta。响应按 page 翻页，
page_size 参数无效（服务端忽略），每查询取第一页即可满足增量初筛。
"""

from __future__ import annotations

import logging

from ..models import Record, load_sources_config, utc_now_iso
from .common import MAX_QUERY_FAILURES, clean_text, to_iso_z, within_lookback
from .http_util import build_query, http_get_json

log = logging.getLogger("aurora.collectors.paper_insight")

_META_FIELDS = ("venue", "primary_area", "code_status", "code_url", "keywords", "llm_response")


def collect_paper_insight() -> list[Record]:
    cfg = load_sources_config()["paper_insight"]
    base = f"{cfg['base_url']}{cfg['search_path']}"
    records: list[Record] = []
    fail_streak = 0
    for query in cfg["queries"]:
        url = build_query(base, {"search": query})
        try:
            payload = http_get_json(url)
        except Exception as exc:
            fail_streak += 1
            log.warning("paper_insight query failed (%s): %s", query, exc)
            if fail_streak >= MAX_QUERY_FAILURES:
                log.warning("paper_insight 连续 %d 个查询失败，放弃剩余查询（网络可能断连）", fail_streak)
                break
            continue
        fail_streak = 0
        for item in payload.get("papers") or []:
            published = to_iso_z(item.get("created_at"))
            if not within_lookback(published, int(cfg["days_lookback"])):
                continue
            entry_id = item.get("id")
            if not entry_id:
                log.warning("paper_insight item without id, skip: %s", item.get("title", "")[:60])
                continue
            records.append(
                Record(
                    id=f"pi:{entry_id}",
                    type="paper",
                    title=clean_text(item.get("title") or ""),
                    authors=[],
                    abstract=clean_text(item.get("abstract") or ""),
                    url="",
                    source="paper_insight",
                    published_at=published,
                    collected_at=utc_now_iso(),
                    meta={k: item[k] for k in _META_FIELDS if item.get(k) not in (None, "")},
                )
            )
    # 多查询会命中同一条目，按 id 去重（保序，先到先得）
    seen: dict[str, Record] = {}
    for r in records:
        seen.setdefault(r.id, r)
    return list(seen.values())
