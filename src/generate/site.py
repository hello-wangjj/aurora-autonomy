"""论文看板生成：records → site/papers/index.html（单页静态站）。

site/ 是纯投影，整目录删掉可重建；生成器只写 site/，永不碰 content/。
全部卡片在生成期渲染好（默认按 frontier 降序），主题筛选与排序由页内
轻量 JS 完成（显隐 + DOM 重排），无外部依赖、无构建步骤，离线可打开。
"""

from __future__ import annotations

import html
import re
from collections import Counter
from pathlib import Path

from .. import __version__
from ..models import Record, load_topics_config

_ABSTRACT_LIMIT = 260

# 主题色放 config/topics.json 每主题的 color 字段（二次 review 收敛），缺省灰
_DEFAULT_COLOR = "#5C6573"

_CSS = """
:root{--paper:#F6F4EF;--card:#FFFFFF;--ink:#141821;--sub:#5C6573;--line:#E2DDD4;
--teal:#0D9488;--amber:#D97706;--ember:#C2410C;--blue:#5B8DEF;--violet:#7C6AEF;
--mono:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);
font:400 15px/1.6 Inter,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;
-webkit-font-smoothing:antialiased}
a{color:inherit}
.mono{font-family:var(--mono)}
.topbar{position:sticky;top:0;z-index:10;display:flex;align-items:center;gap:24px;
height:56px;padding:0 32px;background:rgba(246,244,239,.9);
backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.brand{font:600 13px/1 var(--mono);letter-spacing:.14em;white-space:nowrap}
.brand-dot{display:inline-block;width:8px;height:8px;margin-right:8px;border-radius:50%;
background:linear-gradient(135deg,var(--teal),var(--violet))}
.nav{display:flex;gap:4px;margin-left:auto}
.nav-item{padding:5px 10px;border:1px solid transparent;border-radius:6px;
font-size:13px;color:var(--sub)}
.nav-item.active{color:var(--ink);font-weight:600;background:var(--card);border-color:var(--line)}
.nav-item.disabled{opacity:.4}
main{max-width:1120px;margin:0 auto;padding:40px 32px 0}
.page-head h1{margin:0;font-size:32px;font-weight:700;letter-spacing:-.01em}
.page-head .sub{margin:6px 0 0;font-size:13px;color:var(--sub)}
.filters{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:32px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.fchip{font:inherit;font-size:13px;padding:5px 12px;border:1px solid var(--line);
border-radius:999px;background:var(--card);color:var(--sub);cursor:pointer}
.fchip:hover{color:var(--ink);border-color:var(--teal)}
.fchip.active{color:#fff;background:var(--ink);border-color:var(--ink)}
.fchip .cnt{margin-left:5px;font-family:var(--mono);font-size:11px;opacity:.65}
.sort{display:flex;margin-left:auto;border:1px solid var(--line);border-radius:8px;
overflow:hidden;background:var(--card)}
.sbtn{font:inherit;font-size:13px;padding:5px 14px;border:0;background:transparent;
color:var(--sub);cursor:pointer}
.sbtn+.sbtn{border-left:1px solid var(--line)}
.sbtn.active{color:#fff;background:var(--ink)}
.result{margin:14px 0 16px;font-size:12px;color:var(--sub)}
.list{display:flex;flex-direction:column;gap:16px}
.card{display:flex;gap:14px;padding:14px 18px;background:var(--card);
border:1px solid var(--line);border-radius:12px}
.card[hidden]{display:none}
.card-main{flex:1;min-width:0}
.card-title{margin:0;font-size:16px;font-weight:600;line-height:1.45;
display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card-title a{text-decoration:none}
.card-title a:hover{color:var(--teal)}
.card-authors{margin:4px 0 0;font-size:13px;color:var(--sub);overflow:hidden;
white-space:nowrap;text-overflow:ellipsis}
.card-abstract{margin:6px 0 0;font-size:13.5px;line-height:1.65;color:var(--sub);
display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card-meta{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;margin-top:10px;
font-family:var(--mono);font-size:12px;color:var(--sub)}
.chip{padding:2px 9px;border:1px solid;border-radius:999px;font-size:11px;line-height:1.5}
.card-meta a{color:var(--teal);text-decoration:none}
.card-meta a:hover{text-decoration:underline}
.heat{display:flex;flex-direction:column;align-items:center;gap:6px;flex:none;width:44px}
.heat-track{position:relative;flex:1;width:6px;min-height:64px;border-radius:3px;
background:var(--line);overflow:hidden}
.heat-fill{position:absolute;bottom:0;left:0;width:100%;height:calc(var(--p)*1%);border-radius:3px}
.heat-num{font-family:var(--mono);font-size:11px;color:var(--sub)}
.foot{max-width:1120px;margin:48px auto 0;padding:20px 32px 48px;border-top:1px solid var(--line)}
.foot p{margin:6px 0 0;font-size:12px;color:var(--sub)}
@media (max-width:768px){
.topbar{padding:0 16px}
.nav{display:none}
main{padding:24px 16px 0}
.page-head h1{font-size:26px}
.foot{padding:20px 16px 40px;margin-top:32px}
.card{flex-direction:column}
.heat{flex-direction:row;width:100%;gap:8px}
.heat-track{flex:1;width:auto;min-height:0;height:6px}
.heat-fill{height:100%;width:calc(var(--p)*1%)}
}
"""

