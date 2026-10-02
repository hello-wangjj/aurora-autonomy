"""周报生成：records → content/digests/YYYY-Wnn.md。

只生成「本周」一份：取 published_at（UTC）落在当前 ISO 周的条目。周界用
发布时间——它是论文的稳定属性；collected_at 会被幂等合并刷新，14 天
lookback 的源重复采集会把旧文反复拖进周报，不能当周界。行业条目 =
news / dataset（HN / RSS 接入 P1+ 后自动变富）。锚点内生成区整段重建，
锚点外「编者按」人工区生成器不碰；旧周文件生成后不再回写。
"""

from __future__ import annotations

from datetime import date, datetime, timezone
from pathlib import Path

from ..models import Record, load_sources_config, load_topics_config
from .anchor import render_generated, write_with_anchors


def _pub_date(rec: Record) -> date | None:
    try:
        return date.fromisoformat(rec.published_at[:10])
    except (ValueError, TypeError):
        return None


def _line(rec: Record, topic_names: dict[str, str]) -> str:
    title = f"[{rec.title}]({rec.url})" if rec.url else rec.title
    topics = "、".join(topic_names.get(t, t) for t in (rec.topics or [])) or "—"
    return f"- **{rec.frontier_score:.1f}** ｜ {title} — `{rec.id}` ｜ {topics} ｜ {rec.published_at[:10]}"


def render_digest(records: list[Record], content_dir: Path) -> Path:
    """汇总本周（ISO 周，UTC）发布的条目 → content/digests/YYYY-Wnn.md。"""
    top_papers = int(load_sources_config().get("digest", {}).get("top_papers", 12))
    topic_names = {t["id"]: t.get("name", t["id"]) for t in load_topics_config()["topics"]}

    year, week, _ = datetime.now(timezone.utc).isocalendar()
    monday = date.fromisocalendar(year, week, 1)
    sunday = date.fromisocalendar(year, week, 7)

    week_recs = [r for r in records if (d := _pub_date(r)) and monday <= d <= sunday]
    papers = sorted(
        (r for r in week_recs if r.type == "paper"), key=lambda r: r.frontier_score, reverse=True
    )
    others = sorted(
        (r for r in week_recs if r.type != "paper"), key=lambda r: r.frontier_score, reverse=True
    )

    lines = [f"## 论文（本周 {len(papers)} 篇，按前沿分取前 {top_papers}）", ""]
    lines.extend(_line(r, topic_names) for r in papers[:top_papers])
    if not papers:
        lines.append("（空）")
    if len(papers) > top_papers:
        lines.extend(["", f"其余 {len(papers) - top_papers} 篇见 site/papers/ 论文看板（主题筛选 + 前沿分排序）。"])
    lines.extend(["", f"## 行业与数据集（本周 {len(others)} 条）", ""])
    lines.extend(_line(r, topic_names) for r in others)
    if not others:
        lines.append("（空——行业源 HN / RSS 接入后自动变富）")

    generated = render_generated("\n".join(lines))
    path = content_dir / "digests" / f"{year}-W{week:02d}.md"
    skeleton = (
        f"# 周报 {year}-W{week:02d}\n\n"
        f"> 覆盖 {monday} ~ {sunday}（UTC）发布的条目，由 `src/generate/digest.py` 生成；旧周文件不回写。\n"
        "> 锚点内是生成区（整段重建）；「编者按」是人工区，生成器不碰。\n\n"
        "## 编者按（人工维护，生成器不碰）\n\n1. \n\n"
    )
    write_with_anchors(path, skeleton + generated + "\n", generated)
    return path
