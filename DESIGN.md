# Aurora Autonomy — 设计说明

自动驾驶前沿观测站：一套仓库同时承担**结构化知识库、自动化情报站、论文追踪看板、可浏览网站**。

## 1. 产品定位

| 角色 | 载体 | 职责 |
|------|------|------|
| 结构化知识库 | `content/**/*.md` | 主题导读、高分论文卡片与笔记，可检索可增量沉淀 |
| 自动化情报站 | `src/collectors/` + 定时任务 | 从 arXiv / papers.cool / paper-insight / alphaXiv / HF Daily 自动抓取并归档 |
| 论文追踪看板 | 站点 `/papers/`（P2） | 筛选、排序、frontier 分数、主题分布 |
| 精读工作流 | `content/papers/` + paper-analyzer | 队列分诊 → `fetch` PDF（版本固化）→ reviewer 级精读 → 产物沉淀 |
| 可浏览网站 | `site/`（生成，P4 整站） | 首页、论文看板、主题、周报、行业 |

数据流（单向、无循环依赖）：

```mermaid
flowchart LR
  A[arXiv API] --> C[collectors]
  P[papers.cool] --> C
  PI[paper-insight] --> C
  X[alphaXiv] --> C
  HF[HF Daily] --> C
  HN[HN Algolia] --> C
  R[行业 RSS] --> C
  C --> E[data/records.jsonl]
  E --> F[打标/评分/分诊/域闸]
  F --> G[content/ Markdown 含精读队列]
  F --> H[site/ 整站]
  F --> I[digests/ 周报]
```

## 2. 跟踪范围（主题分类）

| ID | 名称 | 说明 |
|----|------|------|
| `e2e-vla` | 端到端 / VLA 自动驾驶 | E2E、VLA、世界模型、驾驶策略、DriveVLM/UniAD/EMMA 一系 |
| `perception-fusion` | 感知与多传感器融合 | BEV、Occupancy、4D 毫米波、多模态融合、检测跟踪 |
| `industry` | 工业界产品与量产 | 特斯拉 FSD、Waymo、Robotaxi、量产落地、供应链 |
| `datasets-sim` | 数据集 / 仿真 / 评测 | nuScenes、Waymo Open、CARLA、闭环评测、仿真引擎 |

政策法规不纳入本期范围。

## 3. 数据模型

统一记录字段（JSONL，一行一条，按 `id` 幂等去重）：

```json
{
  "id": "arxiv:2405.12345",
  "type": "paper",
  "title": "...",
  "authors": ["..."],
  "abstract": "...",
  "url": "https://arxiv.org/abs/...",
  "pdf_url": "https://arxiv.org/pdf/...",
  "source": "arxiv",
  "topics": ["e2e-vla"],
  "published_at": "2025-05-01T00:00:00Z",
  "collected_at": "2025-05-20T12:00:00Z",
  "frontier_score": 72.5,
  "meta": {}
}
```

- `type`: `paper` | `news` | `dataset`
- `topics`: 由规则打标（领域闸 + 强词/泛词），可多主题；打标为空的 paper 在
  collect 归档时剔除，`data/` 只存主题内情报（news/dataset 豁免）
- `frontier_score`: 0–100，启发式（时效 × 关键词密度 × 来源权重）
- 关键词匹配约定：classify（打标）、score（frontier）、triage（分诊）三处共用
  `classify.matching_keywords`——词干边界 + 单复数变体（-s/-es/y→ies），
  既防 `eval` 误中 `retrieval`，也保证 `world model` 命中 `world models`；
  动名词等派生形态（如 `world modeling`）走词表维护，不膨胀正则。
  泛词档 `weak_keywords` 单独命中不打标、须与同主题强词或领域闸
  `domain_keywords` 共现才计数（benchmark/tracking/planning 等裸泛词曾
  单词独撑大量误标，datasets-sim 一度被撑到全库 77%；而域内论文的
  "planning" 是真信号）；零命中记录 topics 为空，不做 fallback 顶替——
  假标签会污染真实标签与筛选。归档域闸：collect 时打标为空的 paper
  不入库，被剔记录留在 git 历史，关键词扩充后 365 天 lookback 的源会重送
- `meta`: 来源富信号与派生字段——`sources`（哪些源见过它，canonical 合并追加）、
  `upvotes`（HF / HN）/`comments`（HN）、`github_url`/`github_stars`（alphaXiv）、
  `venue`/`code_status`/`keywords`（paper-insight）、`feed`（RSS）、
  `relevance`/`read_domain`/`read_hits`（精读分诊，由 `config/reading_profile.json` 驱动）

## 4. 自动化策略

