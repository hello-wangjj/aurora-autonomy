"""锚点区读写：<!-- aurora:begin --> … <!-- aurora:end --> 之间是生成区，
每次 generate 整段重写；锚点外是人工区，生成器不碰。queue / topics /
digest 共用同一套机制，保证「人工内容永不覆盖」在全库只有一种实现。

约定每文件恰好一个锚点对：替换作用于文件内全部锚点对（重放为同一内容），
第二个锚点对不会获得独立内容。
"""

from __future__ import annotations

import re
from pathlib import Path

BEGIN = "<!-- aurora:begin -->"
END = "<!-- aurora:end -->"

# 锚点必须独占一行（^...$）：防止文件其他位置的相似字样被误当锚点
_ANCHOR_REGION = re.compile(
    rf"^{re.escape(BEGIN)}$.*?^{re.escape(END)}$", re.DOTALL | re.MULTILINE
)


def render_generated(body: str) -> str:
    """把生成正文包进锚点对。"""
    return f"{BEGIN}\n\n{body}\n\n{END}"


def write_with_anchors(path: Path, skeleton: str, generated: str) -> None:
    """写入文件：不存在 → 写 skeleton（首建全文，含生成区）；存在 → 只重写
    锚点区；锚点缺失（用户先手建了文件）→ 生成区追加到文末，不动原文。"""
    if path.exists():
        old = path.read_text(encoding="utf-8")
        if _ANCHOR_REGION.search(old):
            # 函数形式替换，避免 generated 里的 \ 被当反向引用
            path.write_text(_ANCHOR_REGION.sub(lambda _: generated, old), encoding="utf-8")
        else:
            path.write_text(old.rstrip() + "\n\n" + generated + "\n", encoding="utf-8")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(skeleton, encoding="utf-8")
