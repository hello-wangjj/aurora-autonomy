"""统一入口：collect 采集归档，generate 生成知识库/看板/周报。"""

from __future__ import annotations

import argparse
import logging
import sys

from .classify import apply_classification
from .models import DATA_DIR, load_records, merge_records, save_records
from .score import apply_scores

log = logging.getLogger("aurora.pipeline")


def collect() -> None:
    """P1: 调 collectors → classify → score → 增量写入 data/records.jsonl。"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    raise NotImplementedError("P1: collect 流水线")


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
        try:
            collect()
        except NotImplementedError as exc:
            log.warning("collect 尚未实现（%s）— 按 PLAN.md P1 推进", exc)
    if args.command in {"generate", "all"}:
        try:
            generate()
        except NotImplementedError as exc:
            log.warning("generate 尚未实现（%s）— 按 PLAN.md P2/P3 推进", exc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
