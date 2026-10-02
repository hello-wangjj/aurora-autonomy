# Aurora Autonomy

自动驾驶前沿观测站：一个仓库同时做 **情报站（自动采集）· 知识库（主题沉淀）· 论文看板（追踪筛选）**。

## 快速了解

| 想看 | 打开 |
|------|------|
| 产品怎么拼、阶段怎么走 | [PLAN.md](PLAN.md) |
| 数据模型与视觉方向 | [DESIGN.md](DESIGN.md) |
| 工程规则 | [AGENTS.md](AGENTS.md) |

## 当前状态

**P1 情报站已交付**：五个论文源（arXiv / papers.cool / paper-insight / alphaXiv / HF Daily）真实采集，canonical id 归一去重，统一限速。下一步按 `PLAN.md` → P2 论文看板。

## 目标用法

```bash
python -m src.pipeline collect    # 采集 → data/records.jsonl
python -m src.pipeline generate   # data → content/ + site/
python -m src.pipeline            # 上面两步
python -m src.pipeline fetch arxiv:2609.39841   # 下载单篇 PDF（精读用）
python -m src.serve               # 预览站点
```

## 精读工作流

看板/周报里选中值得精读的论文后：

1. `python -m src.pipeline fetch arxiv:<id>` → PDF 落在 `content/papers/arXiv_<id>.pdf`（可随时按 id 重取，不进 git）
2. 把该 PDF 路径喂给 `paper-analyzer` 技能精读 → 产物（分析报告、完整转换底稿、代码、assets）自动落在同目录 `content/papers/arXiv_<id>/`，git 跟踪
3. 流水线永不覆盖 `content/papers/` 的人工区

## 跟踪主题

1. 端到端 / VLA 自动驾驶
2. 感知与多传感器融合
3. 工业界产品与量产
4. 数据集 / 仿真 / 评测

配置见 `config/topics.json`、`config/sources.json`。
