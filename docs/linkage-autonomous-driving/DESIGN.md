# Aurora × autonomous_driving 联动设计（草案）

> 状态：**已实施**（2026-12-28，P0–P4 按本设计落地）｜配套计划见 [PLAN.md](./PLAN.md)
> 范围：`D:/UGit/aurora-autonomy`（下称 aurora）与 `D:/UGit/MOT/autonomous_driving`（下称 ad）之间的联动。
> 本设计只描述架构与契约，不包含实施代码；实施按 PLAN.md 分阶段推进。

## 1. 背景与目标

### 1.1 两个仓的现状分工

| 仓 | 角色 | 已有能力 |
|---|---|---|
| aurora | 自动驾驶前沿观测站（自动采集） | 7 源采集 → `data/records.jsonl` → 打标 / frontier 评分 / relevance 分诊 → `content/papers/queue.md` 精读队列 → `fetch` PDF → paper-analyzer 精读产物（`content/papers/arXiv_<id>/`）→ 知识卡 / 周报 / 整站 |
| ad | 自动驾驶系统学习库（雷达为主） | `perception/radar/theory/`（原理 SSOT，十域）、`practice/`、`resources/papers/<类目>/<句柄>/` 精读工作区（英文底稿 + 中译 + 分析 + 验证脚本）、`daily_task/YYYY-MM/` 日期序学习材料；四重文档门禁 |

两仓目前**没有任何互相引用**（ad 内 grep `aurora` 零命中）。

### 1.2 已确认的痛点（实测快照 2026-12-28）

1. **信息断流**：aurora 命中 `quick_filters.radar` 的 paper 有 84 篇（其中 arXiv 前缀 75 篇；按旧口径要求 relevance ≥ 60 只剩 11 篇、再叠 120 天窗口只剩 7 条），ad 的雷达学习库看不到这份进料。
2. **画像泛化**：aurora 的 `config/reading_profile.json` → `radar-fusion` 兴趣只列了 `4d radar / radar / millimeter wave / sensor fusion / ...` 等泛词，和 ad 的十域理论体系颗粒度不匹配，分诊精度不足。
3. **重复与缺口并存**：
   - 重复：BEVFormer `arxiv:2203.17270` 同时在 aurora（`content/papers/arXiv_2203.17270.md`）和 ad（`perception/radar/resources/papers/fusion/bevformer-2022/`）各有一份。
   - 缺口：ad `fusion/README.md` 列的 10 篇中，9 篇不在 aurora 记录里（如 2306.04242、2412.12799、2205.13790）。
   - 两套精读工作区布局不同：aurora `arXiv_<id>/` vs ad `<类目>/<kebab-case句柄>/`。

### 1.3 目标

- **信息流**：aurora 发现并分诊出的雷达相关前沿论文，能以只读产物流向 ad，变成一份「待读候选池」。
- **画像流**：ad 的雷达理论域体系能反哺 aurora 的分诊关键词，使队列更贴学习主线。
- **资产归属**：同一篇雷达学习域论文的精读工作区只存一处，消除双份精读。

### 1.4 非目标

- 不引入双向写入、不做两仓自动同步的 GitHub Action 互相触发。
- 不让 aurora 自动生成 ad 的文献地图 / 库存账（`papers.md`、`resources_summary.md`、各目录 README）。
- 不自动解析 ad 的 freeform 文档来生成画像或学习进度。
- 不改变两仓现有的采集节奏、站点形态与文档门禁。

## 2. 设计原则

1. **单向、无环**：依赖方向固定为 aurora（公开产物）→ ad（消费）；ad 的理论词表 → 人工 → aurora 配置。任何自动流程不得形成回边。
2. **各仓自治**：筛选/归属规则各自留在本仓。aurora 只管自己数据模型内的筛选，学习域边界规则归 ad（写在消费脚本里）。
3. **公开产物做接口**：aurora 只产出自己仓内的文件；`site/` 经 GitHub Pages 发布后自然成为跨机可用的只读 feed，ad 不需要知道 aurora 的本地路径。
4. **不造第二真相**：ad 的 `papers.md` / `resources_summary.md` / README 是人工维护的 SSOT 账本，联动产物只能是明确标注的候选池/inbox。
5. **确定性、幂等**：生成产物以数据水位（`max(collected_at)`）作时间锚点，不用运行时刻；重跑字节一致，避免无意义 diff。`rescore` 同理：重算 `frontier_score` 时把 `now` 锚定到 `data_anchor`，不取 wall clock（见 §4.4）。
6. **最小实现**：复用已有配置与工具（`quick_filters.radar`、`quick_filter_min_relevance.radar`、`matching_keywords`、`data_anchor`），不新增平行配置体系或抽象层。

