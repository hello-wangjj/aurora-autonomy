"""精读队列生成：records → content/papers/queue.md。

queue.md 是投影，删了可重建。锚点机制见 ./anchor.py：生成区（锚点内）
每次整段重写；锚点外是人工区（如"我的精读顺序"），生成器不碰。
"""

from __future__ import annotations

from pathlib import Path

from ..classify import matching_keywords
from ..models import Record, load_topics_config
from ..triage import load_reading_profile
from .anchor import render_generated, write_with_anchors

_HEADER = """# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

"""


def _status(papers_dir: Path, arxiv_id: str) -> str:
    """done（产物目录在）> fetched（PDF 在）> todo。"""
    if (papers_dir / f"arXiv_{arxiv_id}").is_dir():
        return "done"
    if (papers_dir / f"arXiv_{arxiv_id}.pdf").exists():
        return "fetched"
    return "todo"


def _entry(rec: Record, papers_dir: Path) -> str:
    hits = "、".join(rec.meta.get("read_hits") or []) or "—"
    repro = []
    if rec.meta.get("github_url"):
        repro.append(f"代码 ✓ {rec.meta['github_url']}")
    if rec.meta.get("venue"):
        repro.append(f"venue {rec.meta['venue']}")
    repro_txt = " ｜ ".join(repro) if repro else "无开源/会议信息"
    action = (
        f"`python -m src.pipeline fetch {rec.id}` → paper-analyzer 精读"
        if rec.id.startswith("arxiv:")
        else "（非 arXiv id，需自行获取 PDF）"
    )
    classic_mark = "（经典）" if rec.meta.get("classic") else ""
    return (
        f"- [ ] **{rec.id}** — {rec.title}{classic_mark}（relevance {rec.meta.get('relevance')}）\n"
        f"  命中：{hits} ｜ frontier {rec.frontier_score} ｜ {rec.published_at[:10]} ｜ {repro_txt}\n"
        f"  动作：{action}"
    )


def _candidates(records: list[Record]) -> list[Record]:
    """精读候选：relevance ≥ min_relevance；另加快速筛选豁免（如雷达：
    命中 quick_filters 关键词且 relevance ≥ quick_filter_min_relevance[id]）。"""
    profile = load_reading_profile()
    threshold = float(profile.get("min_relevance", 45))
    qf_min = profile.get("quick_filter_min_relevance") or {}
    quick = {
        f["id"]: f.get("keywords", [])
        for f in load_topics_config().get("quick_filters", [])
    }
    out: list[Record] = []
    for rec in records:
        if rec.meta.get("classic"):  # 经典种子层全量进队列，不受 relevance 阈值限制
            out.append(rec)
            continue
        rel = float(rec.meta.get("relevance") or 0)
        if rel >= threshold:
            out.append(rec)
            continue
        text = f"{rec.title} {rec.abstract}"
        for fid, min_rel in qf_min.items():
            if rel >= float(min_rel) and matching_keywords(quick.get(fid, []), text):
                out.append(rec)
                break
    return out


def _render_body(records: list[Record], papers_dir: Path) -> str:
    profile = load_reading_profile()
    domain_name = {i["id"]: i.get("name", i["id"]) for i in profile.get("interests", [])}

    todo: dict[str, list[Record]] = {}
    fetched: list[Record] = []
    done: list[Record] = []
    for rec in sorted(records, key=lambda r: (-float(r.meta.get("relevance") or 0), r.id)):
        status = _status(papers_dir, rec.id.removeprefix("arxiv:"))
        if status == "done":
            done.append(rec)
        elif status == "fetched":
            fetched.append(rec)
        else:
            todo.setdefault(rec.meta.get("read_domain") or "_unsorted", []).append(rec)

    lines: list[str] = [f"## 待精读（{sum(len(v) for v in todo.values())} 篇）", ""]
    for domain_id, recs in sorted(todo.items(), key=lambda kv: -len(kv[1])):
        lines.append(f"### {domain_name.get(domain_id, domain_id)}（{len(recs)} 篇）")
        lines.append("")
        lines.extend(_entry(r, papers_dir) for r in recs)
        lines.append("")

    lines.append(f"## 已下载 PDF，待精读（{len(fetched)} 篇）")
    lines.append("")
    lines.extend((_entry(r, papers_dir) for r in fetched) if fetched else ["（空）"])
    lines.append("")

    lines.append(f"## 已完成精读（{len(done)} 篇）")
    lines.append("")
    if done:
        for r in done:
            aid = r.id.removeprefix("arxiv:")
            lines.append(f"- [x] **{r.id}** — {r.title}（产物：content/papers/arXiv_{aid}/）")
    else:
        lines.append("（空）")
    return "\n".join(lines)


def render_queue(records: list[Record], content_dir: Path) -> Path:
    """全量重写 queue.md 的生成区；无文件时创建骨架。返回写入路径。"""
    candidates = _candidates(records)

    papers_dir = content_dir / "papers"
    papers_dir.mkdir(parents=True, exist_ok=True)
    queue_path = papers_dir / "queue.md"
    body = _render_body(candidates, papers_dir)
    generated = render_generated(body)
    skeleton = (
        _HEADER
        + generated
        + "\n\n## 我的精读顺序（人工维护，生成器不碰）\n\n1. \n"
    )
    write_with_anchors(queue_path, skeleton, generated)
    return queue_path
