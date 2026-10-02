# content/ — 知识库

流水线生成骨架，人工写正文。**流水线不覆盖人工文件。**

| 目录 | 用途 | 写入方 |
|------|------|--------|
| `topics/` | 四主题导读 | 生成骨架 + 人工导读 |
| `papers/` | 精读工作区 | `fetch` 下载 PDF + paper-analyzer 精读产物 |
| `industry/` | 行业速览 | 生成 + 人工评述 |
| `digests/` | 周报 | 生成 |

`papers/` 的约定（与 paper-analyzer 的产物目录规则对齐）：

```text
papers/
├── arXiv_<id>.pdf      # PDF 原件（fetch 下载，可随时重取，不进 git）
└── arXiv_<id>/         # 精读产物目录（分析报告 + 完整转换底稿 + 代码 + assets，git 跟踪）
```

详见 `../../PLAN.md` §3 P3。
