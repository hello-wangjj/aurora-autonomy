# Aurora Autonomy — 实施计划

> 状态：P0–P4 四期全部交付（框架 / 情报站 / 看板 / 知识库与周报 / 整站与自动化），v1.1.0 已发。
> 下一步：先真实使用一轮（CI 首跑 + 人工精读），开发优先站点托管，其余可选项按触发条件排队——见 §3 末「P4 之后」。

## 0. 三个东西怎么拼

一句话：**情报站管「进」，知识库管「懂」，论文看板管「看」**。

```mermaid
flowchart TB
  subgraph in [情报站 · 自动进料]
    A1[arXiv API]
    A2[papers.cool Atom]
    A3[HF Daily Papers]
    A4[HN / RSS]
    A5[人工补录]
  end
  subgraph store [数据底座]
    S[(data/records.jsonl)]
  end
  subgraph out [产出面]
    O1[知识库 content/]
    O2[论文看板 site/papers]
    O3[周报 digests]
    O4[整站 site/]
  end
  A1 --> S
  A2 --> S
  A3 --> S
  A4 --> S
  A5 --> S
  S --> O1
  S --> O2
  S --> O3
  O1 --> O4
  O2 --> O4
  O3 --> O4
```

| 产品面 | 是什么 | 从哪来 | 长什么样 |
|--------|--------|--------|----------|
| **情报站** | 定时抓取 + 去重归档的原始情报 | arXiv / papers.cool / HF Daily / HN / RSS 全自动 | `data/records.jsonl`，一条一行，带主题标签与 frontier 分数 |
| **知识库** | 可沉淀、可精读的主题知识 | 情报站数据「生成目录」+ 人工/子智能体「写深内容」 | `content/topics/` 主题导读、`content/papers/` 论文卡片与精读笔记 |
| **论文看板** | 可筛选排序的论文追踪页 | 纯从 `data/` 渲染，不手写 | `site/papers/`：主题筛选、时间排序、热度条 |
| **精读队列** | 挑出值得精读的论文，按方向分组、跟踪状态 | 分诊 relevance（兴趣画像 60% × frontier 30% × 可复现性 10%）生成 | `content/papers/queue.md`：待精读/已下载/已完成 + 人工区 |

### 采集源与速率红线

