from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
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


def load_topics_config() -> dict[str, Any]:
    return load_json(CONFIG_DIR / "topics.json")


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
    # 按 published_at 降序，同 id 只保留一条
    merged: dict[str, Record] = {}
    for r in records:
        merged[r.id] = r
    ordered = sorted(
        merged.values(),
        key=lambda r: (r.published_at or r.collected_at or ""),
        reverse=True,
    )
    with path.open("w", encoding="utf-8") as f:
        for r in ordered:
            f.write(json.dumps(r.to_dict(), ensure_ascii=False) + "\n")


def merge_records(existing: list[Record], incoming: list[Record]) -> list[Record]:
    by_id: dict[str, Record] = {r.id: r for r in existing}
    for rec in incoming:
        if rec.id in by_id:
            old = by_id[rec.id]
            rec.collected_at = utc_now_iso()
            if not rec.abstract and old.abstract:
                rec.abstract = old.abstract
            if not rec.topics and old.topics:
                rec.topics = old.topics
            if rec.frontier_score < old.frontier_score:
                rec.frontier_score = old.frontier_score
        by_id[rec.id] = rec
    return list(by_id.values())
