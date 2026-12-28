# Aurora × autonomous_driving 联动推进计划（草案）

> 状态：**已实施并验收**（2026-12-28）｜设计依据见 [DESIGN.md](./DESIGN.md)
> 节奏：P0 只读盘点 → P1 画像对齐 → P2 生产 feed → P3 消费 inbox → P4 文档收尾。每阶段独立可验收，不通过不进入下一阶段。

## 阶段总览

```mermaid
flowchart LR
  P0[P0 盘点<br/>只读对账] --> P1[P1 画像对齐<br/>+ rescore 子命令]
  P0 --> P2[P2 生产 feed<br/>radar_feed.py]
  P1 --> P3[P3 消费 inbox<br/>sync_radar_feed.py]
  P2 --> P3
  P3 --> P4[P4 文档收尾<br/>两边互链与规则说明]
```

| 阶段 | 目标 | 主仓 | 预计规模 | 依赖 | 可回滚 |
|---|---|---|---|---|---|
| P0 | 拿到可复现的重叠/缺口/词表质量对账 | 无代码改动（只读） | 一次性分析，~30 分钟 | 无 | 无改动 |
| P1 | 画像对齐 + 离线重算能力 | aurora | 配置 + 1 子命令 + `score.py` 可选 `now` 参数 + 测试 | P0 结果参考 | `git restore` 配置与代码 + 重算重建 |
| P2 | 产出稳定只读 feed | aurora | 1 模块 + 调用 + 测试 | 无（可与 P1 并行） | 删模块/撤回调用 |
| P3 | 消费 feed 出候选池 | ad | 1 脚本 | P0 边界、P1/P2 | 删脚本，inbox 在忽略目录 |
| P4 | 治理与文档互链 | 两仓文档 | 纯文档 | P1–P3 | 文档回滚 |

---

## P0 盘点（只读对账，先做）

**目的**：用真实数据校准后面三步——确认重叠/缺口规模、雷达关键词命中质量、ad README 缺 arXiv id 的行数；不改任何仓库文件。

**任务**：

1. 从 ad `perception/radar/resources/papers/**/README.md` 用放宽正则 `arXiv[:\s.]\s*(\d{4}\.\d{4,5})` 抽取（规范化成 `arxiv:<id>`，见 DESIGN §4.1.3），并记录所在工作区目录；同时列出**没有 arXiv id 的表格条目行**。
2. 与 aurora `data/records.jsonl` 做集合运算：
   - 交集（两边都有，如 BEVFormer）；
   - ad 有而 aurora 无（如 fusion 的 2306.04242 等缺口）；
   - aurora radar 候选（`quick_filters.radar` 命中 ∧ `radar-fusion` 命中词数 ≥ 2 ∧ 近 120 天，即 DESIGN §4.3.1 新口径）里不在 ad 的（即未来 feed 的首批候选）。
3. 抽 10–20 条 aurora radar 候选看标题/命中词，评估「雷达核心 / radar-camera / 纯视觉」的分类，供待决问题 1（scope 边界）定稿。
4. 按 DESIGN §4.3.1 新口径（`quick_filters.radar` 命中 ∧ `radar-fusion` 命中词数 ≥ 2 ∧ 近 120 天）预演 feed 漏斗：记录各步剩余条数与 `read_domain` 构成（参考快照：75 篇 arXiv radar paper → 命中数 ≥2 且 120 天内约 43 条；旧口径 relevance ≥60 仅 7 条，确认不用 60 分门槛）。
5. 输出报告到 ad `reports/aurora-radar-reconciliation.md`（该目录已 gitignore）或直接贴给爸爸；报告附可复现命令。

**改动文件**：无（分析脚本可放临时/一次性，不入库）。

**验收**：

- 报告给出四组数字：README arXiv id 总数、与 aurora 交集数、ad→aurora 缺口数、aurora radar 候选不在 ad 数；每组数字能用同一条命令复现（不写死数字；参考快照：放宽正则后 ad 62 个 id、冒号式 53 个，aurora 交集 3）。
- 附「README 缺 arXiv id 的表格条目行」清单（按条目行粒度，排除「无 arXiv」类说明文字）。
- `git status` 两仓无新增改动（报告在忽略目录；aurora 的 `docs/linkage-autonomous-driving/` 为未跟踪草稿，验收时忽略该路径或先提交）。

---

## P1 画像对齐 + `rescore` 子命令

**目的**：让 aurora 的 relevance 分诊贴合 radar 十域学习主线，并能离线全量重算验证效果。

**任务**：

