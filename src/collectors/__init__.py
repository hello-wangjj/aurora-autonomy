"""采集器：把外部源变成 Record。只采集、不落盘。"""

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


def collect_hn() -> list[Record]:
    raise NotImplementedError("P1+: HN 采集")


def collect_rss() -> list[Record]:
    raise NotImplementedError("P1+: RSS 采集")
