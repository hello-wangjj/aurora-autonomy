"""可选本地 PDF 全文提取 + 抽取式摘要（不进入默认零依赖路径）。

依赖策略：pypdf 或 PyMuPDF (fitz) 任一可用即可；都不可用时惰性导入处明确报错，
默认 `collect/generate` 与 CI 均不导入本模块的第三方库，保持零依赖。
可使用父项目 MOT 的 uv 环境运行：
    D:/UGit/MOT/.venv/Scripts/python.exe -m src.pipeline pdf-text arxiv:<id>

产物：content/papers/arXiv_<id>.txt（全文 sidecar，原子写；已存在默认跳过，
--force 重提）。不创建 content/papers/arXiv_<id>/ 目录——那是队列的 done 判据。
"""

from __future__ import annotations

import logging
import os
import re
from collections import Counter
from pathlib import Path

from .collectors.http_util import CollectorError
from .generate.search import tokenize
from .models import CONTENT_DIR

log = logging.getLogger("aurora.pdf_extract")

_SENT_RE = re.compile(r"(?<=[.!?])\s+")


def _import_backend() -> tuple[str, object]:
    """返回 ("pypdf", PdfReader) 或 ("fitz", fitz module)；都不可用明确报错。"""
    try:
        from pypdf import PdfReader  # type: ignore

        return "pypdf", PdfReader
    except ImportError:
        pass
    try:
        import fitz  # type: ignore

        return "fitz", fitz
    except ImportError as exc:
        raise CollectorError(
            "PDF 文本提取需要 pypdf 或 PyMuPDF；默认环境零依赖不可用。"
            "可用 D:/UGit/MOT/.venv/Scripts/python.exe -m src.pipeline pdf-text ... 运行"
        ) from exc


def extract_text(pdf_path: Path) -> str:
    """提取 PDF 全文字符串（页间空行）；解析失败或空文本抛 CollectorError。"""
    if not pdf_path.exists():
        raise CollectorError(f"PDF 不存在：{pdf_path}（先运行 fetch 或 reading-task）")
    backend, mod = _import_backend()
    try:
        if backend == "pypdf":
            reader = mod(str(pdf_path))  # type: ignore[operator]
            pages = [(page.extract_text() or "") for page in reader.pages]
        else:
            doc = mod.open(str(pdf_path))  # type: ignore[attr-defined]
            try:
                pages = [page.get_text("text") for page in doc]
            finally:
                doc.close()
    except CollectorError:
        raise
    except Exception as exc:  # noqa: BLE001 - 第三方解析异常统一转 CollectorError
        raise CollectorError(f"PDF 解析失败：{pdf_path}: {exc}") from exc
    text = "\n\n".join(p.strip() for p in pages if p.strip())
    if not text.strip():
        raise CollectorError(f"PDF 未提取到文本（可能是扫描件）：{pdf_path}")
    # 修复跨行断词（trajecto-\nries → trajectories）
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def extractive_summary(text: str, max_sentences: int = 5) -> str:
    """零依赖抽取式摘要：按实词词频给句子打分，取 top-N 后按原文顺序拼接。"""
    clean = re.sub(r"\s+", " ", text or "").strip()
    if not clean:
        return ""
    noise_re = re.compile(r"^(table|figure|fig\.|algorithm|appendix|references|acknowledg)\b", re.IGNORECASE)
    raw_sents = [s.strip() for s in _SENT_RE.split(clean)]
    sentences: list[str] = []
    for sent in raw_sents:
        if len(sent) < 60 or len(sent) > 500:
            continue
        if noise_re.match(sent) or sent.count("|") >= 2:
            continue
        alpha = sum(1 for ch in sent if ch.isalpha())
        if alpha / max(len(sent), 1) < 0.6:
            continue
        if re.search(r"\bet al\.", sent) and re.search(r"\[\d+\]", sent):
            continue
        sentences.append(sent)
    if not sentences:
        sentences = [s.strip() for s in raw_sents if len(s.strip()) >= 40][:1] or [clean[:400]]
    freq: Counter[str] = Counter()
    for sent in sentences:
        freq.update(tokenize(sent))
    if not freq:
        return sentences[0]
    scored = []
    early_cut = max(3, len(sentences) // 5)
    for idx, sent in enumerate(sentences):
        words = tokenize(sent)
        if not words:
            continue
        score = sum(freq[w] for w in words) / len(words)
        if idx < early_cut:
            score *= 1.15  # 摘要/引言句优先
        scored.append((score, idx, sent))
    scored.sort(key=lambda item: (-item[0], item[1]))
    chosen = sorted(scored[:max_sentences], key=lambda item: item[1])
    return " ".join(item[2] for item in chosen)


def _normalize_id(paper_id: str) -> str:
    given = paper_id.strip()
    if not given:
        raise CollectorError("pdf-text 需要 arxiv:<id>")
    if given.startswith("arxiv:"):
        raw = given.removeprefix("arxiv:")
    elif ":" in given:
        raise CollectorError(f"pdf-text 仅支持 arxiv:<id>（收到 {given}）")
    else:
        raw = given
    if not raw:
        raise CollectorError("pdf-text 需要 arxiv:<id>")
    return raw


def text_path_for(paper_id: str) -> Path:
    raw = _normalize_id(paper_id)
    return CONTENT_DIR / "papers" / f"arXiv_{raw}.txt"


def pdf_path_for(paper_id: str) -> Path:
    raw = _normalize_id(paper_id)
    return CONTENT_DIR / "papers" / f"arXiv_{raw}.pdf"


def extract_paper(paper_id: str, force: bool = False) -> tuple[Path, str]:
    """提取单篇 PDF 到 content/papers/arXiv_<id>.txt；已存在默认跳过。返回 (txt 路径, 文本)。"""
    tx_p = text_path_for(paper_id)
    if tx_p.exists() and not force:
        log.info("已存在，跳过：%s（--force 重提）", tx_p)
        return tx_p, tx_p.read_text(encoding="utf-8")
    raw = _normalize_id(paper_id)
    pdf_p = CONTENT_DIR / "papers" / f"arXiv_{raw}.pdf"
    if not pdf_p.exists():
        raise CollectorError(f"PDF 不存在：{pdf_p}（先运行 fetch arxiv:{raw} 或 reading-task）")
    text = extract_text(pdf_p)
    tx_p.parent.mkdir(parents=True, exist_ok=True)
    tmp = tx_p.with_suffix(".txt.tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, tx_p)
    log.info("pdf-text written: %s (%d chars)", tx_p, len(text))
    return tx_p, text


def extract_all(force: bool = False) -> list[Path]:
    """提取 content/papers/ 下所有 arXiv_*.pdf 的文本 sidecar。"""
    papers_dir = CONTENT_DIR / "papers"
    if not papers_dir.is_dir():
        return []
    written: list[Path] = []
    for pdf in sorted(papers_dir.glob("arXiv_*.pdf")):
        raw = pdf.stem.removeprefix("arXiv_")
        tx_p, _ = extract_paper(raw, force=force)
        written.append(tx_p)
    return written
