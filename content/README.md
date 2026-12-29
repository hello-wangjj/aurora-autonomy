# content/ — 知识库

流水线生成骨架，人工写正文。**流水线不覆盖人工文件。**

| 目录 | 用途 | 写入方 |
|------|------|--------|
| `topics/` | 四主题导读 | 生成骨架 + 人工导读 |
| `papers/` | 精读工作区 | `fetch` 下载 PDF + paper-analyzer 精读产物 + 生成的 queue.md 与高分论文卡片 |
| `digests/` | 周报 | 生成（本周文件；「编者按」人工区不碰） |

> 行业动态流在 `site/industry/`，由 `data/` 直接渲染，不落 `content/` 目录；若需人工行业评述再另建目录。

`papers/` 的约定（与 paper-analyzer 的产物目录规则对齐）：

```text
papers/
├── queue.md            # 精读队列（生成区可重建 + 人工区不碰）
├── arXiv_<id>.md       # 高分论文卡片（frontier ≥ 阈值快照，已存在即跳过；笔记区人工维护）
├── arXiv_<id>.pdf      # PDF 原件（fetch 下载，git 跟踪；已存在即跳过 = 版本固化）
├── arXiv_<id>.txt      # 可选 PDF 全文 sidecar（pipeline pdf-text，pypdf/PyMuPDF，需 MOT .venv）
└── arXiv_<id>/         # 精读产物目录（分析报告 + 完整转换底稿 + 代码 + assets，git 跟踪）
```

详见 `../PLAN.md` §3 P3。