## 3. 总体架构

```mermaid
flowchart LR
  subgraph aurora[aurora-autonomy]
    SRC[7 源采集] --> REC[(data/records.jsonl)]
    REC --> CLASSIFY[打标 / frontier / relevance]
    CLASSIFY --> QUEUE[content/papers/queue.md]
    CLASSIFY --> SITE[site/ 整站]
    CLASSIFY --> FEED[site/feeds/radar.json<br/>只读公开产物]
  end
  subgraph ad[autonomous_driving]
    THEORY[perception/radar/theory/<br/>十域原理 SSOT] -. 人工对齐（低频） .-> PROFILE
    PROFILE[aurora config/reading_profile.json<br/>radar-fusion 关键词]
    PAPERS[perception/radar/resources/papers/<br/>精读工作区 SSOT + README 表（arXiv id）]
    SYNC[scripts/sync_radar_feed.py] --> INBOX[reports/radar_frontier_inbox.md<br/>候选池（不入库，按需重建）]
    PAPERS -. 扫 README 提取已有 arXiv id .-> SYNC
  end
  FEED -->|GitHub Pages URL 或本地路径| SYNC
```

三条线与三个切口的对应：

| 线 | 对应原切口 | 归属 | 机制 | 频率 |
|---|---|---|---|---|
| 资产归属与身份 | 3 | 规则拍板 + 约定 | arXiv id 为唯一键；雷达学习域论文精读 SSOT 在 ad 的 `papers/` 工作区；aurora 只做发现、队列与非雷达知识卡 | 一次定规则 |
| 画像对齐 | 2 | aurora 的 `config/reading_profile.json` | 用 ad `theory/README.md` 十域细化 `radar-fusion` 关键词；**手工对齐，不自动解析** | 低频人工 |
| 信息流 | 1 | aurora 生产 → ad 消费 | 新增只读 JSON feed + 消费脚本 → 本地 inbox，不写回任何索引 | 每周 / 按需 |

## 4. 三条线详细设计

### 4.1 资产归属与身份（切口 3）

#### 4.1.1 唯一键

- 跨仓统一用 **arXiv id**（`arxiv:<id>`，与 aurora canonical id 一致；ad README 正文里已有 `arXiv:xxxx.xxxxx` 文本）。
- v1 的 feed 只收 `arxiv:` 前缀的 paper；非 arXiv id（如 `pi:...`）不进入联动链路。

#### 4.1.2 归属矩阵（建议拍板）

| 内容 | SSOT 位置 | 另一侧的角色 |
|---|---|---|
| 雷达学习域论文的精读工作区（底稿 / 中译 / 分析 / 验证脚本） | ad：`perception/radar/resources/papers/<类目>/<句柄>/` | aurora 不重复做深度精读；`content/papers/arXiv_<id>/` 若已有仅作历史保留，不再新增 |
| 发现 / 采集 / 评分 / 分诊队列 | aurora：`data/records.jsonl`、`content/papers/queue.md`、`site/` | ad 消费 feed 得到候选池 |
| 非雷达主题（e2e-vla、industry 等）的知识卡与精读 | aurora：`content/papers/`、`content/topics/` | ad 不涉及 |
| 雷达原理与理论文档 | ad：`perception/radar/theory/` | aurora 不建对应物 |
| 文献地图 / 库存账 | ad：`perception/radar/resources/papers.md`、`resources_summary.md`、各 README | aurora / 脚本**不写** |

> 注：ad 的 `fusion/`、`end_to_end/` 等目录已经收录部分与雷达相邻的论文（如 BEVFormer、UniAD），因此「雷达学习域」边界需要爸爸确认（见 §7 待决问题 1），消费脚本的 scope 过滤按边界执行。

#### 4.1.3 映射机制（派生，不建手工清单）

