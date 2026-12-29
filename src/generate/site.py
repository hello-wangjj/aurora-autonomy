"""整站生成：records → site/（首页 · 论文看板 · 主题 · 周报 · 行业）。

site/ 是纯投影，整目录删掉可重建；生成器只写 site/，永不碰 content/。
除论文看板的页内筛选/站内检索 JS 外零 JS 零依赖，离线可打开、可直接托管。视觉按
DESIGN.md §5：纸面色 + 传感器青 + Hero 雷达扫描 + frontier 热度条。
周报页选数口径来自 generate/digest.py，主题页口径来自 generate/knowledge.py，
与 content/ 里的 Markdown 同源同算。
"""

from __future__ import annotations

import html
import re
from collections import Counter
from pathlib import Path

from .. import __version__
from ..classify import matching_keywords
from ..models import Record, load_sources_config, load_topics_config
from .digest import data_anchor, recent_selection, week_selection, weeks_present
from .knowledge import topic_stats
from .search import render_search_index

_ABSTRACT_LIMIT = 260

# 主题色放 config/topics.json 每主题的 color 字段（二次 review 收敛），缺省灰
_DEFAULT_COLOR = "#5C6573"

_EMPTY_ROW = '<div class="row"><span class="t">（空）</span></div>'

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
.brand{font:600 13px/1 var(--mono);letter-spacing:.14em;white-space:nowrap;text-decoration:none}
.brand-dot{display:inline-block;width:8px;height:8px;margin-right:8px;border-radius:50%;
background:linear-gradient(135deg,var(--teal),var(--violet))}
.nav{display:flex;gap:4px;margin-left:auto}
.nav-item{display:inline-block;padding:5px 10px;border:1px solid transparent;border-radius:6px;
font-size:13px;color:var(--sub);text-decoration:none}
.nav-item:hover{color:var(--ink)}
.nav-item.active{color:var(--ink);font-weight:600;background:var(--card);border-color:var(--line)}
main{max-width:1120px;margin:0 auto;padding:40px 32px 0}
.page-head h1{margin:0;font-size:32px;font-weight:700;letter-spacing:-.01em}
.page-head .sub{margin:6px 0 0;font-size:13px;color:var(--sub)}
/* 首页 Hero：文案 + 雷达 */
.hero{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center;padding-top:44px}
.hero-kicker{margin:0;font:600 12px/1.6 var(--mono);letter-spacing:.24em;color:var(--teal)}
.hero h1{margin:12px 0 0;font-size:40px;font-weight:700;letter-spacing:-.02em;line-height:1.18}
.hero-sub{margin:14px 0 0;font-size:15px;color:var(--sub);max-width:54ch}
.hero .asof{margin:18px 0 0;font-family:var(--mono);font-size:12px;color:var(--sub)}
.hero-cta{display:flex;gap:12px;margin-top:26px}
.btn{display:inline-block;padding:9px 18px;border-radius:8px;background:var(--teal);color:#fff;
text-decoration:none;font-size:14px;font-weight:600}
.btn:hover{filter:brightness(1.06)}
.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}
.btn.ghost:hover{border-color:var(--teal);color:var(--teal);filter:none}
.radar{position:relative;aspect-ratio:1/1;width:100%;max-width:300px;justify-self:end;
border-radius:50%;border:1px solid var(--line);overflow:hidden;background-color:#fff;
background-image:
repeating-radial-gradient(circle at center,transparent 0 37px,var(--line) 37px 38px),
repeating-linear-gradient(0deg,transparent 0 37px,var(--line) 37px 38px),
repeating-linear-gradient(90deg,transparent 0 37px,var(--line) 37px 38px)}
.radar::after{content:"";position:absolute;inset:0;border-radius:50%;
background:conic-gradient(from 0deg,rgba(13,148,136,.30),transparent 75deg);
animation:sweep 7s linear infinite}
.blip{position:absolute;width:8px;height:8px;border-radius:50%;background:var(--ember);
animation:blip 3.2s ease-out infinite}
.blip.b2{animation-delay:1.1s}.blip.b3{animation-delay:2.2s}
@keyframes sweep{to{transform:rotate(360deg)}}
@keyframes blip{0%{box-shadow:0 0 0 0 rgba(194,65,12,.45)}
70%{box-shadow:0 0 0 14px rgba(194,65,12,0)}100%{box-shadow:0 0 0 0 rgba(194,65,12,0)}}
@media (prefers-reduced-motion:reduce){.radar::after,.blip{animation:none}}
/* 脉冲指标与通用行卡 */
.pulse{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:44px}
.stat{padding:20px 22px;background:var(--card);border:1px solid var(--line);border-radius:12px}
.stat .num{font:700 30px/1.1 var(--mono);letter-spacing:-.02em}
.stat .lbl{margin-top:8px;font-size:13px;color:var(--sub)}
.block-head{display:flex;align-items:baseline;justify-content:space-between;margin:48px 0 14px}
.block-head h2{margin:0;font-size:22px;font-weight:700;letter-spacing:-.01em}
.block-head .more{font-size:13px;color:var(--teal);text-decoration:none}
.block-head .more:hover{text-decoration:underline}
.note{margin:10px 2px 0;font-family:var(--mono);font-size:12px;color:var(--sub)}
.rows{display:flex;flex-direction:column;gap:10px}
.row{display:flex;align-items:baseline;gap:12px;padding:12px 16px;background:var(--card);
border:1px solid var(--line);border-radius:10px;text-decoration:none}
.row .score{font:700 14px/1.4 var(--mono);color:var(--ember);min-width:44px}
.row .badge{font:600 12px/1.6 var(--mono);color:var(--teal);min-width:72px;white-space:nowrap;
overflow:hidden;text-overflow:ellipsis}
.row .t{flex:1;min-width:0;font-size:14.5px;font-weight:600;white-space:nowrap;overflow:hidden;
text-overflow:ellipsis}
.row .t a{text-decoration:none}
.row .t a:hover{color:var(--teal)}
.row .meta{font-family:var(--mono);font-size:12px;color:var(--sub);white-space:nowrap;overflow:hidden;
text-overflow:ellipsis}
.chip{padding:2px 9px;border:1px solid;border-radius:999px;font-size:11px;line-height:1.5}
/* 主题页 */
.topic-sec{display:grid;grid-template-columns:300px 1fr;gap:28px;padding:24px 26px;
background:var(--card);border:1px solid var(--line);border-radius:12px;margin-top:16px}
/* grid 子项默认 min-width:auto，长标题会把列撑破视口——放开才能吃到 .t 的省略号 */
.topic-sec .rows{min-width:0}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:8px}
.topic-side h3{margin:0;font-size:18px;font-weight:700}
.topic-side .desc{margin:10px 0 0;font-size:13px;color:var(--sub)}
.topic-side .stat-line{margin:12px 0 0;font-family:var(--mono);font-size:12px;color:var(--sub)}
/* 论文看板 */
.filters{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:32px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.fchip{font:inherit;font-size:13px;padding:5px 12px;border:1px solid var(--line);
border-radius:999px;background:var(--card);color:var(--sub);cursor:pointer}
.fchip:hover{color:var(--ink);border-color:var(--teal)}
.fchip.qf{border-color:var(--teal);color:var(--teal)}
.fchip.active{color:#fff;background:var(--ink);border-color:var(--ink)}
.chips .sep{width:1px;height:18px;background:var(--line);margin:0 2px}
.fchip .cnt{margin-left:5px;font-family:var(--mono);font-size:11px;opacity:.65}
.sort{display:flex;margin-left:auto;border:1px solid var(--line);border-radius:8px;
overflow:hidden;background:var(--card)}
.sbtn{font:inherit;font-size:13px;padding:5px 14px;border:0;background:transparent;
color:var(--sub);cursor:pointer}
.sbtn+.sbtn{border-left:1px solid var(--line)}
.sbtn.active{color:#fff;background:var(--ink)}
.searchbar{margin-top:28px}
.searchinput{width:100%;padding:10px 14px;border:1px solid var(--line);border-radius:10px;
background:var(--card);font:inherit;font-size:14px;color:var(--ink)}
.searchinput:focus{outline:2px solid var(--teal);outline-offset:1px}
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
.hero{grid-template-columns:1fr;gap:24px;padding-top:28px}
.hero h1{font-size:30px}
.radar{justify-self:center;max-width:240px}
.pulse{grid-template-columns:1fr;gap:12px;margin-top:32px}
.topic-sec{grid-template-columns:1fr;gap:14px;padding:18px}
.foot{padding:20px 16px 40px;margin-top:32px}
.card{flex-direction:column}
.heat{flex-direction:row;width:100%;gap:8px}
.heat-track{flex:1;width:auto;min-height:0;height:6px}
.heat-fill{height:100%;width:calc(var(--p)*1%)}
.row{flex-wrap:wrap}
.row .t{flex:1 1 100%;white-space:normal}
}
"""

_JS = """
const list = document.getElementById('list');
const cards = Array.from(list.querySelectorAll('.card'));
const cardById = new Map(cards.map(c => [c.dataset.id, c]));
const state = { topic: 'all', tag: '', sort: 'score', query: '' };
const searchIndex = window.AURORA_SEARCH || null;
const searchTokens = q => (String(q || '').toLowerCase().match(/[a-z0-9]+/g) || []);
function searchScores(q) {
  if (!searchIndex || !q.trim()) return null;
  const toks = Array.from(new Set(searchTokens(q)));
  if (!toks.length) return new Map();
  const k1 = 1.2, b = 0.75;
  const scores = new Map();
  const avgdl = searchIndex.avgdl || 1;
  for (const tok of toks) {
    const p = searchIndex.postings[tok];
    if (!p) continue;
    const df = p.length / 2;
    const idf = Math.log(1 + (searchIndex.n - df + 0.5) / (df + 0.5));
    for (let k = 0; k < p.length; k += 2) {
      const di = p[k], tf = p[k + 1];
      const dl = searchIndex.dl[di] || 1;
      const sc = idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * dl / avgdl));
      scores.set(di, (scores.get(di) || 0) + sc);
    }
  }
  const byId = new Map();
  for (const [di, sc] of scores) {
    const card = cardById.get(searchIndex.ids[di]);
    if (card) byId.set(card, sc);
  }
  return byId;
}
function apply() {
  const matches = searchScores(state.query);
  let shown = 0;
  for (const c of cards) {
    const has = (key, v) => (' ' + (c.dataset[key] || '') + ' ').includes(' ' + v + ' ');
    const base = state.tag ? has('tags', state.tag)
      : state.topic === 'all' ? true
      : state.topic === '_unclassified' ? !(c.dataset.topics || '')
      : has('topics', state.topic);
    const hit = base && (!matches || matches.has(c));
    c.hidden = !hit;
    if (hit) shown++;
  }
  const byScore = (a, b) => parseFloat(b.dataset.score) - parseFloat(a.dataset.score);
  const byDate = (a, b) => (b.dataset.date || '').localeCompare(a.dataset.date || '');
  const byMatch = (a, b) => (matches.get(b) || 0) - (matches.get(a) || 0) || byScore(a, b);
  const cmp = state.sort === 'date' ? byDate : (matches ? byMatch : byScore);
  cards.sort(cmp).forEach(c => list.appendChild(c));
  const count = document.getElementById('count');
  const q = state.query.trim();
  count.textContent = q ? ('匹配 ' + shown + ' / ' + cards.length + ' 篇 · 搜索「' + q + '」')
                       : (shown + ' / ' + cards.length + ' 篇');
}
document.getElementById('topic-chips').addEventListener('click', e => {
  const btn = e.target.closest('.fchip');
  if (!btn) return;
  state.topic = btn.dataset.topic || 'all';
  state.tag = btn.dataset.tag || '';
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
const searchInput = document.getElementById('search');
if (searchInput) {
  let timer = null;
  const sync = () => { state.query = searchInput.value; apply(); };
  searchInput.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(sync, 120); });
  searchInput.addEventListener('keydown', e => { if (e.key === 'Enter') { clearTimeout(timer); sync(); } });
}
"""

_FOOTER = (
    '<footer class="foot">'
    "<p>frontier 分数 0–100：时效（半衰期 10 天）× 前沿关键词 × 来源权重，每次采集全量重算。</p>"
    f"<p class='mono'>Aurora Autonomy v{__version__} ｜ 数据源：arXiv · papers.cool · "
    f"paper-insight · alphaXiv · HF Daily · HN · RSS ｜ 由 src/generate/site.py 生成，请勿手改</p>"
    "</footer>\n"
)

_NAV = [("home", "首页", ""), ("papers", "论文", "papers/"), ("topics", "主题", "topics/"),
        ("digests", "周报", "digests/"), ("industry", "行业", "industry/")]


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


def _topic_maps() -> tuple[dict[str, str], dict[str, str]]:
    cfg = load_topics_config()
    names = {t["id"]: t["name"] for t in cfg["topics"]}
    colors = {t["id"]: t.get("color", _DEFAULT_COLOR) for t in cfg["topics"]}
    return names, colors


def _chip(topic_id: str, topic_names: dict[str, str], topic_colors: dict[str, str]) -> str:
    c = topic_colors.get(topic_id, _DEFAULT_COLOR)
    return (
        f'<span class="chip" style="color:{c};background:{c}14;border-color:{c}44">'
        f"{_esc(topic_names.get(topic_id, topic_id))}</span>"
    )


def _data_asof(records: list[Record]) -> str:
    """数据水位：记录中最新的 collected_at（「数据截至」而非「生成于」，见 P2 复盘）。"""
    stamps = sorted(r.collected_at for r in records if r.collected_at)
    if not stamps:
        return ""
    return stamps[-1][:16].replace("T", " ") + " UTC"


def _topbar(root: str, active: str) -> str:
    items = "".join(
        f'<a class="nav-item{" active" if key == active else ""}" href="{root}{href}">{label}</a>'
        for key, label, href in _NAV
    )
    return (
        '<header class="topbar">'
        f'<a class="brand" href="{root}"><span class="brand-dot"></span>AURORA AUTONOMY</a>'
        f'<nav class="nav">{items}</nav></header>'
    )


def _page(title: str, active: str, root: str, body: str, scripts: str = "") -> str:
    return (
        "<!doctype html>\n"
        '<html lang="zh-CN">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{_esc(title)} · Aurora Autonomy</title>\n"
        f"<style>{_CSS}</style>\n</head>\n<body>\n"
        f"{_topbar(root, active)}\n{body}\n{_FOOTER}{scripts}</body>\n</html>\n"
    )


def _title_link(rec: Record) -> str:
    if rec.url:
        return f'<a href="{_esc(rec.url)}" target="_blank" rel="noopener">{_esc(rec.title)}</a>'
    return _esc(rec.title)


def _meta_bits(rec: Record, topic_names: dict[str, str], topic_colors: dict[str, str]) -> str:
    """行卡右端元数据：日期 + ▲/💬 热度 + 主题 chips（论文行卡与行业行卡共用）。"""
    bits = [f"<span>{rec.published_at[:10]}</span>"] if rec.published_at else []
    if rec.meta.get("upvotes"):
        bits.append(f"<span>▲ {rec.meta['upvotes']}</span>")
    if rec.meta.get("comments"):
        bits.append(f"<span>💬 {rec.meta['comments']}</span>")
    bits += [_chip(t, topic_names, topic_colors) for t in (rec.topics or [])]
    return "".join(bits)


def _entry_row(rec: Record, topic_names: dict[str, str], topic_colors: dict[str, str]) -> str:
    return (
        f'<div class="row"><span class="score">{rec.frontier_score:.1f}</span>'
        f'<span class="t">{_title_link(rec)}</span>'
        f'<span class="meta">{_meta_bits(rec, topic_names, topic_colors)}</span></div>'
    )


def _news_row(rec: Record, topic_names: dict[str, str], topic_colors: dict[str, str]) -> str:
    badge = rec.meta.get("feed") or rec.source or "news"
    return (
        f'<div class="row"><span class="badge">{_esc(badge)}</span>'
        f'<span class="t">{_title_link(rec)}</span>'
        f'<span class="meta">{_meta_bits(rec, topic_names, topic_colors)}</span></div>'
    )


# ---------------------------------------------------------------- 首页


def _render_home(records: list[Record]) -> str:
    names, colors = _topic_maps()
    min_card = float(load_sources_config().get("knowledge", {}).get("min_card_score", 60))
    # 近 7 天滚动窗口，锚点取数据水位（最新 collected_at）——周二刚开周不再塔陷
    anchor = data_anchor(records)
    sel = (
        recent_selection(records, anchor, 7, 5)
        if anchor
        else {"papers": [], "papers_top": [], "others": []}
    )
    asof = _data_asof(records)
    blips = (
        '<span class="blip" style="left:22%;top:30%"></span>'
        '<span class="blip b2" style="left:62%;top:58%"></span>'
        '<span class="blip b3" style="left:44%;top:76%"></span>'
    )
    rows = "".join(_entry_row(r, names, colors) for r in sel["papers_top"]) or _EMPTY_ROW
    body = (
        '<main>'
        '<section class="hero">'
        "<div>"
        '<p class="hero-kicker">AUTONOMOUS DRIVING FRONTIER OBSERVATORY</p>'
        "<h1>自动驾驶前沿观测站</h1>"
        '<p class="hero-sub">论文五源 + 行业信号自动采集，每周两采、canonical 去重、'
        "frontier 热度分层——端到端、感知融合、行业量产、数据仿真，一屏看尽。</p>"
        + (f'<p class="asof">数据截至 {asof}</p>' if asof else "")
        + '<div class="hero-cta"><a class="btn" href="papers/">进入论文看板</a>'
        '<a class="btn ghost" href="digests/">最新周报</a></div>'
        "</div>"
        f'<div class="radar" aria-hidden="true">{blips}</div>'
        "</section>"
        '<section class="pulse">'
        f'<div class="stat"><div class="num">{len(sel["papers"])}</div>'
        "<div class=\"lbl\">近 7 天新增论文（UTC）</div></div>"
        f'<div class="stat"><div class="num">{sum(1 for r in records if r.type == "paper" and r.frontier_score >= min_card)}</div>'
        f'<div class="lbl">高分论文（frontier ≥ {min_card:g}）</div></div>'
        f'<div class="stat"><div class="num">{len(sel["others"])}</div>'
        '<div class="lbl">近 7 天行业信号（news / dataset）</div></div>'
        "</section>"
        '<div class="block-head"><h2>近 7 天前沿精选</h2><a class="more" href="papers/">看板全部 →</a></div>'
        f'<section class="rows">{rows}</section>'
        "</main>"
    )
    return _page("首页", "home", "", body)


# ---------------------------------------------------------------- 论文看板


def _quick_filters() -> list[dict]:
    return load_topics_config().get("quick_filters", [])


def _quick_tags(rec: Record, quick_filters: list[dict]) -> list[str]:
    """看板快速筛选派生标签：按关键词匹配（如 radar）或按 meta 标记（如 classic）。

    不改写记录与主题；雷达是关键词派生，经典是 meta.classic 标记。
    """
    text = f"{rec.title} {rec.abstract}"
    tags: list[str] = []
    for qf in quick_filters:
        meta_key = qf.get("meta")
        if meta_key:
            if rec.meta.get(meta_key):
                tags.append(qf["id"])
        elif matching_keywords(qf.get("keywords", []), text):
            tags.append(qf["id"])
    return tags


def _card(
    rec: Record,
    topic_names: dict[str, str],
    topic_colors: dict[str, str],
    tags: list[str] | None = None,
) -> str:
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
        f'<article class="card" data-id="{_esc(rec.id)}" data-topics="{" ".join(topics)}" '
        f'data-tags="{_esc(" ".join(tags or []))}" '
        f'data-score="{score:.1f}" data-date="{_esc(rec.published_at)}">'
        f'<div class="card-main"><h3 class="card-title">{title}</h3>{authors}'
        f'<p class="card-abstract">{_esc(_truncate(rec.abstract))}</p>'
        f'<div class="card-meta">{"".join(bits)}</div></div>{heat}</article>'
    )


def _filters(
    records: list[Record],
    topic_names: dict[str, str],
    tags_by_id: dict[str, list[str]],
    quick_filters: list[dict],
) -> str:
    counts = Counter(t for r in records for t in (r.topics or []))
    chips = [
        f'<button class="fchip active" data-topic="all" aria-pressed="true">全部<span class="cnt">{len(records)}</span></button>'
    ]
    # 快速筛选（派生标签）排在主题 chips 之前：雷达等传感器维度一眼可达
    chips.extend(
        f'<button class="fchip qf" data-tag="{_esc(qf["id"])}" aria-pressed="false">{_esc(qf["name"])}'
        f'<span class="cnt">{sum(1 for r in records if qf["id"] in tags_by_id.get(r.id, ()))}</span></button>'
        for qf in quick_filters
    )
    if quick_filters:
        chips.append('<span class="sep"></span>')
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


def _render_papers_page(records: list[Record]) -> str:
    topic_names, topic_colors = _topic_maps()
    quick_filters = _quick_filters()
    # 先按时间降序再稳定按分数降序：分数相同时新文在前
    recs = sorted(records, key=lambda r: r.published_at or "", reverse=True)
    recs = sorted(recs, key=lambda r: r.frontier_score, reverse=True)
    tags_by_id = {r.id: _quick_tags(r, quick_filters) for r in recs}
    n = len(recs)
    parts = ["自动驾驶前沿观测", f"{n} 篇论文"]
    asof = _data_asof(records)
    if asof:
        parts.append(f"数据截至 {asof}")
    body = (
        "<main>\n"
        '<section class="page-head"><h1>论文看板</h1>'
        f'<p class="sub mono">{" · ".join(parts)}</p>'
        "</section>\n"
        '<section class="searchbar"><input type="search" id="search" class="searchinput" '
        'placeholder="搜索标题 / 摘要关键词（如 4d radar、occupancy、world model）" '
        'aria-label="搜索论文" autocomplete="off"></section>\n'
        f'<section class="filters">{_filters(recs, topic_names, tags_by_id, quick_filters)}</section>\n'
        f'<p class="result mono"><span id="count">{n} / {n} 篇</span></p>\n'
        f'<section class="list" id="list">'
        f'{"".join(_card(r, topic_names, topic_colors, tags_by_id.get(r.id, [])) for r in recs)}'
        "</section>\n"
        "</main>\n"
    )
    return _page(
        "论文看板", "papers", "../", body,
        scripts=f'<script src="../search-index.js"></script>\n<script>{_JS}</script>\n',
    )


# ---------------------------------------------------------------- 主题


def _render_topics_page(records: list[Record]) -> str:
    names, colors = _topic_maps()
    asof = _data_asof(records)
    sections: list[str] = []
    for topic in load_topics_config()["topics"]:
        n, med, top_score, top = topic_stats(records, topic["id"], 5)
        rows = "".join(_entry_row(r, names, colors) for r in top) or _EMPTY_ROW
        stat_line = f"共 {n} 篇 ｜ 中位 {med:.1f} ｜ 最高 {top_score:.1f}" if n else "（空）"
        sections.append(
            '<section class="topic-sec">'
            '<div class="topic-side">'
            f'<h3><span class="dot" style="background:{topic.get("color", _DEFAULT_COLOR)}"></span>'
            f'{_esc(topic["name"])}</h3>'
            f'<p class="desc">{_esc(topic.get("description", ""))}</p>'
            f'<p class="stat-line">{stat_line}</p>'
            "</div>"
            f'<div class="rows">{rows}</div>'
            "</section>"
        )
    body = (
        "<main>"
        '<section class="page-head"><h1>主题</h1>'
        f'<p class="sub mono">{len(names)} 个跟踪方向 · 每主题按前沿分取前 5 · 数据截至 {asof}</p></section>'
        + "".join(sections)
        + "</main>"
    )
    return _page("主题", "topics", "../", body)


# ---------------------------------------------------------------- 周报


def _digest_cfg() -> int:
    return int(load_sources_config().get("digest", {}).get("top_papers", 12))


def _render_digests_index(records: list[Record]) -> str:
    asof = _data_asof(records)
    top = _digest_cfg()
    rows = []
    for year, week in weeks_present(records):
        sel = week_selection(records, year, week, top)
        label = f"{year}-W{week:02d}"
        rows.append(
            f'<a class="row" href="{label}.html"><span class="badge">{label}</span>'
            f'<span class="t">周报 {label}</span>'
            f'<span class="meta">{sel["monday"]} ~ {sel["sunday"]} · '
            f'论文 {len(sel["papers"])} · 行业 {len(sel["others"])}</span></a>'
        )
    body = (
        "<main>"
        '<section class="page-head"><h1>周报</h1>'
        f'<p class="sub mono">{len(rows)} 周 · 按发布时间（UTC）归周 · 数据截至 {asof}</p></section>'
        '<section class="rows">' + ("".join(rows) or _EMPTY_ROW) + "</section>"
        "</main>"
    )
    return _page("周报", "digests", "../", body)


def _render_week_page(records: list[Record], year: int, week: int) -> str:
    names, colors = _topic_maps()
    top = _digest_cfg()
    sel = week_selection(records, year, week, top)
    label = f"{year}-W{week:02d}"
    paper_rows = "".join(_entry_row(r, names, colors) for r in sel["papers_top"]) or _EMPTY_ROW
    rest = len(sel["papers"]) - len(sel["papers_top"])
    note = f'<p class="note">其余 {rest} 篇见 <a href="../papers/">论文看板</a>（主题筛选 + 前沿分排序）。</p>' if rest > 0 else ""
    industry_rows = "".join(_news_row(r, names, colors) for r in sel["others"]) or _EMPTY_ROW
    body = (
        "<main>"
        f'<section class="page-head"><h1>周报 {label}</h1>'
        f'<p class="sub mono">覆盖 {sel["monday"]} ~ {sel["sunday"]}（UTC，按发布时间）</p></section>'
        f'<div class="block-head"><h2>论文（本周 {len(sel["papers"])} 篇，按前沿分取前 {top}）</h2>'
        '<a class="more" href="../papers/">看板 →</a></div>'
        f'<section class="rows">{paper_rows}</section>{note}'
        f'<div class="block-head"><h2>行业与数据集（本周 {len(sel["others"])} 条）</h2></div>'
        f'<section class="rows">{industry_rows}</section>'
        "</main>"
    )
    return _page(f"周报 {label}", "digests", "../", body)


# ---------------------------------------------------------------- 行业


def _render_industry_page(records: list[Record]) -> str:
    names, colors = _topic_maps()
    asof = _data_asof(records)
    # 域内信号才上行业页：news/dataset 须命中主题关键词（未命中的 HN/feeds 检索噪声不上墙）
    news = sorted(
        (r for r in records if r.type != "paper" and r.topics),
        key=lambda r: (r.published_at or "", r.frontier_score),
        reverse=True,
    )
    papers = sorted(
        (r for r in records if r.type == "paper" and "industry" in (r.topics or [])),
        key=lambda r: (r.published_at or "", r.frontier_score),
        reverse=True,
    )
    news_rows = "".join(_news_row(r, names, colors) for r in news) or _EMPTY_ROW
    paper_rows = "".join(_entry_row(r, names, colors) for r in papers) or _EMPTY_ROW
    body = (
        "<main>"
        '<section class="page-head"><h1>行业</h1>'
        f'<p class="sub mono">行业动态 {len(news)} 条 · 行业相关论文 {len(papers)} 篇 · 数据截至 {asof}</p></section>'
        '<div class="block-head"><h2>行业动态</h2></div>'
        f'<section class="rows">{news_rows}</section>'
        '<div class="block-head"><h2>行业相关论文</h2></div>'
        f'<section class="rows">{paper_rows}</section>'
        "</main>"
    )
    return _page("行业", "industry", "../", body)


# ---------------------------------------------------------------- 入口


def render_site(records: list[Record], site_dir: Path) -> list[Path]:
    """生成整站：首页 / 论文看板 / 主题 / 周报（每周一页）/ 行业。返回写入路径。"""
    written: list[Path] = []

    def write(rel: str, page_html: str) -> None:
        path = site_dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page_html, encoding="utf-8")
        written.append(path)

    write("index.html", _render_home(records))
    write("papers/index.html", _render_papers_page([r for r in records if r.type == "paper"]))
    write("topics/index.html", _render_topics_page(records))
    write("industry/index.html", _render_industry_page(records))
    write("digests/index.html", _render_digests_index(records))
    for year, week in weeks_present(records):
        write(f"digests/{year}-W{week:02d}.html", _render_week_page(records, year, week))
    written.append(render_search_index(records, site_dir))
    return written
