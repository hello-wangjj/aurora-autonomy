"""RSS 采集：行业博客 / 媒体 feed（Waymo、TechCrunch、The Robot Report）。

RSS 2.0 为主、Atom 兜底的最小解析（stdlib ElementTree，零依赖；按本地
标签名取字段，不吃命名空间差异）。id 取条目链接 sha1 前 12 位——链接
天然稳定，重复采集幂等。摘要剥 HTML 存纯文本并截断。单条 feed 失败
降级跳过，不拖垮整源。
"""

from __future__ import annotations

import hashlib
import html
import logging
import re
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

from ..models import Record, load_sources_config, utc_now_iso
from .common import clean_text, to_iso_z, within_lookback
from .http_util import CollectorError, http_get

log = logging.getLogger("aurora.collectors.rss")

_TAG_STRIP = re.compile(r"<[^>]+>")
_ABSTRACT_LIMIT = 800


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _strip_html(text: str) -> str:
    return clean_text(html.unescape(_TAG_STRIP.sub(" ", text or "")))


def _entry_fields(item: ET.Element) -> dict[str, str]:
    title = link = published = summary = ""
    for child in item:
        name = _local(child.tag)
        if name == "title" and not title:
            title = child.text or ""
        elif name == "link" and not link:
            link = child.get("href") or (child.text or "")  # Atom 用 href，RSS 用文本
        elif name in ("pubdate", "published", "updated", "date") and not published:
            published = child.text or ""
        elif name in ("description", "summary") and not summary:
            summary = child.text or ""
    return {"title": title, "link": link.strip(), "published": published, "summary": summary}


def _parse_time(value: str) -> str:
    """RFC822（RSS pubDate）与 ISO8601 都收，统一 ISO Z；解析失败为空（按过期丢弃）。"""
    value = (value or "").strip()
    if not value:
        return ""
    try:
        return to_iso_z(parsedate_to_datetime(value).isoformat())
    except (TypeError, ValueError):
        return to_iso_z(value)


def collect_rss() -> list[Record]:
    cfg = load_sources_config()["rss"]
    lookback = int(cfg["days_lookback"])

    seen: dict[str, Record] = {}
    failed = 0
    for feed in cfg["feeds"]:
        name = feed.get("name") or feed["url"]
        try:
            raw = http_get(feed["url"])
            root = ET.fromstring(raw)
        except Exception as exc:  # 单 feed 降级：坏 feed 不拖垮整源
            failed += 1
            log.warning("rss feed %s failed, skip: %s", name, exc)
            continue
        for item in (el for el in root.iter() if _local(el.tag) in ("item", "entry")):
            f = _entry_fields(item)
            if not f["title"] or not f["link"]:
                continue
            published = _parse_time(f["published"])
            if not within_lookback(published, lookback):
                continue
            rec_id = "rss:" + hashlib.sha1(f["link"].encode("utf-8")).hexdigest()[:12]
            if rec_id in seen:
                continue
            seen[rec_id] = Record(
                id=rec_id,
                type="news",
                title=clean_text(html.unescape(f["title"])),
                authors=[],
                abstract=_strip_html(f["summary"])[:_ABSTRACT_LIMIT],
                url=f["link"],
                source="rss",
                published_at=published,
                collected_at=utc_now_iso(),
                meta={"feed": name},
            )
    if failed:
        log.warning("rss: %d/%d feeds failed", failed, len(cfg["feeds"]))
    log.info("rss: kept %d entries across %d feeds", len(seen), len(cfg["feeds"]))
    return list(seen.values())