- 「某篇论文是否已在学习库」由消费脚本**扫描** `perception/radar/resources/papers/**/README.md`，用放宽的正则 `arXiv[:\s.]\s*(\d{4}\.\d{4,5})` 抽取已有 id（覆盖 `arXiv:2203.17270`、`arXiv:2509.03686v2`、`arXiv 2207.06156`、DOI `10.48550/arXiv.xxx` 等形态；实测严格冒号式只抽到 53 个 id，放宽后 62 个）。
- **不做模糊标题匹配、不静默跳过**：README 中无法抽出 arXiv id 的**表格条目行**（排除「无 arXiv」「arXiv 2017」这类说明性文字），脚本在输出的未匹配清单里列出「无法自动比对的条目」，由人决定是否补标注；绝不因此误判为"未读"或"已读"。清单按条目行粒度输出，避免把几十行说明文字当成缺 id 条目。
- 若后续发现缺 id 的行多到影响去重，再单独把「补 arXiv id」作为文档修订项（属于 ad 的文档治理，不进本设计的自动链路）。
- 历史重复（BEVFormer 等）：v1 不搬动任何已有文件，只把归属规则写进文档；是否清理 aurora 侧的重复卡片/队列条目见 §7 待决问题 3。

### 4.2 画像对齐（切口 2）

**做法**：以 `D:/UGit/MOT/autonomous_driving/perception/radar/theory/README.md` 的十域为来源，人工修订 aurora `config/reading_profile.json` 的 `radar-fusion` 兴趣关键词，使其覆盖雷达算法主线，而不是只靠 `radar` 泛词。

候选词表（**待审核**，最终以 P0 盘点结果校准）：

| theory 域 | 候选关键词（title/abstract 词干，`matching_keywords` 已支持单复数变体） |
|---|---|
| `signal_processing/` | `cfar`, `clutter suppression`, `mti`, `range-doppler`, `doppler`, `fmcw`, `waveform`, `rcs`, `angular resolution` |
| `mimo/` | `angle estimation`, `direction of arrival`, `doa`, `music`, `esprit`, `beamforming`, `mimo radar` |
| `target_tracking/` | `target tracking`, `track initiation`, `track management`, `data association`, `jpda`, `gnn association`, `mht`, `rfs`, `phd filter`, `cphd`, `lmb`, `pmbm`, `extended object tracking`, `imm`, `kalman filter`, `occupancy grid`, `dbscan` |
| `multi_radar_fusion/` | `multi-radar`, `multi radar`, `radar fusion`, `sensor fusion`, `radar-camera`, `camera-radar`, `time synchronization`, `space alignment`, `extrinsic calibration`, `calibration` |
| `static_obstacle/` | `static obstacle`, `stationary detection`, `free space`, `guardrail`, `road boundary`, `ego motion`, `clutter map` |
| `clutter_model/` / `multipath_model/` | `clutter model`, `multipath`, `ghost detection` |
| `system_management/` | `sensor degradation`, `fault detection`, `online calibration` |
| `deep_learning/` | `radar deep learning`, `radar detection network`, `radar point cloud` |

约束：
- **手工对齐**（在 `reading_profile.json` 的 `_comment` 里注明词表来源与对齐日期），不写自动解析 theory 文档的同步器；学习进度没有结构化字段，不硬抽。
- 词表变化会改变 relevance（命中强度 / 4 封顶），进而改变队列数量与排序，因此配套新增 **`rescore` 子命令**（见 4.4），离线全量重算，不联网。
- 现有 `quick_filters.radar`（`config/topics.json`）和 `quick_filter_min_relevance.radar`（60）保持不动，继续作为「雷达快速筛选豁免」；画像对齐只增强 `radar-fusion` 兴趣的命中质量。
- **词表风险约束**：`music` 这类普通英文词不得裸列（收窄为 `music algorithm` / `music spectrum` 等短语）；`kalman filter` / `occupancy grid` / `dbscan` / `beamforming` / `calibration` / `clutter` 等跨域泛词要么删除、要么限定为与 radar 共现的专有短语，避免 `radar-fusion` 词数暴涨后在 `relevance_record()` 的「取命中数最多的兴趣」竞争中抢走 `occupancy-bev` / `e2e-world-model` 的论文。
- **校准验收**：P1 重算后除看队列变化外，还须统计「`read_domain` 不是 `radar-fusion` 的论文中被改成 `radar-fusion` 的数量」及总 `read_domain` 迁移分布，确认没有大面积误抢。

