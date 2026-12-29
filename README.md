# Aurora Autonomy

在线站点：<https://hello-wangjj.github.io/aurora-autonomy/>

自动驾驶前沿观测站：一个仓库同时做 **情报站（自动采集）· 知识库（主题沉淀）· 论文看板（追踪筛选）· 整站（首页/主题/周报/行业）**。

当前版本 **v1.2.0**（2026-12-29）· [CHANGELOG.md](CHANGELOG.md) ｜ 版本号真源在 `src/__init__.py`，发版三步见 CHANGELOG 头部。

## 快速了解

| 想看 | 打开 |
|------|------|
| 怎么用（环境 / 节奏 / 精读 / 人工区 / 配置） | [USAGE.md](USAGE.md) |
| 产品怎么拼、阶段怎么走 | [PLAN.md](PLAN.md) |
| 数据模型与视觉方向 | [DESIGN.md](DESIGN.md) |
| 工程规则 | [AGENTS.md](AGENTS.md) |
| 项目配置（可选依赖 / 开发工具） | [pyproject.toml](pyproject.toml) |

## 当前状态

**四期全部交付（P0 框架 → P1 情报站 → P2 看板 → P3 知识库/周报 → P4 整站/自动化）**：七源采集（五论文源 + HN/RSS 行业信号，canonical id 归一去重）+ **经典论文种子层**（`config/classics.json` → arXiv `id_list`，经典不受时间窗与 frontier 衰减门槛限制，`meta.classic=true`）→ 打标评分分诊 → 精读队列 → `fetch` PDF → paper-analyzer 精读 → 产物沉淀；`generate` 同时产出知识库骨架、周报与 `site/` 整站；GitHub Actions 每周二 / 周五定时采集回写。**跨仓联动（P5，2026-12-28）已交付**：`site/feeds/radar.json` 雷达前沿只读 feed + `rescore` 离线重算，供 `autonomous_driving` 候选池消费。后续为可选增强（RSS 扩容、语义检索等），见 `PLAN.md`。

## 目标用法

```bash
python -m src.pipeline collect    # 采集 → data/records.jsonl
python -m src.pipeline generate   # data → content/ + site/
python -m src.pipeline            # 上面两步
python -m src.pipeline rescore    # 离线重算打标/评分/分诊（改配置后用，不联网；时间锚定 data_anchor）
python -m src.pipeline fetch arxiv:2609.39841   # 下载单篇 PDF（精读用）
python -m src.pipeline reading-task arxiv:2609.39841   # 输出精读任务简报（PDF 不存在时先下载）
python -m src.pipeline pdf-text arxiv:2609.39841        # 可选：提取 PDF 全文 + 抽取式摘要（需 pypdf/PyMuPDF，可用 MOT .venv）
python -m src.serve               # 预览站点
```

## 站点（整站）

`python -m src.pipeline generate` 把 `data/records.jsonl` 投影成 `site/` 五页型静态站 + 只读雷达 feed（除看板筛选 JS 外零依赖，可离线打开或直接托管）：

- `/` 首页：雷达 Hero + 近 7 天脉冲（新增论文 / 高分论文 / 行业信号）+ 近 7 天前沿精选（窗口锚点取数据水位，非运行时刻）
- `/papers/` 论文看板：主题筛选 + 快速筛选（「雷达」按关键词派生、「经典」按 `meta.classic` 标记，见 `config/topics.json` → `quick_filters`）、**站内搜索框**（标题/摘要 BM25 关键词检索，标题词 ×3 加权，与筛选可组合；索引 `site/search-index.js` 离线加载）、前沿分/最新排序、每卡 0–100 frontier 热度条（青 < 40 ≤ 琥珀 < 70 ≤ 橙）、开源/会议/多源合并信号
- `/topics/` 主题：四方向脉象 + 各自按前沿分前 5 条目
- `/digests/` 周报：按周归档索引，每周一页（与 `content/digests/` 同口径）
- `/industry/` 行业：行业动态（HN / RSS，来源徽章 + ▲/💬 热度）+ 行业相关论文
- `/feeds/radar.json` 雷达前沿只读 feed（schema v1）：`quick_filters.radar` 命中 ∧ `radar-fusion` 命中词数 ≥ 2 ∧ 数据锚点往前 120 天，按 relevance / 日期排序截前 50；供 `autonomous_driving` 候选池消费（锚点为数据水位，重跑幂等）

```bash
python -m src.pipeline generate   # 重新生成 site/
python -m src.serve               # 本地预览 → http://127.0.0.1:8787/
```

`site/` 是纯投影，整目录删掉可重建；生成器永不碰 `content/` 人工区。`site/search-index.js` 为站内关键词检索索引（`window.AURORA_SEARCH`，`<script src>` 加载，离线可用）。

## 自动化