1. **配置**：修订 `D:/UGit/aurora-autonomy/config/reading_profile.json` 的 `radar-fusion` 关键词（候选表见 DESIGN §4.2，按 P0 抽样校准）；遵守 §4.2 词表风险约束：`music` 不得裸列（收窄为 `music algorithm` / `music spectrum` 类短语），`kalman filter` / `occupancy grid` / `dbscan` / `beamforming` / `calibration` / `clutter` 等跨域泛词要么删除、要么限定为雷达专有短语，避免抢占其他兴趣的论文。`_comment` 写明「雷达词表来源：D:/UGit/MOT/autonomous_driving/perception/radar/theory/README.md，人工对齐 2026-12-28」。`quick_filters.radar` 与 `quick_filter_min_relevance.radar` 不动。
2. **`rescore` 子命令**：
   - `src/score.py`：`score_record(record, now=None)` 已有可选 `now`（缺省取 `datetime.now(timezone.utc)`）；给 `apply_scores(records, now=None)` 增加可选 `now` 并透传给 `score_record`（collect 不传，行为不变），使 `rescore` 能把时间锚定到 `data_anchor(records)` 对应的 UTC 时刻（如 anchor 日 23:59:59 UTC），避免 `frontier_score` 随运行时刻漂移。
   - `src/pipeline.py` 新增 `rescore()`：`load_records()` → `apply_classification` → `apply_scores(records, now=<anchor>)` → `apply_relevance` → `save_records`（不联网、不增删记录）；CLI `choices` 增加 `rescore` 与帮助文字。
   - 行为与 collect 的重算链一致；不重构其他部分。
3. **测试**（`tests/test_smoke.py`）：补覆盖 `rescore` 语义（或直接测相关函数：修改 profile 后 relevance 重算 → 写回记录，幂等；同一 records 用不同 `now` 传入 `apply_scores` 结果可复现/可锁定时锚点）。注意 `lru_cache`（`load_reading_profile`）在测试中需清缓存或独立进程验证。
4. **执行与审阅**：跑 `rescore` → `generate`，检查：
   - `data/records.jsonl` 中 relevance 变化分布（多少篇升/降，radar 候选队列数量变化）；
   - `read_domain` 迁移矩阵：非 `radar-fusion` 论文被改成 `radar-fusion` 的数量（应小，否则收紧词表）；
   - `content/papers/queue.md` 雷达分组变化是否合理；
   - 若队列/知识卡/站点 diff 异常大，回退词表或调阈值后重算。
5. 文档：`README.md` / `USAGE.md` 补一条 `rescore` 用法（其余文档待 P4 统一）。

**改动文件**：aurora `config/reading_profile.json`、`src/score.py`、`src/pipeline.py`、`tests/test_smoke.py`、`README.md` / `USAGE.md`。

**验收**：

- `python -m unittest discover -s tests -v` 全绿。
- `python -m src.pipeline rescore` 连跑两次（可隔开时间），第二次 `data/records.jsonl` 无 diff（数据水位锚定，跨时间幂等）。
- `python -m src.pipeline generate` 后核对 queue 中 radar 条目与 relevance 变化，人工确认合理。

**回滚**：`git restore config/reading_profile.json src/score.py src/pipeline.py ...`；`data/records.jsonl` / queue / site 由新的 `rescore` + `generate` 重建（若需严格回到旧值，`git restore data/records.jsonl` 后重跑 `generate`）。

---

## P2 生产 feed（aurora）

**目的**：把 aurora 的 radar 候选稳定投影为只读 JSON，供 ad 消费。

**任务**：

1. 新建 `D:/UGit/aurora-autonomy/src/generate/radar_feed.py`：
   - 复用 `classify.matching_keywords`（词表取 `config/topics.json` → `quick_filters[id=radar]`）、`reading_profile.json` 的 `radar-fusion` 关键词、`generate.digest.data_anchor`。
   - 筛选按 DESIGN §4.3.1：paper / arxiv id / radar quick-filter 命中 / `radar-fusion` 命中词数 ≥ `MIN_RADAR_HITS`(2) / `published_at` 在 anchor-120 天内 / 排序 `(-relevance, -published_at, id)` / 截断 50（**不以 relevance ≥ 60 作硬门槛**）。
   - 输出 `<site>/feeds/radar.json`，schema v1（含 `quick_hits`、`read_hits`）；原子写（tmp + `os.replace`）；不含运行时刻；空库跳过写入并返回 `None`。
