"""站内关键词检索索引：records → <site>/search-index.js（离线可用，零第三方依赖）。

方案：纯词法 BM25（标题词 ×3 加权 + 摘要），构建期在 Python 中完成分词/词频/倒排；
前端只加载 `window.AURORA_SEARCH`（经 <script src> 加载，file:// 离线也能用，
不依赖 fetch/CORS）。索引只收 paper 记录，与论文看板卡片按 `data-id` 对应。
"""

from __future__ import annotations

import json
import os
import re
from collections import Counter
from pathlib import Path
from typing import Any

from ..models import Record

SCHEMA_VERSION = 1
_TITLE_BOOST = 3
_TOKEN_RE = re.compile(r"[a-z0-9]+")

_STOPWORDS = frozenset(
    "a an and are as at be by for from has have in into is it its of on or that the "
    "their this to was were with we our using via based toward towards under over "
    "between within can also than then such these those not but more most may might "
    "will would should could do does did how what when where which who why".split()
)


def tokenize(text: str) -> list[str]:
    """小写字母数字词切分；去单字符与英文停用词（索引与查询共用同一规则）。"""
    return [
        tok
        for tok in _TOKEN_RE.findall((text or "").lower())
        if len(tok) >= 2 and tok not in _STOPWORDS
    ]


def build_search_index(records: list[Record]) -> dict[str, Any]:
    """构建 BM25 倒排索引（paper 记录，按 id 排序保证确定性）。

    postings 里每个 token 存扁平数组 `[doc_idx, tf, doc_idx, tf, ...]`（按 doc_idx 升序）。
    """
    papers = sorted((r for r in records if r.type == "paper"), key=lambda r: r.id)
    ids: list[str] = []
    dl: list[int] = []
    postings: dict[str, dict[int, int]] = {}
    for idx, rec in enumerate(papers):
        title_terms = tokenize(rec.title)
        body_terms = tokenize(rec.abstract)
        terms = title_terms * _TITLE_BOOST + body_terms
        ids.append(rec.id)
        dl.append(len(terms))
        for tok, tf in Counter(terms).items():
            postings.setdefault(tok, {})[idx] = tf
    avgdl = round(sum(dl) / len(dl), 3) if dl else 0.0
    postings_flat = {
        tok: [x for doc_idx in sorted(doc_tf) for x in (doc_idx, doc_tf[doc_idx])]
        for tok, doc_tf in sorted(postings.items())
    }
    return {
        "schema": SCHEMA_VERSION,
        "n": len(papers),
        "avgdl": avgdl,
        "ids": ids,
        "dl": dl,
        "postings": postings_flat,
    }


def render_search_index(records: list[Record], site_dir: Path) -> Path:
    """写 <site>/search-index.js（`window.AURORA_SEARCH = {...};`），原子写、确定性输出。"""
    payload = build_search_index(records)
    target = site_dir / "search-index.js"
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(".js.tmp")
    tmp.write_text(
        "window.AURORA_SEARCH = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
        + ";\n",
        encoding="utf-8",
    )
    os.replace(tmp, target)
    return target