| 来源 | 通道 | 频率 | 说明 |
|------|------|------|------|
| arXiv | 官方 API | 每周 2 次 | 主论文源，按提交时间捞新 |
| papers.cool | search feed | 每周 2 次 | 主题词定向检索（≥5s/请求，只打 feed） |
| paper-insight | `/search/papers` 公开 JSON | 每周 2 次 | 会议论文初筛元数据（venue/code_status） |
| alphaXiv | `/v1/search/paper` 公开 JSON | 每周 2 次 | 存量富元数据补充（摘要/github_url/metrics） |
| HF Daily Papers | `daily_papers` API | 每周 2 次 | 社区热点信号（关键词双闸过滤） |
| Hacker News | Algolia 搜索 | 每周 2 次 | 行业热议与产品动态代理信号 |
| 行业 RSS | 各厂博客/媒体 feed | 每周 2 次 | Waymo、TechCrunch、The Verge Transportation、IEEE Spectrum Robotics |
| 经典种子 | arXiv `id_list`（`config/classics.json`） | 每周 2 次 | 经典论文元数据，不受时间窗与 frontier 衰减门槛限制（`meta.classic=true`） |
| 人工补录 | `content/` 手工文件 | 随时 | 精读笔记、深度评述 |

节奏：每周 2 次（建议周二 / 周五），与打工人的 review 节奏对齐。不漏论文的保证是
「采集窗口 > 采集间隔」——各源 `days_lookback` ≥ 14 天，3–4 天的间隔绰绰有余；
frontier 分数（半衰期 10 天）随每次采集全量重算，时效性不受影响。

统一节流按 host 最小间隔（`config/sources.json` → `rate_limit`），带退避重试。

自动化：`.github/workflows/collect.yml` 每周二 / 周五（UTC 03:00 ≈ 北京 11:00）自动
`collect + generate`，有变更才回写仓库；支持 workflow_dispatch 手动触发。

入口：

```bash
python -m src.pipeline collect    # 采集 → 打标/评分/分诊 → 域闸归档
python -m src.pipeline generate   # data → content/（精读队列 + 知识库 + 周报）+ site/（含 feeds/radar.json）
python -m src.pipeline rescore    # 离线重算打标/评分/分诊（时间锚定 data_anchor，重跑幂等）
python -m src.pipeline fetch arxiv:<id>   # 下载单篇 PDF（精读用）
python -m src.serve               # 本地预览 site/
```

增量规则：有 arXiv id 的记录统一 `arxiv:<id>` canonical id，同 id 幂等合并（incoming 优先、补缺、meta.sources 追加）；topics / frontier_score / relevance 每次全量重算，配置改动即全库生效；只改配置不想联网时跑 `rescore`（同一重算链，frontier 时间锚定 `data_anchor`，重跑字节一致）。

雷达前沿 feed：`generate` 产出 `site/feeds/radar.json`（schema v1，锚点取数据水位，重跑幂等），供 `D:/UGit/MOT/autonomous_driving` 的 `scripts/sync_radar_feed.py` 消费。跨仓单向：aurora 只生产公开产物，不写 ad；雷达学习域论文精读 SSOT 在 ad 的 `perception/radar/resources/papers/`。

## 5. 站点视觉方向

**风格锚点**：Linear 的克制密度 + The Pudding 的数据叙事 + 深空任务控制台的「观测站」气质。不是营销落地页，是**科研情报台**。

**色板**

| 用途 | 色值 |
|------|------|
| 纸面底 | `#F6F4EF` |
| 卡片面 | `#FFFFFF` |
| 墨色 | `#141821` |
| 次级文字 | `#5C6573` |
| 分割线 | `#E2DDD4` |
| 主强调（传感器青） | `#0D9488` |
| 警示/新增（余烬橙） | `#C2410C` |
| Aurora 渐变（仅 Hero） | `#0D9488 → #5B8DEF → #7C6AEF` |

**字体**

- 显示/正文：`Inter, "PingFang SC", "Microsoft YaHei", system-ui, sans-serif`
- 数据/编号/日期：`"JetBrains Mono", ui-monospace, monospace`
- 标题 28–40px / 600–700，正文 15–16px / 400，元数据 12px mono

**布局系统**

- 内容最大宽 1120px，左右留白 24–32px
- 12 列栅格，卡片间距 16px，区块间距 48px
- 顶栏：品牌 + 导航（首页/论文/主题/周报/行业）+ 主题 chips
- 首页 Hero 2 栏：文案 + 脉冲指标（近 7 天新增论文 / 高分论文 / 行业信号）
- 论文看板：筛选条（主题/时间/排序）+ 卡片列表（标题、作者、摘要截断、topics、score 热度条）
- 主题 / 周报 / 行业页：行卡流（前沿分、来源徽章、▲/💬 热度、主题 chips），与看板同一套视觉语言
- 密度：一页尽量一屏可扫完 6–8 张卡片，不做大图铺满