_JS = """
const list = document.getElementById('list');
const cards = Array.from(list.querySelectorAll('.card'));
const state = { topic: 'all', sort: 'score' };
function apply() {
  let shown = 0;
  for (const c of cards) {
    const hit = state.topic === 'all' ? true
      : state.topic === '_unclassified' ? !(c.dataset.topics || '')
      : (' ' + (c.dataset.topics || '') + ' ').includes(' ' + state.topic + ' ');
    c.hidden = !hit;
    if (hit) shown++;
  }
  const byScore = (a, b) => parseFloat(b.dataset.score) - parseFloat(a.dataset.score);
  const byDate = (a, b) => (b.dataset.date || '').localeCompare(a.dataset.date || '');
  cards.sort(state.sort === 'score' ? byScore : byDate).forEach(c => list.appendChild(c));
  document.getElementById('count').textContent = shown + ' / ' + cards.length + ' 篇';
}
document.getElementById('topic-chips').addEventListener('click', e => {
  const btn = e.target.closest('.fchip');
  if (!btn) return;
  state.topic = btn.dataset.topic;
  for (const b of e.currentTarget.querySelectorAll('.fchip')) {
    const on = b === btn;
    b.classList.toggle('active', on);
    b.setAttribute('aria-pressed', on);
  }
  apply();
});
document.getElementById('sort').addEventListener('click', e => {
  const btn = e.target.closest('.sbtn');
  if (!btn) return;
  state.sort = btn.dataset.sort;
  for (const b of e.currentTarget.querySelectorAll('.sbtn')) {
    const on = b === btn;
    b.classList.toggle('active', on);
    b.setAttribute('aria-pressed', on);
  }
  apply();
});
"""

_ROOT_REDIRECT = (
    "<!doctype html>\n"
    '<meta charset="utf-8">\n'
    "<title>Aurora Autonomy</title>\n"
    '<meta http-equiv="refresh" content="0; url=./papers/">\n'
    '<p>论文看板在 <a href="./papers/">/papers/</a>。</p>\n'
)


def _esc(text: object) -> str:
    return html.escape(str(text or ""), quote=True)


def _truncate(text: str, limit: int = _ABSTRACT_LIMIT) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0] + " …"


def _heat_color(score: float) -> str:
    if score >= 70:
        return "#C2410C"
    if score >= 40:
        return "#D97706"
    return "#0D9488"


