"""HF Daily Papers 采集：社区热点信号，全领域源。

接口不带检索参数，拉回后按两道闸过滤：days_lookback 时间窗 + 自动驾驶
关键词严格命中（classify.keyword_hits，无 fallback）。paper.id 就是
arXiv id，canonical 归一为 arxiv:<id>。
"""

from __future__ import annotations

import logging

from ..classify import keyword_hits
from ..models import Record, load_sources_config, utc_now_iso
from .common import author_names, clean_text, extract_arxiv_id, to_iso_z, within_lookback
from .http_util import CollectorError, http_get_json

log = logging.getLogger("aurora.collectors.hf_daily")


def collect_hf_daily() -> list[Record]:
    cfg = load_sources_config()["hf_daily"]
    try:
        items = http_get_json(cfg["base_url"])
    except Exception as exc:
        raise CollectorError(f"hf_daily fetch failed: {exc}") from exc
    if not isinstance(items, list):
        log.warning("hf_daily unexpected payload, skip")
        return []

    records: list[Record] = []
    dropped = 0
    for item in items:
        paper = item.get("paper") or {}
        arxiv_id = extract_arxiv_id(paper.get("id") or "")
        if not arxiv_id:
            dropped += 1
            continue
        published = to_iso_z(paper.get("submittedOnDailyAt") or paper.get("publishedAt"))
        if not within_lookback(published, int(cfg["days_lookback"])):
            continue
        title = clean_text(paper.get("title") or "")
        abstract = clean_text(paper.get("summary") or "")
        if not keyword_hits(title, abstract, paper.get("id") or ""):
            dropped += 1  # 全领域热点源：非自动驾驶相关不入库
            continue
        upvotes = paper.get("upvotes")
        meta = {"upvotes": upvotes} if upvotes else {}
        records.append(
            Record(
                id=f"arxiv:{arxiv_id}",
                type="paper",
                title=title,
                authors=author_names(paper.get("authors")),
                abstract=abstract,
                url=f"https://arxiv.org/abs/{arxiv_id}",
                pdf_url=f"https://arxiv.org/pdf/{arxiv_id}",
                source="hf_daily",
                published_at=published,
                collected_at=utc_now_iso(),
                meta=meta,
            )
        )
    log.info("hf_daily: kept %d, dropped %d (off-topic/expired)", len(records), dropped)
    return records
