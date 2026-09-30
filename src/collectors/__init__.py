"""采集器：把外部源变成 Record。只采集、不落盘。

速率策略（见 config/sources.json → rate_limit）：
- 所有 HTTP 经 http_util，按 host 最小间隔节流
- papers.cool 只打 search feed，不爬 HTML 列表
- paper-insight 走公开 JSON（/search/papers，参数 search）
- alphaxiv 走公开 JSON（/search/v2/paper/fast 等，参数 q，免 key）
"""

from __future__ import annotations

from typing import Protocol

from ..models import Record


class Collector(Protocol):
    def collect(self) -> list[Record]:
        """拉取增量记录；网络失败应记日志并返回已拿到的部分。"""
        ...


# P1 起实现；P0 仅保留入口签名，pipeline 会跳过未实现源。
def collect_arxiv() -> list[Record]:
    raise NotImplementedError("P1: arXiv 采集")


def collect_papers_cool() -> list[Record]:
    raise NotImplementedError("P1: papers.cool search feed 采集")


def collect_paper_insight() -> list[Record]:
    raise NotImplementedError("P1: paper-insight /search/papers 采集")


def collect_alphaxiv() -> list[Record]:
    raise NotImplementedError("P1: alphaxiv /search/v2/paper/fast 采集")


def collect_hf_daily() -> list[Record]:
    raise NotImplementedError("P1: HF Daily Papers 采集")


def collect_hn() -> list[Record]:
    raise NotImplementedError("P1+: HN 采集")


def collect_rss() -> list[Record]:
    raise NotImplementedError("P1+: RSS 采集")
