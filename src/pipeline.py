"""统一入口：collect 采集归档，generate 生成知识库/看板/周报。"""

from __future__ import annotations

import argparse
import logging
import sys

from .classify import apply_classification
from .collectors import (
    collect_alphaxiv,
    collect_arxiv,
    collect_hf_daily,
    collect_hn,
    collect_paper_insight,
    collect_papers_cool,
    collect_rss,
)
from .collectors.http_util import CollectorError, configure_rate_limit
from .models import Record, load_records, load_sources_config, merge_records, save_records
from .score import apply_scores

log = logging.getLogger("aurora.pipeline")

_SOURCES = [
    ("arxiv", collect_arxiv),
    ("papers_cool", collect_papers_cool),
    ("paper_insight", collect_paper_insight),
    ("alphaxiv", collect_alphaxiv),
    ("hf_daily", collect_hf_daily),
    ("hn", collect_hn),
    ("rss", collect_rss),
]


def collect() -> None:
    """采集 → 增量合并 → 打标 → 评分 → 写 data/records.jsonl。"""
    cfg = load_sources_config()
    rl = cfg.get("rate_limit", {})
    if rl.get("enabled"):
        configure_rate_limit(
            rl.get("min_interval_sec", {}),
            default_interval=float(rl.get("global_min_interval_sec", 1.0)),
            max_retries=int(rl.get("max_retries", 2)),
            backoff_sec=float(rl.get("backoff_sec", 10.0)),
        )

    incoming: list[Record] = []
    for name, fn in _SOURCES:
        if not cfg.get(name, {}).get("enabled", False):
            log.info("source %s disabled, skip", name)
            continue
        try:
            batch = fn()
        except NotImplementedError as exc:
            log.warning("source %s 尚未实现（%s），跳过", name, exc)
            continue
        except CollectorError as exc:
            log.warning("source %s 采集失败，降级跳过：%s", name, exc)
            continue
        log.info("source %s: %d records", name, len(batch))
        incoming.extend(batch)

    merged = merge_records(load_records(), incoming)
    merged = apply_classification(merged)
    merged = apply_scores(merged)
    save_records(merged)
    log.info("collect done: %d incoming, %d total", len(incoming), len(merged))


def generate() -> None:
    """P3/P2: 读 data/records.jsonl → knowledge / digest / site。"""
    records = load_records()
    log.info("loaded %d records", len(records))
    raise NotImplementedError("P2/P3: generate 流水线")


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    parser = argparse.ArgumentParser(prog="aurora", description="Aurora Autonomy pipeline")
    parser.add_argument("command", nargs="?", default="all", choices=["collect", "generate", "all"])
    args = parser.parse_args(argv)

    if args.command in {"collect", "all"}:
        collect()
    if args.command in {"generate", "all"}:
        try:
            generate()
        except NotImplementedError as exc:
            log.warning("generate 尚未实现（%s）— 按 PLAN.md P2/P3 推进", exc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
