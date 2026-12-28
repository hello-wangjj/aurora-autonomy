"""周报生成：records → content/digests/YYYY-Wnn.md + 周分组共享口径。

周界用 published_at（UTC ISO 周）——它是论文的稳定属性；collected_at 会被
幂等合并刷新，14 天 lookback 的源重复采集会把旧文反复拖进周报，不能当周界。
行业条目 = 域内 news / dataset（topics 非空——HN/RSS 未命中关键词的条目是
检索噪声，不进周报）。锚点内生成区整段重建，锚点外「编者按」人工区生成器
不碰；旧周文件生成后不再回写。week_selection / weeks_present 同时供站点
周报页（generate/site.py）使用，保证 Markdown 与站点同口径。
"""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

from ..models import Record, load_sources_config, load_topics_config
from .anchor import render_generated, write_with_anchors


def _pub_date(rec: Record) -> date | None:
    try:
        return date.fromisoformat(rec.published_at[:10])
    except (ValueError, TypeError):
        return None


def data_anchor(records: list[Record]) -> date | None:
    """数据锚点：记录中最新的 collected_at 日期（UTC）；空库返回 None。

    generate 的“今天”从数据来而不是从 wall clock 来——同一份 records.jsonl
    任何时候重跑字节级一致，不再每周二塌陷成空首页。
    """
    stamps = [r.collected_at[:10] for r in records if r.collected_at]
    if stamps:
        try:
            return date.fromisoformat(max(stamps))
        except ValueError:
            pass
    pubs = [d for r in records if (d := _pub_date(r))]
    return max(pubs) if pubs else None


def recent_selection(records: list[Record], anchor: date, days: int, top_papers: int) -> dict:
    """锚点日往前 days 天（含锚点日）的滚动窗口：论文按前沿分降序取前 top_papers，
    行业条目 = 域内 news / dataset（topics 非空）按前沿分降序。首页脉冲与精选用。"""
    start = anchor - timedelta(days=days - 1)
    window = [
        r
        for r in records
        if not r.meta.get("classic") and (d := _pub_date(r)) and start <= d <= anchor
    ]
    papers = sorted(
        (r for r in window if r.type == "paper"), key=lambda r: r.frontier_score, reverse=True
    )
    others = sorted(
        (r for r in window if r.type != "paper" and r.topics),
        key=lambda r: r.frontier_score,
        reverse=True,
    )
    return {
        "start": start,
        "end": anchor,
        "papers": papers,
        "papers_top": papers[:top_papers],
        "others": others,
    }


def week_selection(records: list[Record], year: int, week: int, top_papers: int) -> dict:
    """一周的汇总选择：论文按前沿分降序（截前 top_papers），行业条目 =
    域内 news / dataset（topics 非空）按前沿分降序。返回周一/周日与两个列表。"""
    monday = date.fromisocalendar(year, week, 1)
    sunday = date.fromisocalendar(year, week, 7)
    # 周报只讲本周前沿：经典种子层（meta.classic）不进周报，也不因其老发布日期产生历史周页
    week_recs = [
        r
        for r in records
        if not r.meta.get("classic") and (d := _pub_date(r)) and monday <= d <= sunday
    ]
    papers = sorted(
        (r for r in week_recs if r.type == "paper"), key=lambda r: r.frontier_score, reverse=True
    )
    others = sorted(
        (r for r in week_recs if r.type != "paper" and r.topics),
        key=lambda r: r.frontier_score,
        reverse=True,
    )
    return {
        "monday": monday,
        "sunday": sunday,
        "papers": papers,
        "papers_top": papers[:top_papers],
        "others": others,
    }


def weeks_present(records: list[Record]) -> list[tuple[int, int]]:
    """有数据的 ISO 周（年, 周）降序——站点周清单与周报同口径（排除经典种子）。"""
    weeks = {
        d.isocalendar()[:2]
        for r in records
        if not r.meta.get("classic") and (d := _pub_date(r))
    }
    return sorted(weeks, reverse=True)


def _line(rec: Record, topic_names: dict[str, str]) -> str:
    title = f"[{rec.title}]({rec.url})" if rec.url else rec.title
    topics = "、".join(topic_names.get(t, t) for t in (rec.topics or [])) or "—"
    return f"- **{rec.frontier_score:.1f}** ｜ {title} — `{rec.id}` ｜ {topics} ｜ {rec.published_at[:10]}"


def render_digest(records: list[Record], content_dir: Path) -> Path | None:
    """汇总数据锚点所在 ISO 周发布的条目 → content/digests/YYYY-Wnn.md。

    周界由数据锚点（最新 collected_at）决定，不取 wall clock——周一跑 generate
    不会凭空生成一个空的新周文件；空库返回 None（不写文件）。
    """
    top_papers = int(load_sources_config().get("digest", {}).get("top_papers", 12))
    topic_names = {t["id"]: t.get("name", t["id"]) for t in load_topics_config()["topics"]}

    anchor = data_anchor(records)
    if anchor is None:
        return None
    year, week, _ = anchor.isocalendar()
    sel = week_selection(records, year, week, top_papers)
    papers, others = sel["papers"], sel["others"]

    lines = [f"## 论文（本周 {len(papers)} 篇，按前沿分取前 {top_papers}）", ""]
    lines.extend(_line(r, topic_names) for r in sel["papers_top"])
    if not papers:
        lines.append("（空）")
    if len(papers) > top_papers:
        lines.extend(
            ["", f"其余 {len(papers) - top_papers} 篇见 site/papers/ 论文看板（主题筛选 + 前沿分排序）。"]
        )
    lines.extend(["", f"## 行业与数据集（本周 {len(others)} 条）", ""])
    lines.extend(_line(r, topic_names) for r in others)
    if not others:
        lines.append("（空——行业源 HN / RSS 接入后自动变富）")

    generated = render_generated("\n".join(lines))
    path = content_dir / "digests" / f"{year}-W{week:02d}.md"
    skeleton = (
        f"# 周报 {year}-W{week:02d}\n\n"
        f"> 覆盖 {sel['monday']} ~ {sel['sunday']}（UTC）发布的条目，由 `src/generate/digest.py` 生成；旧周文件不回写。\n"
        "> 锚点内是生成区（整段重建）；「编者按」是人工区，生成器不碰。\n\n"
        "## 编者按（人工维护，生成器不碰）\n\n1. \n\n"
    )
    write_with_anchors(path, skeleton + generated + "\n", generated)
    return path