| 源 | 通道 | GitHub | 角色 | 速率 |
|----|------|--------|------|------|
| arXiv | 官方 API | — | 主论文源（按时间捞新） | ≥6s/请求 |
| [papers.cool](https://papers.cool/) | **search feed** ` /arxiv/search/feed?query=... ` | [bojone/papers.cool](https://github.com/bojone/papers.cool) | 主题词定向检索（主通道）；分类 feed 仅可选补充 | ≥5s/请求；只打 feed，不爬列表 HTML |
| [paper-insight](https://paper-insight.herobase.tech/) | 公开 JSON：`/search/papers`（参数 **`search`**） | [Weihong-Liu/paper_insight](https://github.com/Weihong-Liu/paper_insight) | 会议 + 全站检索；含 `llm_response` / `code_status`，适合初筛元数据 | ≥4s/请求 |
| [alphaXiv](https://www.alphaxiv.org/) | `/search/v2/paper/fast?q=`、`/v1/search/paper?q=`、`/papers/v3/feed` | [alphaXiv](https://github.com/alphaXiv)（产品闭源；公开 [feedback](https://github.com/alphaXiv/feedback) / [OpenResearch](https://github.com/alphaXiv/OpenResearch) / [alphaxiv-py](https://github.com/petroslamb/alphaxiv-py)） | 检索 + feed 热度；公开接口免 key | ≥4s/请求 |
| HF Daily Papers | `huggingface.co/api/daily_papers` | — | 社区热点信号 | ≥3s/请求 |
| HN / RSS | 公开搜索 / feed | [algolia/hn-search](https://github.com/algolia/hn-search) | 行业动态 | ≥2–3s/请求 |

统一节流在 `src/collectors/http_util.py`（按 host 最小间隔），开关与间隔见 `config/sources.json` → `rate_limit`。各源 `github` 字段在 `config/sources.json` 中一一对应。

关键取舍：

- **单一数据底座**（`records.jsonl`）——看板、周报、知识库索引都读它，避免三套逻辑三套真相。
- **知识库不自动灌水**——自动生成的是「索引卡片 + 主题导读骨架」；综述、精读、批评由人或子智能体补，保证有观点。
- **看板是纯投影**——删掉 `site/` 全部生成物可重建；`content/` 里的人工笔记永不被生成器覆盖。

## 1. 数据模型（已定，见 `src/models.py`）

```text
Record {
  id            canonical：有 arXiv id 的一律 arxiv:<id>（五源同文合并为一条）；
                无 arXiv id 的用源前缀：pi:<hash>（paper-insight 站内 id）| hn:xxx | rss:xxx | manual:xxx
  type          paper | news | dataset
  title / authors / abstract / url / pdf_url
  source        arxiv | papers_cool | paper_insight | alphaxiv | hf_daily | hn | rss | manual
                （canonical 合并后保留首见主源；meta.sources 记录全部见过的源）
  topics[]      e2e-vla | perception-fusion | industry | datasets-sim
  published_at / collected_at
  frontier_score  0–100（时效 × 关键词 × 来源权重）
  meta          来源富信号与派生字段：
                sources（见过它的源，canonical 合并追加）｜ upvotes（HF / HN）、comments（HN）｜ github_url/stars（alphaXiv）
                ｜ venue/code_status/keywords（paper-insight）｜ feed（RSS）｜ relevance/read_domain/read_hits（精读分诊）
}
```

主题与关键词：`config/topics.json`；采集源与评分参数：`config/sources.json`。

## 2. 目录职责

```text
config/          主题分类、采集源、评分、精读兴趣画像（改这里调策略）
src/             流水线代码
  collectors/    只负责「拿回 Record」
  generate/      只负责「Record → Markdown / HTML」（当前：queue.py 精读队列）
  models.py      记录与读写
  classify.py    主题打标
  score.py       frontier 分数
  triage.py      精读分诊 relevance
data/            情报站归档（机器写，git 跟踪，增量合并）
content/         知识库（生成骨架 + 人工正文，人工优先）
  topics/        四主题导读
  papers/        精读工作区：queue.md + arXiv_<id>.pdf + arXiv_<id>/ 精读产物
  industry/      行业速览
  digests/       周报
site/            生成的静态站（可整目录重建，P2）
scripts/         薄封装入口（可选）
```

## 3. 分阶段计划

### P0 · 框架（已完成）
- [x] git 仓库、目录骨架、`.gitignore`
- [x] `config/topics.json` 四主题 + 关键词表
- [x] `config/sources.json` 采集源与评分参数
- [x] `src/models.py` 数据模型与幂等合并读写
- [x] `src/classify.py` / `src/score.py` 打标与评分
- [x] 采集器 / 生成器 / 流水线 **接口桩**（签名固定，内部待填）
- [x] `README.md` 使用说明
- [x] 本计划与 `DESIGN.md` 对齐

### P1 · 情报站（已完成：五个论文源；HN/RSS 于 P4 补齐）
- [x] 实现 `collectors/arxiv.py`：官方 API 按查询拉论文（sortBy=submittedDate）
- [x] 实现 `collectors/papers_cool.py`：主通道 search feed，按主题词定向；结果含旧文，入库前按 days_lookback 过滤
- [x] 实现 `collectors/paper_insight.py`：`/search/papers?search=...` 按主题关键词拉取，`llm_response`/`code_status`/`venue` 保留到 meta；条目无 arXiv id，用站内 hash（`pi:xxx`）
- [x] 实现 `collectors/alphaxiv.py`：富接口 `/v1/search/paper?q=`（全量摘要/日期/github_url/metrics），`universal_paper_id` 归一 arXiv id；定位为存量富元数据补充源（开源代码信号）
- [x] 实现 `collectors/hf_daily.py`：HF Daily Papers 热点，时间窗 + 自动驾驶关键词双闸过滤
- [x] **canonical id 归一**：有 arXiv id 的记录统一为 `arxiv:<id>`，多源同文合并为一条（`models.merge_records`，`meta.sources` 记录见过它的源）
- [x] `python -m src.pipeline collect` 写入 `data/records.jsonl`，统一节流 + 带退避重试（`rate_limit` 键为 host 名）
- [x] 重复执行不产生重复 id
- [x] 验收通过：首跑五源 393 条进 → 342 唯一记录（50 条多源归并、10 条带 github_url）；二连跑无重复 id（源端实时新增的记录按增量进入）；抽样标题/主题合理
- [x] 再补 HN、RSS（P4 补齐）：Algolia `search_by_date`（tags=story + numericFilters 时间窗下推）；RSS 2.0 / Atom 最小解析（stdlib 零依赖、feed 级降级、链接 sha1 幂等 id）；Waymo feed URL 修正（`feed/` 404 → `rss.xml`）
- **不做**：papers.cool 列表页 HTML 爬取；paper-insight 登录/注册接口调用

### P2 · 论文看板（已完成）
- [x] 实现 `generate/site.py` 中 papers 页：列表 + 主题筛选 + 按分数/时间排序
- [x] 单页静态 HTML 即可，先不做搜索/全文
- [x] 验收通过：`generate` 后 `python -m src.serve` 本地 HTTP 打开 `site/papers/`（429 张卡、
  主题计数 e2e-vla 195 / perception 96 / industry 27 / datasets-sim 146 / 未分类 118 与库内
  一致、前沿分/最新排序与主题筛选实测、热度条三档配色、≤768px 单列 + 横向热度条）；
  根路径 `/` 自动跳转 `/papers/`；`site/` 纯投影可整目录重建
- [x] 二次 review 修复：打标泛词降级（`weak_keywords` 需与强词共现——benchmark/tracking/
  production/planning 曾单词独撑误标，datasets-sim 一度 330/429=77%，筛选形同虚设）；
  去 fallback（零命中→「未分类」chip，不再假标 e2e-vla——曾把天体物理论文染成端到端）；
  主题色进 `config/topics.json` color 字段；`serve` 换 ThreadingHTTPServer（端口复用 + 多线程）
- [x] 三次优化——领域闸 `domain_keywords` + 归档域闸（collect 剔打标为空的 paper，
  news/dataset 豁免）：真跑 collect 406 incoming，归档 429→335、未分类 118→0，
  96 篇域外噪声（LLM Agent/机器人学等，hf_daily 占 53）出库；泛词域内可计数，
  「End-to-End Learning vs. Modular Architectures」归位 e2e-vla

### P3 · 知识库 + 周报（已完成）
- [x] **精读分诊（提前交付）**：`src/triage.py` 按 `config/reading_profile.json` 兴趣画像算 relevance（兴趣命中 60% + frontier 30% + 可复现性 10%），collect 落库；`src/generate/queue.py` 生成 `content/papers/queue.md` 精读队列（按方向分组、状态流转、锚点重写保护人工区）
- [x] `generate/knowledge.py`：每主题生成 `content/topics/<id>.md` 骨架（主题脉象 + 按前沿分前 24 条目索引 + 人工导读区）；每篇 frontier ≥ 60 论文生成 `content/papers/arXiv_<id>.md` 卡片（摘要/链接/标签/信号 + 空白笔记区），**已存在即跳过**——卡片是快照不随分数回写，人工笔记天然安全
- [x] `generate/digest.py`：published_at（UTC）落在当前 ISO 周的条目 → `content/digests/YYYY-Wnn.md`（论文取前沿分前 12 + 行业条目 news/dataset；锚点内生成区可重建，「编者按」人工区不碰；旧周文件不回写。周界用发布时间——collected_at 会被幂等合并刷新，不能当周界）
- 备注：周报 md 只写当周——某周没跑流水线该周文件即缺位（站点周报页不受影响，直接从数据渲染）；CI 每周二/五定时跑即无此问题
- [x] 锚点机制抽到 `generate/anchor.py`，queue / topics / digest 共用（生成区整段重建、锚点独占一行防误配、缺锚点追加不覆盖）
- [x] 验收通过：generate 产出 4 主题页 + 50 张卡片 + 本周周报（frontier ≥ 60 阈值取自 sources.json → knowledge）；导读/笔记/编者按手工内容再跑流水线仍在；卡片二连跑 +0 new / 50 skipped；queue.md 收敛后字节级不变
- [x] 行业条目：曾因库内无 news/dataset 为空，HN/RSS 源（P4 补齐）接入后本周已有 11 条域内信号进周报

### P4 · 整站 + 自动化（已完成）
- [x] 整站五页型 32 页：首页（雷达 Hero + 脉冲指标 + 本周前沿精选）、论文看板（P2 沿用，导航接通）、
  主题页（每主题脉象 + 前 5）、周报索引 + 每周一页（与 content/digests/ 同口径）、行业页
  （行业动态 21 条 + 行业相关论文 27 篇）；根路径由跳转页换成真首页
- [x] 视觉按 `DESIGN.md`：纸面色 + 传感器青 + Hero 雷达扫描（conic-gradient，prefers-reduced-motion
  降级）+ 热度条；除看板筛选 JS 外零依赖，≤768px 单列实测
- [x] GitHub Actions：`.github/workflows/collect.yml` 每周二 / 周五（UTC 03:00）`collect + generate`，
  无变更不提交，workflow_dispatch 可手动触发
- [x] 共享口径：周分组（`digest.week_selection`）与主题统计（`knowledge.topic_stats`）由
  content/ Markdown 与站点页共用，两处同源同算
- [x] 验收通过：collect 七源全绿（RSS 3/3 feed，Waymo 修正生效；news 70 条入库）；整站 serve
  截图目检（首页/看板/主题/周报/行业 + 移动端 390px）；主题页 grid 溢出修复（`min-width:0`）
- [ ] （可选，未做）RSS 源扩容、PDF 摘要、语义检索

### P4 之后 · 下一步（2026-10-03 定）

先**真实使用一轮**再挑开发项：CI 定时任务首跑（2026-10-06 周二 UTC 03:00）观察自动采集
回写是否符合设计；人工精读 1–2 篇走完整工作流，用真实摩擦决定投资方向。

可选项按触发条件排队，不预先开发：

| 候选 | 触发条件 | 优先级 |
|------|----------|--------|
| 站点托管（GitHub Pages / 部署 workflow） | 想让看板在线可看——唯一「做完立刻每天能用」的 | 先做 |
| 语义检索 | 库到数千条、或确实「看过却找不到」 | 等 |
| RSS 源扩容 | 现有三源行业信号不够 | 等 |
| PDF 摘要 / 全文解析 | 精读时想检索 PDF 内容 | 等 |
| paper-analyzer 联动自动化 | 精读频次上来（每周多篇） | 等 |

多机器开发（假期后换机器）：换机流程见 `USAGE.md` §11 换机器 checklist。

## 4. 命令面（目标形态）

```bash
python -m src.pipeline collect    # 只采集归档
python -m src.pipeline generate   # 只从 data 生成知识库/看板/周报
python -m src.pipeline            # collect + generate
python -m src.pipeline fetch arxiv:<id>   # 下载单篇 PDF → content/papers/arXiv_<id>.pdf（幂等）
python -m src.serve               # 预览 site/
```

## 5. 后续怎么加东西

| 想加 | 改哪 |
|------|------|
| 新主题/新关键词 | `config/topics.json`（匹配自动覆盖单复数变体 -s/-es/y→ies，无需写入复数；动名词等派生形态才需要单独加；泛词进 `weak_keywords`，与强词或领域闸 `domain_keywords` 共现才计数，闸同时控归档准入；主题色加 `color` 字段） |
| 新情报源 | `src/collectors/` 加一个函数 + `config/sources.json` |
| 新页面 | `src/generate/` 加一个渲染函数，只读 `Record` |
| 调精读分诊（方向/关键词/阈值/跳过） | `config/reading_profile.json` |
| 深读/综述 | 直接写 `content/**`，流水线不碰 |
| 评分调权 | `config/sources.json` → `scoring` |

**原则**：采集归采集、生成归生成、人工归人工；流水线永远不覆盖 `content/` 里非生成区的人工文件。

## 6. 风险与边界

- arXiv/HN/RSS 均为外网，离线时 `collect` 应告警退出而不是崩溃
- 不做政策法规跟踪（本期范围外）
- 不做登录墙/付费墙全文抓取，只用公开摘要与链接
- 全自动 ≠ 看板内容有观点——观点位由人工持有：`queue.md` 的「我的精读顺序」、`content/topics/` 的导读，生成器只在锚点/骨架内工作，永不覆盖
