# 变更日志

格式参考 Keep a Changelog。版本号唯一来源是 `src/__init__.py` 的 `__version__`。

发版三步：改 `__version__` → 在此补条目 → commit 后打 `git tag vX.Y.Z` 随提交推送。

## [Unreleased]

## [1.2.0] - 2026-12-29

P5–P8：跨仓联动、站内检索、精读半自动 / RSS 扩容、PDF 全文提取，以及 pyproject / uv 项目配置。

### 新增

- 经典论文种子层：`config/classics.json`（首批 18 篇）+ `src/collectors/classics.py`（arXiv `id_list`，绕过时间窗，`meta.classic=true`）；经典全量进队列与知识卡片、看板增「经典」快速筛选、周报/首页滚动窗口排除经典
- 看板「雷达」快速筛选（`config/topics.json` → `quick_filters`）；采集补充雷达查询（arXiv / paper-insight）
- GitHub Pages 自动部署（`.github/workflows/pages.yml`），站点上线 <https://hello-wangjj.github.io/aurora-autonomy/>
- smoke test（`tests/test_smoke.py`）与 CI（`.github/workflows/ci.yml`）
- 雷达前沿只读 feed（P5 跨仓联动，2026-12-28）：`src/generate/radar_feed.py` → `site/feeds/radar.json`（schema v1；`quick_filters.radar` ∧ `radar-fusion` 命中词数 ≥ 2 ∧ 近 120 天；数据水位锚点、重跑字节一致）
- `python -m src.pipeline rescore` 离线重算子命令：`apply_scores` 支持可选 `now`，frontier 时间锚定 `data_anchor`（不联网、不增删记录、跨时间幂等）
- 与 `D:/UGit/MOT/autonomous_driving` 联动落地：ad `scripts/sync_radar_feed.py` 消费 feed → 非 SSOT 候选池（scope 过滤 + README arXiv id 去重，写入 gitignore 的 `reports/radar_frontier_inbox.md`）；设计/计划见 `docs/linkage-autonomous-driving/`
- 站内关键词检索（P6）：`src/generate/search.py` 生成 `site/search-index.js`（paper 标题词 ×3 + 摘要 BM25 倒排，`<script src>` 离线加载）；`/papers/` 增搜索框，与主题/快速筛选组合并按匹配分排序
- 精读任务简报（P7）：`python -m src.pipeline reading-task arxiv:<id>` 复用 `fetch` 补 PDF 并输出 paper-analyzer 任务简报（不创建 `arXiv_<id>/` 目录，避免队列误判 done）
- RSS 源扩容（P7）：`config/sources.json` → `rss.feeds` 4→7，新增 IEEE Spectrum Transportation / Ars Technica Cars / Electrek
- PDF 全文提取 + 抽取式摘要（P8，可选本地）：`src/pdf_extract.py` + `python -m src.pipeline pdf-text [arxiv:<id>] [--force]`；pypdf/PyMuPDF 惰性导入（默认零依赖 CI 不导入），sidecar 写 `content/papers/arXiv_<id>.txt`，输出词频句子打分抽取式摘要
- 新增 `pyproject.toml`（仿 MOT uv 配置）：核心 `dependencies = []` 保持零依赖；可选 extra `pdf`（pypdf / pymupdf）；`dev` 工具组（black / ruff / mypy / pytest）；uv 阿里云镜像、pytest/black/ruff/mypy 配置；Python 锁定 `3.12.10`（`.python-version` 与 MOT 一致，复用 uv 缓存）

### 变更

- `generate` 以数据锚点（最新 `collected_at`）为时间基准：首页改近 7 天滚动窗口，周报写锚点所在 ISO 周；输出只由 `data/` 决定、重跑幂等
- 新闻同题去重：标题归一后只留信号最强一条（`models.dedupe_news`）
- 知识库卡片新卡双闸：`frontier ≥ 60` 且 `relevance ≥ 60`（旧卡保留不回写）；精读队列 `min_relevance` 70 + 雷达快速筛选豁免 60
- RSS 换源：The Robot Report（Cloudflare 403）→ The Verge Transportation，新增 IEEE Spectrum Robotics
- `config/reading_profile.json` 的 `radar-fusion` 词表按 ad `perception/radar/theory/README.md` 十域人工对齐（跨域泛词不收或收窄为专有短语）；rescore 后 `read_domain` 迁移 7 篇
- smoke test 扩至 25 项：覆盖 radar feed、rescore、站内检索索引/前端输出、reading-task 与 PDF 抽取式摘要
- `site/` 论文看板卡片增加 `data-id`（供站内检索按 id 定位卡片）

### 文档

- PLAN 增「P4 之后」节：先真实使用一轮（CI 首跑 + 精读），可选项按触发条件排队（站点托管优先）
- USAGE 增「换机器开发 checklist」（§11）：旧机收尾 / 新机就绪 / 防撞 rebase / 行尾保证 / 预期差异
- README / USAGE / DESIGN / PLAN 同步 P5 跨仓联动（`site/feeds/radar.json`、`rescore`、雷达域精读 SSOT 与单向依赖约定）；PLAN 增 P5 节并修正已过时的目录/候选表说明
- README / USAGE / DESIGN / PLAN 同步 P6/P7：站内关键词检索、`reading-task`、RSS 扩容与可选项状态更新

