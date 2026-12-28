"""采集器：把外部源变成 Record。只采集、不落盘。

速率策略（见 config/sources.json → rate_limit，键是 host 名）：
- 所有 HTTP 经 http_util，按 host 最小间隔节流 + 带退避重试
- papers.cool 只打 search feed，不爬 HTML 列表
- paper-insight 走公开 JSON（/search/papers，参数 search）
- alphaxiv 走公开富检索 JSON（/v1/search/paper，参数 q，免 key）
- 有 arXiv id 的记录统一归一为 arxiv:<id>（canonical id），见 models.merge_records
"""

from __future__ import annotations

from ..models import Record
from .alphaxiv import collect_alphaxiv
from .arxiv import collect_arxiv
from .classics import collect_classics
from .hf_daily import collect_hf_daily
from .hn import collect_hn
from .paper_insight import collect_paper_insight
from .papers_cool import collect_papers_cool
from .rss import collect_rss

__all__ = [
    "collect_alphaxiv",
    "collect_arxiv",
    "collect_classics",
    "collect_hf_daily",
    "collect_hn",
    "collect_paper_insight",
    "collect_papers_cool",
    "collect_rss",
]