### 4.3 信息流（切口 1）

#### 4.3.1 生产端：aurora → `site/feeds/radar.json`

新增生成模块 `src/generate/radar_feed.py`，在 `pipeline.generate()` 中调用（与 `render_site` 并列）；`site/` 经 `pages.yml` 整目录发布，因此 JSON 自动获得公开 URL：`https://hello-wangjj.github.io/aurora-autonomy/feeds/radar.json`。

**筛选规则**（复用现有配置，不新造词表）：

1. `type == "paper"` 且 `id` 以 `arxiv:` 开头；
2. `title + abstract` 命中 `config/topics.json` → `quick_filters` 中 `id == "radar"` 的关键词（`classify.matching_keywords`），命中词记为 `quick_hits`；
3. `title + abstract` 命中 `reading_profile.json` 中 `radar-fusion` 兴趣的关键词数 `>= MIN_RADAR_HITS`（初值 2），命中词记为 `read_hits`（在 feed 模块内直接算，**不依赖** `meta.read_domain` / `meta.relevance` 的 60 分门槛）；
4. `published_at` 落在 `[anchor - (WINDOW_DAYS - 1), anchor]`（含锚点日共 120 天，即代码 `start = anchor - timedelta(days=WINDOW_DAYS - 1)`），其中 `anchor = data_anchor(records)`（全部记录 `collected_at` 的最大日期，与周报同口径）；`published_at` 缺失、不可解析或晚于锚点日的排除；
5. 排序 `(-relevance, -published_at, id)`（`relevance` 取 `meta.relevance`，仅用于排序与展示），截断 `MAX_ITEMS`。

**为什么不用 `relevance >= 60` 当入选门槛**：`relevance = 0.6×(命中数/4) + 0.3×(frontier/100) + 0.1×复现性`，单命中一个 `radar` 的理论上限仅 ~55 分，会漏掉大量雷达主线论文（实测当前数据：radar quick-filter 命中的 75 篇 arXiv paper 里 relevance ≥ 60 仅 11 篇、120 天内仅 7 条，且只有 3 条 `read_domain=radar-fusion`）。按规则 2+3（`MIN_RADAR_HITS=2`）+ 120 天窗口：扩词表前约 43 条；词表对齐后漏斗 `1741 → 75 → 62 → 55`，按 `MAX_ITEMS=50` 截断。量级合理。

`WINDOW_DAYS`、`MAX_ITEMS`、`MIN_RADAR_HITS` 先作为模块常量（建议初值 120 天 / 50 条 / 2）；出现真实调参需求再进配置。

**输出与确定性**：
- 路径：`<site>/feeds/radar.json`（测试用临时 site 目录；原子写 tmp + replace）。
- JSON 不含运行时刻字段，时间锚点用 `anchor`；同一份 `records.jsonl` 重跑字节一致。
- 无记录（`data_anchor` 为 `None`）时跳过写入并 log，行为与 `render_digest` 的空库处理一致。

**字段（schema v1）**：

```json
{
  "schema": 1,
  "anchor": "2026-12-25",
  "count": 1,
  "items": [
    {
      "id": "arxiv:2612.40339",
      "title": "...",
      "published_at": "2026-12-20",
      "url": "https://arxiv.org/abs/2612.40339",
      "pdf_url": "https://arxiv.org/pdf/2612.40339",
      "topics": ["perception-fusion"],
      "relevance": 76.2,
      "frontier_score": 58.0,
      "quick_hits": ["radar"],
      "read_hits": ["4d radar", "radar-camera"],
      "github_url": null,
      "venue": null
    }
  ]
}
```

- `quick_hits`：命中 `quick_filters.radar` 的词（证明它为什么进 feed，供消费端 scope 过滤复用）；`read_hits`：命中 `radar-fusion` 兴趣的词（feed 模块直接算，不是 `meta.read_hits` 的 best-interest 结果）。
- 不塞 abstract 全文（消费端只展示标题/分数/命中词），feed 保持小而稳。
- `schema` 为整数；**只做加法**（新增可选字段不升版本），删字段/改语义才升 `schema`。

