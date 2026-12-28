"""知识库骨架生成：records → content/topics/<id>.md + content/papers/<id>.md。

主题页：锚点外「导读」人工区 + 锚点内条目索引生成区（按前沿分取前 K，
整段重建）。论文卡片：frontier ≥ min_card_score 且 relevance ≥
min_card_relevance 的快照（摘要 + 链接 + 标签 + 信号 + 空白笔记区），
新卡门槛同时卡「当时热」和「值得精读」，把比例压在约前 15%；已存在即
跳过——卡片是知识锚点不是实时视图，
分数漂移与重新打标都不回写（实时分数看 site/papers/），写进卡片的
人工笔记天然安全。阈值与条数见 config/sources.json → knowledge。
"""

from __future__ import annotations

import re
import statistics
from pathlib import Path

from ..models import Record, load_sources_config, load_topics_config
from .anchor import render_generated, write_with_anchors


def _card_filename(record_id: str) -> str:
    """arxiv:2609.02162 → arXiv_2609.02162.md（与 PDF 命名对齐）；pi:xxx → pi_xxx.md。"""
    prefix, _, suffix = record_id.partition(":")
    prefix = {"arxiv": "arXiv"}.get(prefix, prefix)
    return f"{prefix}_{re.sub(r'[^A-Za-z0-9._-]', '_', suffix)}.md"


def _entry(rec: Record) -> str:
    title = f"[{rec.title}]({rec.url})" if rec.url else rec.title
    bits = [f"frontier {rec.frontier_score:.1f}", rec.published_at[:10] or "—"]
    if rec.meta.get("github_url"):
        bits.append("code↗")
    elif rec.meta.get("code_status") == "open_source":
        bits.append("code✓")
    if rec.meta.get("venue"):
        bits.append(str(rec.meta["venue"]))
    if rec.meta.get("upvotes"):
        bits.append(f"▲{rec.meta['upvotes']}")
    return f"- {title} — `{rec.id}` ｜ {' ｜ '.join(bits)}"


def topic_stats(
    records: list[Record], topic_id: str, size: int
) -> tuple[int, float, float, list[Record]]:
    """主题口径：成员数 / 前沿分中位 / 最高 / 按前沿分前 size 条目（同分新文在前）。
    content/topics 的 Markdown 与站点主题页（generate/site.py）共用，保证两处一致。"""
    members = [r for r in records if topic_id in (r.topics or [])]
    if not members:
        return 0, 0.0, 0.0, []
    scores = [r.frontier_score for r in members]
    top = sorted(members, key=lambda r: (r.frontier_score, r.published_at or ""), reverse=True)[:size]
    return len(members), float(statistics.median(scores)), max(scores), top


def _topic_body(records: list[Record], topic_id: str, size: int) -> str:
    n, med, top_score, top = topic_stats(records, topic_id, size)
    if not n:
        return "## 主题脉象\n\n（空）\n\n## 近期条目\n\n（空）"
    lines = [
        "## 主题脉象",
        "",
        f"共 {n} 篇 ｜ 前沿分中位 {med:.1f} ｜ 最高 {top_score:.1f}",
        "",
        f"## 近期条目（按前沿分，前 {len(top)}）",
        "",
    ]
    lines.extend(_entry(r) for r in top)
    return "\n".join(lines)


def render_topics(records: list[Record], content_dir: Path) -> list[Path]:
    """每主题一页骨架（content/topics/<id>.md）：导读人工区 + 条目索引生成区。"""
    size = int(load_sources_config().get("knowledge", {}).get("topic_index_size", 24))
    written: list[Path] = []
    for topic in load_topics_config()["topics"]:
        tid = topic["id"]
        generated = render_generated(_topic_body(records, tid, size))
        path = content_dir / "topics" / f"{tid}.md"
        skeleton = (
            f"# {topic['name']}\n\n"
            f"> {topic.get('description', '')}\n>\n"
            "> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。\n\n"
            "## 导读（人工维护，生成器不碰）\n\n"
            "（待写：这个主题的技术脉络、值得追的原因与个人判断。）\n\n"
        )
        write_with_anchors(path, skeleton + generated + "\n", generated)
        written.append(path)
    return written


def _card_markdown(
    rec: Record,
    topic_names: dict[str, str],
    threshold: float,
    min_relevance: float,
    *,
    classic: bool = False,
) -> str:
    meta = rec.meta or {}
    rel = f" ｜ **relevance**：{meta['relevance']}" if meta.get("relevance") is not None else ""
    seen = meta.get("sources") or []
    src = rec.source + (f"（多源：{'、'.join(seen)}）" if len(seen) > 1 else "")
    links = []
    if rec.url:
        links.append(f"[摘要]({rec.url})")
    if rec.pdf_url:
        links.append(f"[PDF]({rec.pdf_url})")
    if meta.get("github_url"):
        links.append(f"[代码]({meta['github_url']})")
    signals = []
    if meta.get("venue"):
        signals.append(f"venue {meta['venue']}")
    if meta.get("code_status"):
        signals.append(f"code {meta['code_status']}")
    if meta.get("upvotes"):
        signals.append(f"▲ {meta['upvotes']}")
    gate = (
        "经典论文卡片（经典种子层，不受 frontier 衰减门槛限制）"
        if classic
        else f"高分论文卡片（frontier ≥ {threshold:g}、relevance ≥ {min_relevance:g}）"
    )
    lines = [
        f"# {rec.title}",
        "",
        f"> 由 `src/generate/knowledge.py` 生成的{gate}，"
        "生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。",
        "",
        f"- **id**：`{rec.id}`",
        f"- **前沿分**：{rec.frontier_score:.1f}{rel}",
        f"- **主题**：{'、'.join(topic_names.get(t, t) for t in (rec.topics or [])) or '—'}",
        f"- **发布**：{rec.published_at[:10] or '—'} ｜ **来源**：{src}",
    ]
    if links:
        lines.append(f"- **链接**：{' ｜ '.join(links)}")
    if signals:
        lines.append(f"- **信号**：{' ｜ '.join(signals)}")
    abstract = re.sub(r"\s+", " ", rec.abstract or "").strip() or "（无摘要）"
    lines += ["", "## 摘要", "", abstract, "", "## 笔记（人工维护，生成器不碰）", "", "1. ", ""]
    return "\n".join(lines)


def render_paper_cards(records: list[Record], content_dir: Path) -> tuple[list[Path], int]:
    """为高分论文建卡（content/papers/arXiv_<id>.md，已存在即跳过）。
    返回（新建路径列表, 已存在跳过数）。"""
    knowledge_cfg = load_sources_config().get("knowledge", {})
    threshold = float(knowledge_cfg.get("min_card_score", 60))
    min_relevance = float(knowledge_cfg.get("min_card_relevance", 0))
    topic_names = {t["id"]: t.get("name", t["id"]) for t in load_topics_config()["topics"]}
    papers_dir = content_dir / "papers"
    papers_dir.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []
    skipped = 0
    for rec in records:
        if rec.type != "paper":
            continue
        classic = bool(rec.meta.get("classic"))
        if not classic and (
            rec.frontier_score < threshold
            or float(rec.meta.get("relevance") or 0) < min_relevance
        ):
            continue
        path = papers_dir / _card_filename(rec.id)
        if path.exists():
            skipped += 1
            continue
        path.write_text(
            _card_markdown(rec, topic_names, threshold, min_relevance, classic=classic),
            encoding="utf-8",
        )
        created.append(path)
    return created, skipped
