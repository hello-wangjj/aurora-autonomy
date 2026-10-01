# Aurora Autonomy — 设计说明

自动驾驶前沿观测站：一套仓库同时承担**结构化知识库、自动化情报站、论文追踪看板、可浏览网站**。

## 1. 产品定位

| 角色 | 载体 | 职责 |
|------|------|------|
| 结构化知识库 | `content/**/*.md` | 主题页、论文笔记、行业条目，可检索可增量沉淀 |
| 自动化情报站 | `src/collectors/` + 定时任务 | 从 arXiv / HN / RSS 自动抓取并归档 |
| 论文追踪看板 | 站点 `/papers/` | 筛选、排序、frontier 分数、主题分布 |
| 可浏览网站 | `site/`（生成） | 时间线、主题导航、周报阅读 |

数据流（单向、无循环依赖）：

```mermaid
flowchart LR
  A[arXiv API] --> C[collectors]
  B[HN Algolia] --> C
  D[RSS 源] --> C
  C --> E[data/*.jsonl]
  E --> F[process 打标/评分]
  F --> G[content/ Markdown]
  F --> H[site/ 静态站]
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
- `topics`: 由规则打标，可多主题
- `frontier_score`: 0–100，启发式（时效 × 关键词密度 × 来源权重）

## 4. 自动化策略

| 来源 | 通道 | 频率 | 说明 |
|------|------|------|------|
| arXiv | 官方 API | 每日 | 主论文源，稳定、可批量 |
| Hacker News | Algolia 搜索 | 每日 | 行业热议与产品动态代理信号 |
| 行业 RSS | 各厂博客/媒体 feed | 每日 | Waymo、TechCrunch TC 等 |
| 人工补录 | `content/` 手工文件 | 随时 | 精读笔记、深度评述 |

入口：

```bash
python -m src.pipeline          # 采集 → 打标 → 生成知识库/周报/站点
python -m src.serve             # 本地预览 site/
```

增量规则：同一 `id` 更新 `collected_at` 与分数，不重复插入。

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
- 首页 Hero 2 栏：文案 + 脉冲指标（本周新增论文 / 高分论文 / 行业信号）
- 论文看板：筛选条（主题/时间/排序）+ 卡片列表（标题、作者、摘要截断、topics、score 热度条）
- 密度：一页尽量一屏可扫完 6–8 张卡片，不做大图铺满

**签名时刻**

1. **Hero 雷达网格**：浅色 BEV 网格上一条缓慢扫过的青色扫描线（CSS 动画，不依赖 JS 重活），呼应「观测站」。
2. **Frontier 热度条**：每张论文卡右端一条 0–100 的青→橙热度条，一眼看出「有多前沿」。

**响应式**：≤768px 单列，顶栏折成品牌 + 菜单，卡片全宽。

## 6. 目录约定

```text
aurora-autonomy/
  DESIGN.md            # 本文件
  README.md            # 使用说明
  AGENTS.md            # 工程规则
  PLAN.md              # 分阶段实施计划与状态
  config/
    topics.json        # 主题定义 + 关键词
    sources.json       # 采集源配置（含 rate_limit，键为 host 名）
  src/
    models.py          # 记录与读写（配置读取也在此）
    classify.py        # 主题打标（keyword_hits 严格命中 + classify_topics 带 fallback）
    score.py           # frontier 分数
    pipeline.py        # collect / generate 入口
    serve.py           # 本地预览 site/
    collectors/
      common.py        # arXiv id 归一 / Atom 解析 / 时间工具
      http_util.py     # 统一 HTTP：按 host 节流 + 带退避重试
      {arxiv,papers_cool,paper_insight,alphaxiv,hf_daily}.py   # 已实现
      {hn,rss}.py 待加 # P1+ 行业信号源
    generate/          # Record → Markdown / HTML（P2–P4）
  data/                # 原始归档 JSONL（git 跟踪）
  content/             # 生成 + 手工知识库 Markdown
    papers/ topics/ industry/ digests/
  site/                # 生成的静态站（git 跟踪，可直接托管）
  scripts/             # 可选薄封装
```

## 7. 分层交付

1. **L1 采集已交付**：配置 + 数据模型 + arXiv/papers.cool/paper-insight/alphaxiv/HF Daily 采集（canonical id 归一 + 限速 + 重试）+ 打标评分 + `python -m src.pipeline collect`
2. **L2 可续**：HN/RSS 行业源、生成器（看板/知识库/周报，P2–P4）、GitHub Actions 定时采集、全文 PDF 解析、RSS 源扩容
3. **L3 可续**：语义检索、个性化推送、与 paper-analyzer 联动生成精读

## 8. 验收标准

- [ ] `python -m src.pipeline` 一次跑通，产出非空 `data/` `content/` `site/`
- [ ] 站点可在本地 HTTP 打开，能看到论文看板与主题页
- [ ] 同一命令重复执行不产生重复记录
- [ ] 主题打标覆盖用户选定的四个方向
