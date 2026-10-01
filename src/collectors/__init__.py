"""采集器：把外部源变成 Record。只采集、不落盘。

速率策略（见 config/sources.json → rate_limit，键是 host 名）：
- 所有 HTTP 经 http_util，按 host 最小间隔节流 + 带退避重试
- papers.cool 只打 search feed，不爬 HTML 列表
- paper-insight 走公开 JSON（/search/papers，参数 search）
- alphaxiv 走公开富检索 JSON（/v1/search/paper，参数 q，免 key）
- 有 arXiv id 的记录统一归一为 arxiv:<id>（canonical id），见 models.merge_records
"""

from __future__ import annotations

from typing import Protocol

from ..models import Record
from .alphaxiv import collect_alphaxiv
from .arxiv import collect_arxiv
from .hf_daily import collect_hf_daily
from .paper_insight import collect_paper_insight
from .papers_cool import collect_papers_cool

__all__ = [
    "Collector",
    "collect_alphaxiv",
    "collect_arxiv",
    "collect_hf_daily",
    "collect_hn",
    "collect_paper_insight",
    "collect_papers_cool",
    "collect_rss",
]


class Collector(Protocol):
    def collect(self) -> list[Record]:
        """拉取增量记录；网络失败应记日志并返回已拿到的部分。"""
        ...


# P1+ 行业信号源，允许失败降级
def collect_hn() -> list[Record]:
    raise NotImplementedError("P1+: HN 采集")


def collect_rss() -> list[Record]:
    raise NotImplementedError("P1+: RSS 采集")