def _chip(topic_id: str, topic_names: dict[str, str], topic_colors: dict[str, str]) -> str:
    c = topic_colors.get(topic_id, _DEFAULT_COLOR)
    return (
        f'<span class="chip" style="color:{c};background:{c}14;border-color:{c}44">'
        f"{_esc(topic_names.get(topic_id, topic_id))}</span>"
    )


def _card(rec: Record, topic_names: dict[str, str], topic_colors: dict[str, str]) -> str:
    topics = rec.topics or []
    bits: list[str] = [_chip(t, topic_names, topic_colors) for t in topics]
    if rec.published_at:
        bits.append(f"<span>{_esc(rec.published_at[:10])}</span>")
    seen = rec.meta.get("sources") or []
    src = rec.source or (seen[0] if seen else "")
    if src:
        label = _esc(src) + (f" · {len(seen)} 源" if len(seen) > 1 else "")
        bits.append(f"<span>{label}</span>")
    if rec.meta.get("venue"):
        bits.append(f"<span>{_esc(rec.meta['venue'])}</span>")
    code = rec.meta.get("github_url") or rec.meta.get("code_url")
    if code:
        bits.append(f'<a href="{_esc(code)}" target="_blank" rel="noopener">code ↗</a>')
    elif rec.meta.get("code_status") == "open_source":
        bits.append("<span>code ✓</span>")
    if rec.meta.get("upvotes"):
        bits.append(f"<span>▲ {rec.meta['upvotes']}</span>")

    authors = ""
    if rec.authors:
        head = ", ".join(_esc(a) for a in rec.authors[:3])
        authors = f'<p class="card-authors">{head}{" 等" if len(rec.authors) > 3 else ""}</p>'

    if rec.url:
        title = f'<a href="{_esc(rec.url)}" target="_blank" rel="noopener">{_esc(rec.title)}</a>'
    else:
        title = _esc(rec.title)

    score = float(rec.frontier_score or 0)
    heat = (
        f'<div class="heat" title="frontier {score:.1f}">'
        f'<div class="heat-track">'
        f'<div class="heat-fill" style="--p:{round(max(0.0, min(score, 100.0)))};'
        f'background:{_heat_color(score)}"></div></div>'
        f'<span class="heat-num">{score:.1f}</span></div>'
    )

    return (
        f'<article class="card" data-topics="{" ".join(topics)}" '
        f'data-score="{score:.1f}" data-date="{_esc(rec.published_at)}">'
        f'<div class="card-main"><h3 class="card-title">{title}</h3>{authors}'
        f'<p class="card-abstract">{_esc(_truncate(rec.abstract))}</p>'
        f'<div class="card-meta">{"".join(bits)}</div></div>{heat}</article>'
    )


def _filters(records: list[Record], topic_names: dict[str, str]) -> str:
    counts = Counter(t for r in records for t in (r.topics or []))
    chips = [
        f'<button class="fchip active" data-topic="all" aria-pressed="true">全部<span class="cnt">{len(records)}</span></button>'
    ]
    chips.extend(
        f'<button class="fchip" data-topic="{t}" aria-pressed="false">{_esc(topic_names[t])}'
        f'<span class="cnt">{counts.get(t, 0)}</span></button>'
        for t in topic_names
    )
    # 零命中记录不再被 fallback 染成真主题，单独给一枚「未分类」筛选
    unclassified = sum(1 for r in records if not (r.topics or []))
    if unclassified:
        chips.append(
            f'<button class="fchip" data-topic="_unclassified" aria-pressed="false">'
            f'未分类<span class="cnt">{unclassified}</span></button>'
        )
    sort = (
        '<button class="sbtn active" data-sort="score" aria-pressed="true">前沿分</button>'
        '<button class="sbtn" data-sort="date" aria-pressed="false">最新</button>'
    )
    return (
        f'<div class="chips" id="topic-chips">{"".join(chips)}</div>'
        f'<div class="sort" id="sort">{sort}</div>'
    )


