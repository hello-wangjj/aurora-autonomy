"""从原始 PDF 裁剪论文插图（caption 文本块锚定，映射留档，供 Read 复核）。

用法：uv run --with pymupdf python extract_figures.py <pdf> <out_dir>
"""

from __future__ import annotations

import sys
from pathlib import Path

import fitz  # PyMuPDF


def find_caption_block(page: fitz.Page, prefix: str) -> fitz.Rect | None:
    hits = page.search_for(prefix)
    if not hits:
        return None
    hit = hits[0]
    for b in page.get_text("blocks"):
        x0, y0, x1, y1, text = b[0], b[1], b[2], b[3], b[4]
        if fitz.Rect(x0, y0, x1, y1).intersects(hit) and text.strip().startswith(prefix[:6]):
            return fitz.Rect(x0, y0, x1, y1)
    # 退化：用命中框所在行扩展
    return fitz.Rect(hit.x0, hit.y0, hit.x1, hit.y1)


def crop_figure(pdf_path: Path, out_dir: Path, prefix: str, name: str) -> None:
    doc = fitz.open(pdf_path)
    for pno, page in enumerate(doc, start=1):
        cap = find_caption_block(page, prefix)
        if cap is None:
            continue
        infos = page.get_image_info(xrefs=True)
        rects = []
        for info in infos:
            r = fitz.Rect(info["bbox"])
            # 只取图注上方的嵌入图（允许与图注水平范围有交叠）
            if r.y1 <= cap.y0 + 2 and r.x1 > cap.x0 - 10 and r.x0 < cap.x1 + 10:
                rects.append(r)
        if not rects:
            print(f"[MISS] {prefix} page={pno} caption={cap} no image above")
            return
        clip = fitz.Rect(rects[0])
        for r in rects[1:]:
            clip |= r
        clip.y0 = max(0, clip.y0 - 4)
        clip.x0 = max(0, clip.x0 - 4)
        clip.x1 = min(page.rect.x1, clip.x1 + 4)
        # 图注上缘为下界：把图注上方的矢量/表格子图（如 Fig.3 的 (b)(c)）一并收入
        clip.y1 = cap.y0 - 2
        pix = page.get_pixmap(clip=clip, matrix=fitz.Matrix(2.0, 2.0))
        out = out_dir / f"{name}.png"
        pix.save(out)
        print(f"[OK] {prefix} page={pno} caption_block={tuple(round(v,1) for v in cap)} clip={tuple(round(v,1) for v in clip)} -> {out}")
        return
    print(f"[MISS] {prefix} caption not found")


if __name__ == "__main__":
    pdf = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    for prefix, name in [
        ("Fig. 1.", "fig1_architecture"),
        ("Fig. 2.", "fig2_pair_module"),
        ("Fig. 3.", "fig3_semantic"),
        ("Fig. 4.", "fig4_attribution"),
    ]:
        crop_figure(pdf, out_dir, prefix, name)
