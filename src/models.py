from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"
DATA_DIR = ROOT / "data"
CONTENT_DIR = ROOT / "content"
SITE_DIR = ROOT / "site"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


@lru_cache(maxsize=1)
def load_topics_config() -> dict[str, Any]:
    return load_json(CONFIG_DIR / "topics.json")


@lru_cache(maxsize=1)
def load_sources_config() -> dict[str, Any]:
    return load_json(CONFIG_DIR / "sources.json")


@dataclass
class Record:
    id: str
    type: str
    title: str
    authors: list[str]
    abstract: str
    url: str
    pdf_url: str = ""
    source: str = ""
    topics: list[str] = field(default_factory=list)
    published_at: str = ""
    collected_at: str = ""
    frontier_score: float = 0.0
    meta: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Record":
        known = {f for f in cls.__dataclass_fields__}
        payload = {k: v for k, v in data.items() if k in known}
        payload.setdefault("authors", [])
        payload.setdefault("topics", [])
        payload.setdefault("meta", {})
        return cls(**payload)


def load_records(path: Path | None = None) -> list[Record]:
    path = path or (DATA_DIR / "records.jsonl")
    if not path.exists():
        return []
    records: list[Record] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            records.append(Record.from_dict(json.loads(line)))
    return records


def save_records(records: list[Record], path: Path | None = None) -> None:
    path = path or (DATA_DIR / "records.jsonl")
    path.parent.mkdir(parents=True, exist_ok=True)
    # 同 id 后写覆盖（上游 merge_records 已保证唯一）；输出按 published_at 降序
    merged: dict[str, Record] = {}
    for r in records:
        merged[r.id] = r
    ordered = sorted(
        merged.values(),
        key=lambda r: (r.published_at or r.collected_at or ""),
        reverse=True,
    )
    # 原子写：先写临时文件再替换，中途被杀不会留残缺 JSONL
    tmp = path.with_suffix(".jsonl.tmp")
    with tmp.open("w", encoding="utf-8") as f:
        for r in ordered:
            f.write(json.dumps(r.to_dict(), ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def _norm_title(title: str) -> str:
    return re.sub(r"[\W_]+", " ", (title or "").lower()).strip()


def _news_strength(rec: Record) -> tuple:
    meta = rec.meta or {}
    return (
        float(rec.frontier_score or 0),
        int(meta.get("upvotes") or 0),
        int(meta.get("comments") or 0),
        len(rec.abstract or ""),
    )


def dedupe_news(records: list[Record]) -> list[Record]:
    """同题新闻去重：标题归一（小写、去标点空白）后同一标题只留信号最强的一条。

    跨源转载 / HN 同题多帖的链接（id）不同，canonical id 归并拦不住；
    按标题兜一道，在 collect 每轮合并后重算（幂等），paper/dataset 不动。
    """
    best: dict[str, tuple[int, Record]] = {}
    out: list[Record] = []
    for rec in records:
        key = _norm_title(rec.title) if rec.type == "news" else ""
        if not key:
            out.append(rec)
            continue
        hit = best.get(key)
        if hit is None:
            best[key] = (len(out), rec)
            out.append(rec)
        elif _news_strength(rec) > _news_strength(hit[1]):
            out[hit[0]] = rec
            best[key] = (hit[0], rec)
    return out


def merge_records(existing: list[Record], incoming: list[Record]) -> list[Record]:
    """按 id 幂等合并。

    有 arXiv id 的记录统一用 arxiv:<id> 作 canonical id，所以同一篇论文
    从多个源进来会落在这一个 id 上：incoming 优先（更新鲜），旧记录只补缺，
    meta.sources 追加去重（"几个源都见过它"本身就是热度信号）。
    topics 与 frontier_score 不在这里处理——流水线随后对全量重打标重算分。
    """
    by_id: dict[str, Record] = {r.id: r for r in existing}
    for rec in incoming:
        old = by_id.get(rec.id)
        if old is None:
            rec.meta.setdefault("sources", [rec.source] if rec.source else [])
            by_id[rec.id] = rec
            continue
        incoming_source = rec.source
        if old.source and rec.source != old.source:
            rec.source = old.source  # 主源以首次收录为准
        sources = list(old.meta.get("sources") or ())
        if not sources and old.source:
            sources = [old.source]
        if incoming_source and incoming_source not in sources:
            sources.append(incoming_source)
        # meta 字段级合并：incoming 非空字段优先，old 其余字段必须保留
        # （hf_daily 的 upvotes、alphaxiv 的 github_url 不能被后进源的空 meta 冲掉），
        # 0/False 是合法信号值，不算空。
        merged_meta = dict(old.meta)
        for k, v in rec.meta.items():
            if v not in (None, "", [], {}):
                merged_meta[k] = v
        merged_meta["sources"] = sources
        rec.meta = merged_meta
        if len(rec.abstract or "") < len(old.abstract or ""):
            rec.abstract = old.abstract  # 截断摘要（如 alphaxiv snippet）不回退全量
        rec.title = rec.title or old.title
        rec.pdf_url = rec.pdf_url or old.pdf_url
        rec.authors = rec.authors or old.authors
        rec.published_at = rec.published_at or old.published_at
        rec.collected_at = utc_now_iso()
        by_id[rec.id] = rec
    return list(by_id.values())