def _data_asof(records: list[Record]) -> str:
    """数据水位：记录中最新的 collected_at。

    用生成时刻做时间戳会让每次 generate 都产出 2 行 diff 噪音（site/ 随
    git 跟踪）；改用数据自身的最大 collected_at 后，单独重跑 generate 输出
    逐字节不变，只有 collect 真正并入新数据、刷新 collected_at 后才前进
    （语义是「数据截至」而非「生成于」；collect 一跑即使无新文也可能刷新
    该行——数据确实重新采过了，这是预期行为而非 bug）。
    """
    stamps = sorted(r.collected_at for r in records if r.collected_at)
    if not stamps:
        return ""
    return stamps[-1][:16].replace("T", " ") + " UTC"


def _render_papers_page(records: list[Record]) -> str:
    cfg = load_topics_config()
    topic_names = {t["id"]: t["name"] for t in cfg["topics"]}
    topic_colors = {t["id"]: t.get("color", _DEFAULT_COLOR) for t in cfg["topics"]}
    # 先按时间降序再稳定按分数降序：分数相同时新文在前
    recs = sorted(records, key=lambda r: r.published_at or "", reverse=True)
    recs = sorted(recs, key=lambda r: r.frontier_score, reverse=True)
    n = len(recs)
    parts = ["自动驾驶前沿观测", f"{n} 篇论文"]
    asof = _data_asof(records)
    if asof:
        parts.append(f"数据截至 {asof}")
    return (
        "<!doctype html>\n"
        '<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>论文看板 · Aurora Autonomy</title>\n"
        f"<style>{_CSS}</style>\n</head>\n<body>\n"
        '<header class="topbar">'
        '<span class="brand"><span class="brand-dot"></span>AURORA AUTONOMY</span>'
        '<nav class="nav">'
        '<span class="nav-item disabled">首页</span>'
        '<span class="nav-item active">论文</span>'
        '<span class="nav-item disabled" title="P3/P4 上线">主题</span>'
        '<span class="nav-item disabled" title="P3 上线">周报</span>'
        '<span class="nav-item disabled" title="P4 上线">行业</span>'
        "</nav></header>\n"
        "<main>\n"
        '<section class="page-head"><h1>论文看板</h1>'
        f'<p class="sub mono">{" · ".join(parts)}</p>'
        "</section>\n"
        f'<section class="filters">{_filters(recs, topic_names)}</section>\n'
        f'<p class="result mono"><span id="count">{n} / {n} 篇</span></p>\n'
        f'<section class="list" id="list">{"".join(_card(r, topic_names, topic_colors) for r in recs)}</section>\n'
        "</main>\n"
        '<footer class="foot">'
        "<p>frontier 分数 0–100：时效（半衰期 10 天）× 前沿关键词 × 来源权重，每次采集全量重算。</p>"
        f"<p class='mono'>Aurora Autonomy v{__version__} ｜ 数据源：arXiv · papers.cool · "
        f"paper-insight · alphaXiv · HF Daily ｜ 由 src/generate/site.py 生成，请勿手改</p>"
        "</footer>\n"
        f"<script>{_JS}</script>\n"
        "</body>\n</html>\n"
    )


def render_site(records: list[Record], site_dir: Path) -> list[Path]:
    """生成看板页与根跳转页；返回写入路径。只投影 type=paper，news/dataset 留给后续页面。"""
    papers = [r for r in records if r.type == "paper"]
    papers_dir = site_dir / "papers"
    papers_dir.mkdir(parents=True, exist_ok=True)
    page = papers_dir / "index.html"
    page.write_text(_render_papers_page(papers), encoding="utf-8")
    root = site_dir / "index.html"
    root.write_text(_ROOT_REDIRECT, encoding="utf-8")
    return [page, root]