**签名时刻**

1. **Hero 雷达网格**：浅色 BEV 网格上一条缓慢扫过的青色扫描线（CSS 动画，不依赖 JS 重活），呼应「观测站」。
2. **Frontier 热度条**：每张论文卡右端一条 0–100 的青→橙热度条，一眼看出「有多前沿」。

**响应式**：≤768px 单列，顶栏折成品牌 + 菜单，卡片全宽。

## 6. 目录约定

```text
aurora-autonomy/
  DESIGN.md            # 本文件
  README.md            # 使用说明（含精读工作流）
  AGENTS.md            # 工程规则
  PLAN.md              # 分阶段实施计划与状态
  config/
    topics.json        # 主题定义 + 关键词
    sources.json       # 采集源配置（含 rate_limit，键为 host 名）
    reading_profile.json  # 精读兴趣画像（方向/关键词/阈值/skip）
  src/
    models.py          # 记录与读写（配置读取也在此）
    classify.py        # 主题打标（强词命中 + 泛词需共现；零命中为空＝未分类）
    score.py           # frontier 分数
    triage.py          # 精读分诊 relevance
    pipeline.py        # collect / generate / fetch / rescore 入口
    serve.py           # 本地预览 site/
    collectors/
      common.py        # arXiv id 归一 / Atom 解析 / 时间工具
      http_util.py     # 统一 HTTP：按 host 节流（发起间隔语义）+ 带退避重试
      {arxiv,papers_cool,paper_insight,alphaxiv,hf_daily}.py   # 论文源（已实现）
      {hn,rss}.py        # 行业信号源（已实现）
    generate/
      anchor.py        # 锚点区读写：生成区整段重建，锚点外人工区不碰（queue/topics/digest 共用）
      queue.py         # 精读队列（已实现）
      radar_feed.py    # 雷达前沿只读 feed（site/feeds/radar.json，供 autonomous_driving 消费）
      site.py          # 整站（P4：首页/看板/主题/周报/行业）
      knowledge.py     # 主题页骨架 + 高分论文卡片（P3）
      digest.py        # 周报 YYYY-Wnn（P3）
  data/                # 情报归档 JSONL（域内，git 跟踪）
  content/             # 生成 + 手工知识库 Markdown
    papers/            # 精读工作区：queue.md + arXiv_<id>.md 卡片（高分快照）+ arXiv_<id>.pdf（git 跟踪，版本固化）+ arXiv_<id>/ 产物
    topics/ industry/ digests/
  site/                # 生成的整站（git 跟踪，可直接托管，P4；含 feeds/radar.json）
  scripts/             # 可选薄封装
```

## 7. 分层交付

1. **L1 已交付**：配置 + 数据模型 + 七源采集（五论文源 + HN/RSS 行业信号；canonical id 归一 + 限速 + 重试）+ 打标评分 + 精读分诊（relevance + `queue.md` 队列）+ `fetch` PDF（版本固化入库）
2. **L2 已交付（P2–P4）**：论文看板、知识库骨架（主题页 + 高分论文卡片）、周报、整站（首页/看板/主题/周报/行业）、GitHub Actions 定时采集回写
3. **L3 可续**：全文 PDF 解析、RSS 源扩容、语义检索、个性化推送、与 paper-analyzer 联动生成精读（工作流已通，联动自动化待做）

## 8. 验收标准

- [x] `python -m src.pipeline collect` 一次跑通，产出非空 `data/`（429 条唯一记录，经两轮 review 修复与档案清洗）
- [x] 同一命令重复执行不产生重复记录（canonical id 归一 + 幂等合并）
- [x] 主题打标覆盖用户选定的四个方向
- [x] `generate` 产出精读队列 `content/papers/queue.md`（按方向分组、状态流转、人工区保护）
- [x] P2：站点可在本地 HTTP 打开，能看到论文看板（`site/papers/`，主题页随 P3/P4 交付）
- [x] P3：知识库骨架与周报可生成（4 主题页 + 50 张高分卡片 + 本周周报），手工导读/笔记/编者按
  再跑流水线仍在；卡片已存在不覆盖、不随分数回写
- [x] P4：整站可浏览（首页雷达 Hero + 脉冲 / 论文看板 / 主题 / 周报 27 周页 / 行业），本地 serve
  截图目检通过（含 ≤768px 单列）；GitHub Actions 每周二 / 周五定时 collect + generate
- [x] HN / RSS 行业源入库（70 条 news；Waymo feed URL 修正后 3 feed 全绿）
