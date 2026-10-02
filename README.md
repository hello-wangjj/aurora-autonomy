# Aurora Autonomy

自动驾驶前沿观测站：一个仓库同时做 **情报站（自动采集）· 知识库（主题沉淀）· 论文看板（追踪筛选）**。

当前版本 **v1.0.0**（2026-10-02）· [CHANGELOG.md](CHANGELOG.md) ｜ 版本号真源在 `src/__init__.py`，发版三步见 CHANGELOG 头部。

## 快速了解

| 想看 | 打开 |
|------|------|
| 产品怎么拼、阶段怎么走 | [PLAN.md](PLAN.md) |
| 数据模型与视觉方向 | [DESIGN.md](DESIGN.md) |
| 工程规则 | [AGENTS.md](AGENTS.md) |

## 当前状态

**情报站 + 精读工作流 + 论文看板已交付**：五源采集（canonical id 归一去重）→ 精读分诊（兴趣画像算 relevance）→ 精读队列 → `fetch` 下载 PDF → paper-analyzer 精读 → 产物沉淀；`generate` 同时产出 `site/papers/` 论文看板。下一步按 `PLAN.md` → P3 知识库与周报。

## 目标用法

```bash
python -m src.pipeline collect    # 采集 → data/records.jsonl
python -m src.pipeline generate   # data → content/ + site/
python -m src.pipeline            # 上面两步
python -m src.pipeline fetch arxiv:2609.39841   # 下载单篇 PDF（精读用）
python -m src.serve               # 预览站点
```

## 论文看板

`python -m src.pipeline generate` 会把 `data/records.jsonl` 投影成 `site/papers/index.html`（单页静态、无外部依赖，可离线打开或直接托管）：

```bash
python -m src.pipeline generate   # 重新生成 site/（含根路径跳转页）
python -m src.serve               # 本地预览 → http://127.0.0.1:8787/papers/
```

看板能力：主题筛选（四主题 + 计数）、按前沿分/最新排序、每张卡右端 0–100 的 frontier 热度条（青 < 40 ≤ 琥珀 < 70 ≤ 橙）、开源/会议/多源合并信号。`site/` 是纯投影，整目录删掉可重建；生成器永不碰 `content/` 人工区。

## 精读工作流

`python -m src.pipeline generate` 会按 `config/reading_profile.json`（精读兴趣画像：方向 + 关键词 + 阈值 + skip 列表）给全部论文算 relevance，生成 `content/papers/queue.md` 精读队列——按方向分组、标注命中原因、自动跟踪状态（待精读 / 已下载 / 已完成）：

1. 在 `queue.md` 里挑一篇 → `python -m src.pipeline fetch arxiv:<id>` → PDF 落在 `content/papers/arXiv_<id>.pdf`，随 git 跟踪（已存在即跳过 = 版本固化，精读报告引用的原文不随 arXiv 更新漂移）
2. 把该 PDF 路径喂给 `paper-analyzer` 技能精读 → 产物自动落在同目录 `content/papers/arXiv_<id>/`，git 跟踪；队列里该篇自动转入「已完成」
3. 不想读的写进 profile 的 `skip_ids`；队列的生成区可整段重建，「我的精读顺序」人工区生成器不碰
4. 流水线永不覆盖 `content/papers/` 的人工区

## 跟踪主题

1. 端到端 / VLA 自动驾驶
2. 感知与多传感器融合
3. 工业界产品与量产
4. 数据集 / 仿真 / 评测

采集打标按四主题关键词（`config/topics.json`）；精读分诊按个人兴趣画像（`config/reading_profile.json`），颗粒度更细，改配置即调分诊。
