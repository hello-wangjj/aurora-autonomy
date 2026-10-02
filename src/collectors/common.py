"""采集器公共工具：arXiv id 归一、Atom 解析、时间与回看窗口。"""

from __future__ import annotations

import logging
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Any

log = logging.getLogger("aurora.collectors")

ATOM = "{http://www.w3.org/2005/Atom}"

# 同源连续失败达到该数即放弃剩余查询（全网断连时不把退避时间乘以查询数）
MAX_QUERY_FAILURES = 3

# 新式 id：2405.12345（可带版本号）；老式 id：cs/0301012、math.GT/0309136
_ARXIV_NEW = re.compile(r"(\d{4}\.\d{4,5})(?:v\d+)?")
_ARXIV_OLD = re.compile(r"\b([a-z\-]+(?:\.[A-Z]{2})?/\d{7})(?:v\d+)?", re.IGNORECASE)


def extract_arxiv_id(text: str) -> str | None:
    """从 URL / entry id / 任意文本中提取去版本号的 arXiv id。"""
    if not text:
        return None
    m = _ARXIV_NEW.search(text)
    if m:
        return m.group(1)
    m = _ARXIV_OLD.search(text)
    return m.group(1) if m else None


def to_iso_z(value: str) -> str:
    """各种来源时间串 → 统一 ISO8601 UTC（…Z，无微秒）。解析失败返回空串。"""
    if not value:
        return ""
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return ""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def within_lookback(iso_time: str, days: int, now: datetime | None = None) -> bool:
    """时间串落在最近 days 天内返回 True；无法解析的按丢弃处理。"""
    iso_time = to_iso_z(iso_time)
    if not iso_time or days <= 0:
        return False
    dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
    now = now or datetime.now(timezone.utc)
    return dt >= now - timedelta(days=days)


def parse_atom(raw: bytes) -> list[dict[str, Any]]:
    """解析 Atom feed（arXiv API 与 papers.cool feed 同构）。"""
    root = ET.fromstring(raw)
    entries: list[dict[str, Any]] = []
    for e in root.findall(f"{ATOM}entry"):
        links = e.findall(f"{ATOM}link")
        entries.append(
            {
                "id": (e.findtext(f"{ATOM}id") or "").strip(),
                "title": (e.findtext(f"{ATOM}title") or "").strip(),
                "summary": (e.findtext(f"{ATOM}summary") or "").strip(),
                "published": (e.findtext(f"{ATOM}published") or "").strip(),
                "updated": (e.findtext(f"{ATOM}updated") or "").strip(),
                "authors": [
                    (a.findtext(f"{ATOM}name") or "").strip()
                    for a in e.findall(f"{ATOM}author")
                    if (a.findtext(f"{ATOM}name") or "").strip()
                ],
                "pdf_url": next(
                    (l.get("href") or "" for l in links if l.get("type") == "application/pdf"), ""
                ),
            }
        )
    return entries


def clean_text(text: str) -> str:
    """压掉换行与多余空白（Atom title/summary 常内嵌换行）。"""
    return " ".join((text or "").split())


def author_names(raw: Any) -> list[str]:
    """作者字段兼容 list[str] / list[dict(name=...)] / None。"""
    out: list[str] = []
    for a in raw or []:
        if isinstance(a, str) and a.strip():
            out.append(a.strip())
        elif isinstance(a, dict) and (a.get("name") or "").strip():
            out.append(a["name"].strip())
    return out