2. `src/pipeline.py` → `generate()` 在 `render_site(...)` 后调用 `render_radar_feed(records, SITE_DIR)` 并 log 产出路径与条数。
3. 测试（`tests/test_smoke.py` 新增 `RadarFeedTest`）：
   - radar quick-filter 命中且 `radar-fusion` 命中数 ≥ 2 的 arxiv paper 入选；非 arxiv、非 paper、radar-fusion 命中不足、超窗口、缺 `published_at` 被排除；
   - `quick_hits` / `read_hits` 字段正确；排序与截断；`schema`/`anchor`/`count` 字段正确；
   - 同一 records 重跑字节一致（幂等）；空库不写文件。
4. 文档：`DESIGN.md` 数据流/产物说明补 feed 一行（可放 P4 统一改，至少 README/DESIGN 提及 `site/feeds/radar.json`）。

**改动文件**：`src/generate/radar_feed.py`（新）、`src/pipeline.py`、`tests/test_smoke.py`、相关文档。

**验收**：

- `python -m unittest discover -s tests -v` 全绿。
- `python -m src.pipeline generate` 后 `site/feeds/radar.json` 存在、JSON 合法、`count == len(items)`、条数非 0 且量级合理（P1 后按当前数据预期约 40+ 条）；人工抽查前 10 条的主题构成，确认没有大面积非雷达论文（若 `read_domain` 为非 radar-fusion 的比例过高，回到 P1 校准词表）；重跑 `generate` 后文件字节不变。
- `git diff --stat` 仅包含预期文件（feed JSON、文档、代码、测试）。

**回滚**：删除新模块与测试、撤回 `generate()` 调用。

---

## P3 消费 inbox（autonomous_driving）

**目的**：ad 侧按学习域 scope 过滤并去重，产出「雷达前沿候选池」，不碰任何人工账本。

**任务**：

1. 新建 `D:/UGit/MOT/autonomous_driving/scripts/sync_radar_feed.py`（标准库）：
   - CLI：`--feed <path-or-url>`（支持本地路径与 Pages URL）、`--out`（默认 `reports/radar_frontier_inbox.md`）。
   - 读 feed 并校验 `schema == 1`；异常非零退出且不写文件。
   - scope 关键词表（脚本顶部常量；按待决问题 1 拍板结果写入；先按 DESIGN §4.3.2 默认：雷达核心 + radar-camera 融合）。对 `title + quick_hits` 匹配（可复制**纯词干匹配**的最小逻辑；不 import aurora 代码；不能只匹配 title，否则摘要才提 radar 的候选会被静默丢掉）。
   - 扫描 `perception/radar/resources/papers/**/README.md`，正则 `arXiv[:\s.]\s*(\d{4}\.\d{4,5})` 提取已有 arXiv id；命中 → 「已在库」跳过；README 中无 arXiv id 的**表格条目行**（排除「无 arXiv」类说明）输出「未匹配清单」（仅列出，不猜）。
   - 生成 inbox md：标题、说明（非 SSOT / 自动生成）、新候选表（日期、论文、命中词 `quick_hits`/`read_hits`、relevance、链接）、已在库计数、未匹配清单；写前 `mkdir(parents=True, exist_ok=True)`。
2. 运行方式与结果确认（手动执行，不建 CI）：
   - 用 P2 产出的 `site/feeds/radar.json` 作 `--feed` 实跑；
   - 用已知样本核对：BEVFormer（`arxiv:2203.17270`）应被判「已在库」；aurora feed 中不在库的新候选应出现在列表；
   - `git status --short` 应无任何档变更（inbox 在 `reports/` 忽略目录）。
3. 异常路径验证：给错路径 / 损坏 JSON / schema 不符应非零退出且不留半截文件。

**改动文件**：ad `scripts/sync_radar_feed.py`（新）；`reports/radar_frontier_inbox.md` 为运行产物（不入库）。

**验收**：

- 实跑输出含新候选与已在库统计，且数与 P0 对账口径一致或可解释。
- 三组异常输入验证通过（明确报错、非零退出、不覆盖既有 inbox）。
- `git status --short` 干净；四重门禁不受影响（因未改tracked 文档）。

**回滚**：删除脚本；inbox 为忽略产物，不影响仓库。

---

## P4 治理与文档收尾（可选但建议做）

**目的**：把跨仓规则落到两边文档，避免后来人（或后来的会话）再踩重复/归属问题。

**任务**：