### 修复

- 补 `.gitattributes`：入库统一 LF（`* text=auto`）、`*.pdf` 标记 binary——跨机器 / 跨
  `core.autocrlf` 配置协作时，`generate` 重写产物不再产生行尾假 diff（A/B 实测：同条件下
  无属性报 M、有属性干净）；USAGE 补多机器协作须知

## [1.1.0] - 2026-10-03

P3 知识库与周报 + P4 整站与自动化：观测站四期（P0–P4）全部交付。

### 整站 + 自动化（P4）

- `site/` 五页型 32 页：首页（雷达 Hero + 脉冲指标 + 本周前沿精选）、论文看板（导航接通）、主题页、
  周报索引 + 每周一页、行业页；根路径由跳转页换成真首页
- 周报页与 `content/digests/`、主题页与 `content/topics/` 共享选数口径（`week_selection` / `topic_stats`），两处同源同算
- GitHub Actions：每周二 / 周五（UTC 03:00）定时 `collect + generate`，无变更不提交，可手动触发
- 视觉按 DESIGN.md：纸面色 + 传感器青 + Hero 雷达扫描 + 热度条，≤768px 单列

### 行业信号源（P1+ 补齐）

- HN 采集：Algolia `search_by_date`（tags=story + numericFilters 时间窗下推），upvotes / 评论数入 meta
- RSS 采集：RSS 2.0 / Atom 最小解析（stdlib 零依赖、feed 级降级、链接 sha1 幂等 id）；Waymo feed URL 修正（`feed/` 404 → `rss.xml`）
- 行业条目口径收紧：news / dataset 须命中主题关键词才进周报与行业页（检索噪声留档不上墙）

### 知识库 + 周报（P3）

- `content/topics/<id>.md` 主题页骨架：主题脉象 + 按前沿分的条目索引（生成区整段重建）+ 人工导读区（生成器不碰）
- 高分论文卡片 `content/papers/arXiv_<id>.md`（frontier ≥ 60，约前 15%）：摘要 + 链接 + 标签 + 信号快照；已存在即跳过、不随分数回写，笔记区人工维护
- `content/digests/YYYY-Wnn.md` 周报：本周（ISO 周，UTC）发布条目按前沿分汇总（论文取前 12 + 行业条目），编者按人工区；旧周文件不回写
- 锚点机制抽到 `generate/anchor.py`，queue / topics / digest 共用（生成区整段重建、锚点独占一行防误配、缺锚点追加不覆盖）；阈值与条数进 `config/sources.json` → `knowledge` / `digest`

### 修复（两轮 review 跟进）

- CI 采集前先 `git pull --rebase --autostash` 同步远端基线：本地手动采集推送后，CI 不再
  non-fast-forward、也不再漏并远端已入库记录（push 前才 pull 会与远端采集提交 rebase 冲突，
  根因是采集底座过时）
- CI 定时与手动触发加 concurrency 组（重叠时取消旧跑）与 30 分钟超时
- 礼貌爬虫 User-Agent 版本号接 `__version__`（原先写死 0.1）
- `fetch` 下载同样经按 host 限速（此前仅 collect 配置，批量精读会绕过 arXiv 礼节间隔）
- `queue.md` 头部不再烘焙 relevance 数值（改指向 config，调阈值后说明不过期）
- 站点行卡渲染去重（`_title_link` / `_meta_bits`）、queue 死变量清理

### 文档

- 新增 `USAGE.md` 使用指南：环境 / 日常节奏 / 站点导览 / 精读工作流 / 人工区写法 / 配置速查 / 运维须知 / 发版流程
- 全量文档对齐 P3/P4 落地现状：DESIGN 数据流补 HN/RSS 两源、meta 字段补 comments 与 feed、分层交付 L2 收官

## [1.0.0] - 2026-10-02

首个正式版本：自动驾驶前沿观测站的**论文追踪闭环**（P0 框架 + P1 情报站 + P2 论文看板）。

### 情报站

- 五源采集：arXiv / papers.cool / paper-insight / alphaXiv / HF Daily；canonical id 归一、幂等合并、按 host 限速 + 退避重试，源失败降级不崩溃
- 打标质量体系：领域闸（domain_keywords）+ 强词/泛词两级关键词，域外论文归档即剔，归档即主题内情报；无 fallback 假标签
- frontier 分数（时效 × 前沿关键词 × 来源权重）与精读分诊 relevance，配置改动全库生效

### 精读工作流

- `content/papers/queue.md` 精读队列：按方向分组、状态流转、人工区生成器不碰
- `fetch arxiv:<id>` 下载 PDF 版本固化入库，对接 paper-analyzer 精读

### 论文看板

- `site/papers/` 单页静态站：主题筛选、前沿分/最新排序、每卡 0–100 frontier 热度条、开源/会议/多源合并信号
- 视觉按 DESIGN.md（纸面色 + 传感器青 + mono 元数据）；零外部依赖、离线可开，`site/` 纯投影可整目录重建

### 待续（见 PLAN.md）

- P1+：HN / RSS 行业信号源
- P3：知识库 + 周报；P4：整站 + 定时采集自动化