#### 4.3.2 消费端：ad `scripts/sync_radar_feed.py`

- 位置：`D:/UGit/MOT/autonomous_driving/scripts/sync_radar_feed.py`；仅用标准库（`json` / `urllib.request` / `re` / `argparse` / `pathlib`）。
- 入口：`uv run python scripts/sync_radar_feed.py --feed <本地路径或 URL> [--out <路径>]`
  - `--feed` 支持本地文件路径与 `https://.../feeds/radar.json` URL；默认建议指向 Pages URL（多机可用），离线调试传本地路径。
- 处理流程：
  1. 读取并校验 feed（`schema == 1`、`items` 为 list；失败明确报错、非零退出，不静默写空）；
  2. **学习域 scope 过滤**：脚本顶部一份关键词表（由爸爸确认的边界，默认雷达核心 + radar-camera 融合；纯视觉 BEV 等按边界决定），对 `title + quick_hits` 做匹配（**不能只匹配 title**：feed 按 title+abstract 筛出，摘要才提 radar 的候选会被 title-only 静默丢掉；`quick_hits` 是生产端给出的命中证据）；
  3. **去重**：扫描 `perception/radar/resources/papers/**/README.md`，正则 `arXiv[:\s.]\s*(\d{4}\.\d{4,5})` 提取已有 arXiv id；命中者标为「已在库」并跳过，缺 id 的表格条目行列入「无法自动比对」；
  4. 输出 inbox：新候选列表（标题、日期、命中词 `quick_hits`/`read_hits`、relevance、arXiv 链接、PDF 链接）+ 已在库跳过计数 + 未匹配清单。输出前 `out.parent.mkdir(parents=True, exist_ok=True)`（`reports/` 目录当前不存在）。
- **输出落点建议**：`reports/radar_frontier_inbox.md`（ad 已 `.gitignore` 该目录，属「给自己看的过程稿」）。每次运行整文件重建，不产生入库 diff、不触发四重门禁、不形成第二份账本。
  - 文件头固定声明：`> 自动生成的候选池，非 SSOT；精读请到 perception/radar/resources/papers/ 建工作区并按 README 约定登记`。
- 严禁：不修改 `papers.md` / `resources_summary.md` / 任何目录 README / `queue.md`；不自动创建精读工作区。

### 4.4 `rescore` 子命令（服务于画像对齐）

- 现状：relevance 只在 `collect` 时全量重算（需联网采集）；只改 `reading_profile.json` 无法离线生效。
- 新增：`python -m src.pipeline rescore` → 读 `data/records.jsonl` → `apply_classification` → `apply_scores(records, now=<anchor>)` → `apply_relevance` → `save_records`，不联网，不增删记录。
- **时间锚定**：`src/score.py` 的 `apply_scores()` 现在内部取 `datetime.now()` 重算 `frontier_score`（10 天半衰期），直接复用会让 `rescore` 随运行时刻漂移（隔一小时 diff 就可能变，也污染「换词表效果」的归因）。`score_record(record, now=None)` 已有可选 `now` 参数（缺省取 `datetime.now()`）；只需给 `apply_scores(records, now=None)` 增加可选 `now` 参数并透传给 `score_record`（collect 调用不传，行为不变），`rescore` 传 `data_anchor(records)` 对应的 UTC 时刻（如 `anchor` 日 23:59:59 UTC），使重算跨时间字节一致。
- 语义与 collect 的重算链一致（仅不重做域闸与新闻去重，不增删记录）；`generate` 仍需另跑（或文档提示 `rescore` 后跑 `generate` 看 queue/site 变化）。
- 范围边界：只加这一个子命令，不重构 pipeline 其他部分。

## 5. 接口契约与失败模式

| 环节 | 契约 | 失败行为 |
|---|---|---|
| feed 生产 | `site/feeds/radar.json` 存在且通过 schema v1 | `generate` 无记录时不写文件；写入用原子替换；测试覆盖 schema/幂等/排序 |
| feed 消费 | `--feed` 指向有效 schema v1 JSON | URL/文件不可达、JSON 损坏、schema 不符 → 打印原因、退出码非零、不写 inbox（避免坏数据覆盖好的候选池） |
| 去重扫描 | 只读 `perception/radar/resources/papers/**/README.md`，正则 `arXiv[:\s.]\s*(\d{4}\.\d{4,5})` | README 目录缺失 → 报错退出；缺 arXiv id 的表格条目行进未匹配清单，不静默 |
| 跨仓写入 | 无。aurora 不写 ad，ad 不写 aurora | — |