1. aurora 文档（`README.md` / `USAGE.md` / `DESIGN.md`）：写明 `site/feeds/radar.json` 产物、`rescore` 命令、以及「雷达学习域论文精读 SSOT 在 autonomous_driving `perception/radar/resources/papers/`，aurora 仅做发现/队列/非雷达知识卡」。跨仓路径写全路径文本（如 `D:/UGit/MOT/autonomous_driving/perception/radar/resources/papers/`）。
2. ad 文档：在合适位置（`perception/radar/README.md` 或资源索引，由爸爸定）写一段「aurora 联动」：运行 `uv run python scripts/sync_radar_feed.py --feed <URL或路径>` 生成候选池、候选池非 SSOT、已有 arXiv id 的 README 是去重依据；跨仓引用按 ad 规范写全路径文本不写相对链接。
3. 若 P0 发现 README 缺 arXiv id 影响去重：单列一个文档修订任务（补 `arXiv:xxxx`），不属于本计划自动链路。
4. 门禁验收（ad 动了 `.md` 必须跑）：
   - `pwsh -NoProfile -File scripts/check_links.ps1`
   - `uv run python scripts/check_note_refs.py`
   - `uv run python scripts/check_table_structure.py`
   - `uv run python scripts/check_paper_refs.py`
   aurora：`python -m unittest discover -s tests -v` + CI 文档/链接（如适用）。

**验收**：两边测试/门禁全绿；文档改动只含约定内的说明，未触碰 `papers.md` / `resources_summary.md` 的账本内容（除非单独拍板）。

---

## 总体验收（Definition of Done）

- [ ] P0 对账报告产出并可复现（交集/缺口/候选数/缺 id 清单 + 新口径 feed 漏斗预演）。
- [ ] P1：`reading_profile.json` radar 词表对齐、`rescore` 锚定数据水位且跨时间幂等、测试全绿、queue 变化与 `read_domain` 迁移经人工确认。
- [ ] P2：`site/feeds/radar.json` 随 `generate` 产出、schema v1（含 `quick_hits`/`read_hits`）、重跑字节一致、测试覆盖、条目构成合理。
- [ ] P3：`sync_radar_feed.py` 实跑成功、BEVFormer 判已在库、异常路径非零退出、inbox 在忽略目录零入库 diff。
- [ ] P4：两仓文档写明规则与运行方式、ad 四重门禁全绿（如有文档改动）。
- [ ] 任何阶段未引入双向写入、未自动修改 ad 人工账本、未自动解析 theory 文档。

## 待爸爸审核的阻塞项（对应 DESIGN §7）

1. 雷达学习域 scope 边界定稿（影响 P3 的 scope 常量）。
2. inbox 落点：`reports/`（推荐） vs tracked。
3. SSOT 拍板：雷达域精读以 ad 工作区为准；aurora 历史重复不搬文件（推荐）。
4. feed 参数：120 天 / 50 条 / `MIN_RADAR_HITS=2`（推荐初值；不设 relevance 60 硬门槛）。

## 执行记录（2026-12-28）

- **P0**：`reports/aurora-radar-reconciliation.md`（ad，gitignore）——README 宽松正则 62 个唯一 arXiv id（严格冒号 53）；与 aurora 交集 3（`1812.05784` / `1903.11027` / `2203.17270`）、缺口 59；新口径 feed 漏斗 `1741 → 75 → 50 → 43`（P0 时点为扩词表前的画像，仅作快照；P1 词表对齐后最终漏斗为 `1741 → 75 → 62 → 55`，再按 `MAX_ITEMS=50` 截断）；缺 arXiv id 的表格条目行 155 行（已附清单）。
- **P1**：`config/reading_profile.json` radar-fusion 词表按十域对齐（排除裸 `music`/`kalman filter`/`occupancy grid`/`dbscan`/`beamforming`/`calibration`/`clutter` 等跨域泛词）；`apply_scores` 加可选 `now`，新增 `rescore` 子命令（锚定 `data_anchor`）；rescore 连跑两次字节一致；`read_domain` 迁移 7 篇（closed-loop→radar 4、occupancy-bev→radar 3）；unittest 17 项通过。
- **P2**：新增 `src/generate/radar_feed.py`；`site/feeds/radar.json` schema 1 / anchor 2026-12-28 / count 50；重跑 SHA-256 一致（`C42C59C9…`）；unittest 覆盖筛选/排序/截断/幂等/空库。
- **P3**：ad 新增 `scripts/sync_radar_feed.py`；实跑真实 feed：50 条 → scope 内 39 / scope 过滤 11 / 已在库 0 / 新候选 39；合成样本 BEVFormer `2203.17270` 判已在库；错路径 / 坏 JSON / schema≠1 三组异常均退出码 2 且不覆盖既有 inbox；`reports/radar_frontier_inbox.md` 在 gitignore 目录（不入库）。
- **P4**：aurora `README.md`/`USAGE.md`/`DESIGN.md` 与 ad `perception/radar/README.md` 写入联动说明与 SSOT 约定；ad 四重门禁全绿（`check_links.ps1` / `check_note_refs.py` / `check_table_structure.py` / `check_paper_refs.py` 退出码均 0）；aurora unittest 17 项通过。
