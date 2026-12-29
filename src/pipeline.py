"""统一入口：collect 采集归档，generate 生成知识库/看板/周报。"""

from __future__ import annotations

import argparse
import logging
import sys
import urllib.error
from datetime import datetime, time, timezone

from .classify import apply_classification
from .collectors import (
    collect_alphaxiv,
    collect_arxiv,
    collect_classics,
    collect_hf_daily,
    collect_hn,
    collect_paper_insight,
    collect_papers_cool,
    collect_rss,
)
from .collectors.http_util import CollectorError, configure_rate_limit, http_get
from .models import (
    CONTENT_DIR,
    SITE_DIR,
    Record,
    dedupe_news,
    load_records,
    load_sources_config,
    merge_records,
    save_records,
)
from .score import apply_scores
from .generate.digest import data_anchor, render_digest
from .pdf_extract import extract_all, extract_paper, extractive_summary
from .generate.knowledge import render_paper_cards, render_topics
from .generate.queue import render_queue
from .generate.radar_feed import render_radar_feed
from .generate.site import render_site
from .triage import apply_relevance

log = logging.getLogger("aurora.pipeline")

_SOURCES = [
    ("arxiv", collect_arxiv),
    ("papers_cool", collect_papers_cool),
    ("paper_insight", collect_paper_insight),
    ("alphaxiv", collect_alphaxiv),
    ("hf_daily", collect_hf_daily),
    ("hn", collect_hn),
    ("rss", collect_rss),
    ("classics", collect_classics),
]


def _setup_rate_limit() -> None:
    """collect / fetch 共用：把 config/sources.json → rate_limit 装进 http_util。"""
    rl = load_sources_config().get("rate_limit", {})
    if rl.get("enabled"):
        configure_rate_limit(
            rl.get("min_interval_sec", {}),
            default_interval=float(rl.get("global_min_interval_sec", 1.0)),
            max_retries=int(rl.get("max_retries", 2)),
            backoff_sec=float(rl.get("backoff_sec", 10.0)),
        )


def collect() -> None:
    """采集 → 增量合并 → 打标 → 评分 → 写 data/records.jsonl。"""
    _setup_rate_limit()
    cfg = load_sources_config()  # 源开关（节流配置已装进 http_util）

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
    merged = apply_relevance(merged)
    # 归档域闸：打标为空的 paper 不入库（hf_daily 双闸哲学推广到全流水线）。
    # data/ 是自动驾驶观测站的归档，不是全网 ML 论文集；news/dataset 豁免
    # （行业页 P4 才消费，且新闻常缺关键词）。被剔记录留在 git 历史里，
    # 关键词日后扩充时 365 天 lookback 的源会重新送回。
    kept = [r for r in merged if r.type != "paper" or r.topics or r.meta.get("classic")]
    dropped = len(merged) - len(kept)
    if dropped:
        log.info("domain gate: %d 篇域外/未命中 paper 不入归档", dropped)
    before_dedupe = len(kept)
    kept = dedupe_news(kept)
    if len(kept) != before_dedupe:
        log.info("news dedupe: %d 条同题新闻归并", before_dedupe - len(kept))
    save_records(kept)
    log.info("collect done: %d incoming, %d total", len(incoming), len(kept))


def rescore() -> None:
    """离线全量重算：打标 → frontier → relevance，不联网、不增删记录。

    时间锚定到 data_anchor（最新 collected_at 日期）而非 wall clock，
    同一份 records 隔多久重跑字节一致（与 generate 的数据水位口径一致）。
    """
    records = load_records()
    anchor = data_anchor(records)
    now = datetime.combine(anchor, time.max, tzinfo=timezone.utc) if anchor else None
    records = apply_classification(records)
    records = apply_scores(records, now=now)
    records = apply_relevance(records)
    save_records(records)
    log.info("rescore done: %d records, anchor=%s", len(records), anchor)


def generate() -> None:
    """读 data/records.jsonl → 生成产物：精读队列 + 知识库 + 周报 + 整站。"""
    records = load_records()
    log.info("loaded %d records", len(records))
    queue_path = render_queue(records, CONTENT_DIR)
    log.info("queue written: %s", queue_path)
    topic_paths = render_topics(records, CONTENT_DIR)
    log.info("topics written: %s", ", ".join(str(p.relative_to(CONTENT_DIR)) for p in topic_paths))
    created, skipped = render_paper_cards(records, CONTENT_DIR)
    log.info("paper cards: +%d new, %d skipped（已存在不覆盖）", len(created), skipped)
    digest_path = render_digest(records, CONTENT_DIR)
    log.info("digest written: %s", digest_path or "（空库，跳过）")
    site_paths = render_site(records, SITE_DIR)
    log.info("site written: %d pages under site/", len(site_paths))
    feed_path = render_radar_feed(records, SITE_DIR)
    log.info("radar feed: %s", feed_path or "（空库，跳过）")