## 6. 影响面清单（供审核）

### aurora

| 文件 | 变更 |
|---|---|
| `config/reading_profile.json` | 修订 `radar-fusion` 关键词 + `_comment` 注明词表来源 |
| `src/pipeline.py` | 新增 `rescore` 子命令；`generate()` 调 `render_radar_feed` |
| `src/score.py` | `apply_scores` 增加可选 `now` 参数并透传 `score_record`（`score_record` 已有 `now`；供 `rescore` 锚定数据水位，collect 默认行为不变） |
| `src/generate/radar_feed.py`（新） | feed 生成模块（筛选/排序/JSON/原子写） |
| `tests/test_smoke.py` | 新增 feed 生成/筛选/幂等/空库测试；rescore 相关测试（如适用） |
| `README.md` / `USAGE.md` / `DESIGN.md` | 补 `rescore` 命令与 feed 产物说明、雷达域 SSOT 指引（文档同步，实施阶段做） |

### autonomous_driving

| 文件 | 变更 |
|---|---|
| `scripts/sync_radar_feed.py`（新） | feed 消费脚本（scope 过滤 / 去重 / inbox 输出） |
| `reports/radar_frontier_inbox.md`（生成，不入库） | 运行产物，不提交 |
| 文档（实施阶段可选） | 在 radar 资源索引/README 写跨仓全路径文本引用（按 ad 规则不写相对链接）+ 运行方式说明；动 `.md` 须跑四重门禁 |

### 不改动 / 明确排除

- 两仓的采集源、评分公式、站点页面结构、队列锚点机制、`paper-analyzer` 工作流。
- ad 的 `papers.md` / `resources_summary.md` / 各目录 README / `daily_task/`。
- aurora 的 GitHub Actions 工作流（feed 随 `generate` 一起产出、随已知 `git add -A` 提交；若 P2 发现需要显式更新 pages 触发路径，`site/**` 已覆盖）。

## 7. 待审核 / 待拍板问题

| # | 问题 | 推荐默认 | 备选 |
|---|---|---|---|
| 1 | **雷达学习域边界**：消费脚本 scope 收哪些论文？ | 雷达为核心：radar / mmwave / 4D radar / 雷达信号处理 / 跟踪 / 多雷达融合 / 标定 + radar-camera 融合；纯视觉 BEV 不收 | 也纳入纯视觉 BEV / 相机融合（与 ad `fusion/` 现有目录保持一致） |
| 2 | **inbox 落点**：是否入库？ | `reports/radar_frontier_inbox.md`（忽略、按需重建、零 diff） | tracked + 锚点生成的正式 md（需过门禁、每周有 diff） |
| 3 | **SSOT 确认**：雷达学习域论文的精读产物是否以 ad `papers/` 工作区为准？aurora 既有重复（如 BEVFormer）怎么处理？ | 以 ad 为准；aurora 既有卡片保留为发现记录、不再新增同篇深度精读；历史重复不搬文件 | 清理 aurora 侧重复卡片/队列条目（需要额外迁移动作） |
| 4 | **feed 参数**：窗口、条数、radar-fusion 命中数门槛 | 120 天 / 50 条 / `MIN_RADAR_HITS=2`（模块常量；不设 relevance 60 硬门槛） | 改为配置项 / 其他数值 |

## 8. 未选方案备忘

- **aurora 直接写 ad 文件**：CI 只有 aurora checkout（无兄弟仓），跨仓写入还会反向耦合并绕过 ad 门禁 → 不选。
- **自动解析 theory 文档同步画像**：文档非机器可读 schema、解析脆，且制造跨仓运行依赖 → 只做人工对齐。
- **建一份手工「arXiv id ↔ 工作区」映射清单**：第三处真相、需要人工维护 → 改为扫描 README 派生。
- **把 inbox 并进文献地图 / 自动登记推荐**：破坏人工 SSOT 账本（两处真相）且门禁/命名/归属判断复杂 → inbox 只做候选池。
