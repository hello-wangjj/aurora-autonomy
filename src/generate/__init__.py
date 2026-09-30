"""生成器：只读 Record / 配置，产出 Markdown 与静态站。不写 data/。"""

from __future__ import annotations

from pathlib import Path

from ..models import Record


def generate_knowledge(records: list[Record], content_dir: Path) -> None:
    """P3: content/topics + content/papers 骨架；已存在的人工文件不覆盖。"""
    raise NotImplementedError("P3: 知识库生成")


def generate_digest(records: list[Record], content_dir: Path) -> None:
    """P3: 按周汇总 → content/digests/YYYY-Wnn.md。"""
    raise NotImplementedError("P3: 周报生成")


def generate_site(records: list[Record], site_dir: Path) -> None:
    """P2: 论文看板；P4: 首页/主题/行业/周报整站。"""
    raise NotImplementedError("P2: 站点生成")