def reading_task(paper_id: str) -> None:
    """输出给 paper-analyzer 的精读任务简报；PDF 不存在时先复用 fetch 下载（跳过已有 PDF）。

    不创建 content/papers/arXiv_<id>/ 目录（那是 done 判据，由 paper-analyzer 产物建立）。
    """
    given = paper_id.strip()
    if not given:
        raise CollectorError("reading-task 需要 arxiv:<id>")
    if given.startswith("arxiv:"):
        raw = given.removeprefix("arxiv:")
    elif ":" in given:
        raise CollectorError(f"reading-task 仅支持 arxiv:<id>（收到 {given}）")
    else:
        raw = given
    if not raw:
        raise CollectorError("reading-task 需要 arxiv:<id>")
    canonical = f"arxiv:{raw}"
    rec = next((r for r in load_records() if r.id == canonical), None)
    if rec is None:
        raise CollectorError(f"未找到记录: {canonical}（先 collect？）")
    if rec.type != "paper":
        raise CollectorError(f"不是 paper 记录: {canonical}")
    fetch(canonical)
    pdf = CONTENT_DIR / "papers" / f"arXiv_{raw}.pdf"
    out_dir = CONTENT_DIR / "papers" / f"arXiv_{raw}"
    hits = "、".join(rec.meta.get("read_hits") or []) or "—"
    lines = [
        f"# 精读任务 {canonical}",
        "",
        f"- 标题：{rec.title}",
        f"- 发布时间：{rec.published_at[:10] if rec.published_at else '—'}",
        f"- 链接：{rec.url}",
        f"- 主题：{', '.join(rec.topics) or '—'} ｜ 精读方向：{rec.meta.get('read_domain') or '—'} ｜ relevance：{rec.meta.get('relevance', 0)}",
        f"- 命中：{hits}",
        f"- PDF：`{pdf}`",
        f"- 预期产物目录：`{out_dir}/`（由 paper-analyzer 落盘；目录存在后队列自动转「已完成」）",
        "",
        "## 交给 paper-analyzer",
        "",
        f"把 `{pdf}` 作为输入，产物落在 `{out_dir}/`；完成后跑 `python -m src.pipeline generate` 刷新队列。",
    ]
    print("\n".join(lines))


def fetch(paper_id: str) -> None:
    """按需下载论文 PDF 到 content/papers/arXiv_<id>.pdf，作为 paper-analyzer 精读的输入。

    精读是显式的单篇动作，PDF 库随精读生长，不做全量归档。已存在即跳过——
    这同时是版本固化：精读报告引用的原文以首次下载的版本为准，不随 arXiv
    更新漂移；PDF 入 git，git 历史即下载账本。精读产物（报告/底稿/代码）由
    paper-analyzer 落在同目录的 arXiv_<id>/ 下，属人工区，流水线永不覆盖。
    """
    paper_id = paper_id.strip().removeprefix("arxiv:")
    target = CONTENT_DIR / "papers" / f"arXiv_{paper_id}.pdf"
    if target.exists():
        log.info("已存在，跳过：%s", target)
        return
    url = f"https://arxiv.org/pdf/{paper_id}"
    _setup_rate_limit()  # 批量精读连发 fetch 时同样守 arXiv 的 6 秒礼节间隔
    try:
        raw = http_get(url)
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise CollectorError(f"fetch failed: {url}: {exc}") from exc
    if not raw.startswith(b"%PDF"):
        raise CollectorError(f"not a PDF (id 正确吗？): {url}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    log.info("fetched %s (%.1f KB) -> %s", url, len(raw) / 1024, target)
    log.info("精读：把该路径喂给 paper-analyzer，产物会落在 content/papers/arXiv_%s/", paper_id)


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    parser = argparse.ArgumentParser(prog="aurora", description="Aurora Autonomy pipeline")
    parser.add_argument(
        "command", nargs="?", default="all",
        choices=["collect", "generate", "fetch", "reading-task", "pdf-text", "rescore", "all"],
        help="collect 采集归档 / generate 生成产物 / fetch 下载 PDF / reading-task 精读简报 / pdf-text 提取 PDF 文本 / rescore 离线重算",
    )
    parser.add_argument("paper_id", nargs="?", help="fetch/reading-task/pdf-text 用：arXiv id（arxiv:2609.39841 或裸 id）")
    parser.add_argument("--force", action="store_true", help="pdf-text 用：已存在 .txt 也重新提取")
    args = parser.parse_args(argv)

    if args.command == "fetch":
        if not args.paper_id:
            parser.error("fetch 需要 paper_id，例如：python -m src.pipeline fetch arxiv:2609.39841")
        try:
            fetch(args.paper_id)
        except CollectorError as exc:
            log.error("%s", exc)
            return 1
        return 0
    if args.command == "pdf-text":
        try:
            if args.paper_id:
                txt_path, text = extract_paper(args.paper_id, force=args.force)
                print(f"文本：{txt_path}\n字数：{len(text)}\n\n## 抽取式摘要\n\n{extractive_summary(text)}")
            else:
                paths = extract_all(force=args.force)
                log.info("pdf-text done: %d 篇 → %s", len(paths), ", ".join(p.name for p in paths) or "（无 PDF）")
        except CollectorError as exc:
            log.error("%s", exc)
            return 1
        return 0
    if args.command == "reading-task":
        if not args.paper_id:
            parser.error("reading-task 需要 paper_id，例如：python -m src.pipeline reading-task arxiv:2609.39841")
        try:
            reading_task(args.paper_id)
        except CollectorError as exc:
            log.error("%s", exc)
            return 1
        return 0
    if args.command == "rescore":
        rescore()
        return 0
    if args.command in {"collect", "all"}:
        collect()
    if args.command in {"generate", "all"}:
        generate()
    return 0


if __name__ == "__main__":
    sys.exit(main())
