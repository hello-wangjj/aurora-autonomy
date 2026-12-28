"""经典论文种子层：config/classics.json → arXiv id_list 批量拉元数据。

经典论文按设计早于近日窗口（days_lookback），不走时间窗口过滤；落
meta.classic=true 标识，供域闸 / 知识卡片 / 精读队列 / 看板筛选豁免使用。
"""

from __future__ import annotations

import logging

from ..models import CONFIG_DIR, Record, load_json, load_sources_config, utc_now_iso
from .common import clean_text, extract_arxiv_id, parse_atom, to_iso_z
from .http_util import CollectorError, build_query, http_get

log = logging.getLogger("aurora.collectors.classics")


def records_from_entries(entries: list[dict], wanted_ids: list[str]) -> list[Record]:
    """把 arXiv Atom entries 转成经典 Record；过滤掉不在清单内的条目并告警缺失 id。"""
    wanted = set(wanted_ids)
    found: set[str] = set()
    records: list[Record] = []
    for entry in entries:
        arxiv_id = extract_arxiv_id(entry.get("id", ""))
        if not arxiv_id or arxiv_id not in wanted:
            continue
        found.add(arxiv_id)
        records.append(
            Record(
                id=f"arxiv:{arxiv_id}",
                type="paper",
                title=clean_text(entry.get("title", "")),
                authors=entry.get("authors") or [],
                abstract=clean_text(entry.get("summary", "")),
                url=f"https://arxiv.org/abs/{arxiv_id}",
                pdf_url=f"https://arxiv.org/pdf/{arxiv_id}",
                source="arxiv",
                published_at=to_iso_z(entry.get("published") or entry.get("updated") or ""),
                collected_at=utc_now_iso(),
                meta={"classic": True},
            )
        )
    missing = sorted(wanted - found)
    if missing:
        log.warning(
            "classics: %d configured ids missing from arXiv response: %s",
            len(missing),
            ", ".join(missing),
        )
    return records


def collect_classics() -> list[Record]:
    path = CONFIG_DIR / "classics.json"
    if not path.exists():
        log.warning("classics: config/classics.json not found, skip")
        return []
    ids = [str(x).strip() for x in load_json(path).get("ids", []) if str(x).strip()]
    if not ids:
        log.warning("classics: empty id list, skip")
        return []
    base = load_sources_config()["arxiv"]["base_url"]
    url = build_query(base, {"id_list": ",".join(ids), "max_results": len(ids)})
    try:
        entries = parse_atom(http_get(url))
    except Exception as exc:
        raise CollectorError(f"classics fetch failed: {exc}") from exc
    records = records_from_entries(entries, ids)
    log.info("classics: %d/%d configured ids resolved", len(records), len(ids))
    return records