`.github/workflows/collect.yml`：每周二 / 周五（UTC 03:00 ≈ 北京 11:00）自动 `collect + generate`，有变更才回写仓库；支持 workflow_dispatch 手动触发。采集窗口（各源 ≥ 14 天）覆盖 3–4 天间隔，不漏论文。

## 精读工作流

`python -m src.pipeline generate` 会按 `config/reading_profile.json`（精读兴趣画像：方向 + 关键词 + 阈值 + skip 列表）给全部论文算 relevance，生成 `content/papers/queue.md` 精读队列——按方向分组、标注命中原因、自动跟踪状态（待精读 / 已下载 / 已完成）；快速筛选命中项（如雷达）可用 `quick_filter_min_relevance` 单独设豁免阈值。改 `config/reading_profile.json` 后用 `python -m src.pipeline rescore` 离线重算 relevance（不联网），再 `generate` 刷新队列：

1. 在 `queue.md` 里挑一篇 → `python -m src.pipeline fetch arxiv:<id>` → PDF 落在 `content/papers/arXiv_<id>.pdf`，随 git 跟踪（已存在即跳过 = 版本固化，精读报告引用的原文不随 arXiv 更新漂移）
2. 把该 PDF 路径喂给 `paper-analyzer` 技能精读 → 产物自动落在同目录 `content/papers/arXiv_<id>/`，git 跟踪；队列里该篇自动转入「已完成」
3. 不想读的写进 profile 的 `skip_ids`；队列的生成区可整段重建，「我的精读顺序」人工区生成器不碰
4. 流水线永不覆盖 `content/papers/` 的人工区
5. 经典种子层（`config/classics.json` 的 arXiv id）全量进队列并建知识卡，不受 relevance / frontier 衰减门槛限制（条目带「（经典）」标记）；`frontier_score` 仍保持「当前热度」原义不变
6. 可选 PDF 全文提取：`python -m src.pipeline pdf-text [arxiv:<id>] [--force]` 用 pypdf（或 PyMuPDF）把已 fetch 的 PDF 提取到 `content/papers/arXiv_<id>.txt` 并输出抽取式摘要（不依赖 LLM）；依赖惰性导入，默认零依赖环境/CI 不受影响。可用 MOT `.venv` 运行：`D:/UGit/MOT/.venv/Scripts/python.exe -m src.pipeline pdf-text ...`

## 知识库与周报

`generate` 在 `content/` 里维护知识库骨架——人工正文优先，生成器只写锚点内生成区（`<!-- aurora:begin/end -->` 之间整段重建，之外永不碰）：

- `content/topics/<id>.md`：四主题页。「导读」是人工区；条目索引为生成区（主题脉象 + 按前沿分前 24 条）
- `content/papers/arXiv_<id>.md`：高分论文卡片（新建双闸：frontier ≥ 60 且 relevance ≥ 60，约前 15%；经典种子豁免双闸），摘要/链接/标签/信号快照。已存在即跳过、不随分数回写，笔记区随便写
- `content/digests/YYYY-Wnn.md`：周报。数据锚点（最新 `collected_at`）所在 ISO 周（UTC）发布条目按前沿分汇总，论文取前 12 + 行业条目；经典种子不进周报（不产生历史单篇周页）；「编者按」人工区，旧周文件不回写。生成结果只由 `data/` 决定，重跑幂等

阈值与条数在 `config/sources.json` → `knowledge` / `digest`。

## 与 autonomous_driving 联动

- 生产端：`python -m src.pipeline generate` 同时产出 `site/feeds/radar.json`（GitHub Pages 公开 URL：`https://hello-wangjj.github.io/aurora-autonomy/feeds/radar.json`）。
- 消费端：`D:/UGit/MOT/autonomous_driving/scripts/sync_radar_feed.py --feed <路径或 URL>` 按学习域 scope 过滤并扫描 radar README 的 `arXiv:xxxx` 去重，产物写 `reports/radar_frontier_inbox.md`（ad 的 gitignore 目录，非 SSOT 候选池，不写任何人工账本）。
- **归属约定**：雷达学习域论文的精读工作区 SSOT 在 `D:/UGit/MOT/autonomous_driving/perception/radar/resources/papers/`；aurora 仅做发现、采集、队列与非雷达知识卡，不重复做同篇深度精读。
- 跨仓依赖单向、无环：aurora 只产出公开 feed，不写 ad；ad 只读 feed 并扫描自己的 README，不写 aurora。
- 设计/计划：`docs/linkage-autonomous-driving/DESIGN.md`、[PLAN.md](docs/linkage-autonomous-driving/PLAN.md)。

## 跟踪主题

1. 端到端 / VLA 自动驾驶
2. 感知与多传感器融合
3. 工业界产品与量产
4. 数据集 / 仿真 / 评测

采集打标按四主题关键词（`config/topics.json`）；精读分诊按个人兴趣画像（`config/reading_profile.json`），颗粒度更细，改配置即调分诊。
