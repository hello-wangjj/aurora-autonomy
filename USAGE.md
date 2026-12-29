# 使用指南

> 面向日常操作的手把手说明。架构与取舍见 [DESIGN.md](DESIGN.md)，阶段状态见 [PLAN.md](PLAN.md)，
> 本页只讲「怎么用」。

## 1. 环境准备

- Python 锁定 **3.12.10**（`.python-version` 与 MOT 一致，uv 缓存可复用；CI 钉 3.12），**核心零第三方依赖**——采集/生成/站点全标准库，clone 即用，无需 pip install
- 项目配置见 `pyproject.toml`（仿 MOT 的 uv 配置）：核心 `dependencies = []`；可选 extra `pdf`（`pypdf` / `pymupdf`，供 `pdf-text`）；开发工具组 `dev`（black / ruff / mypy / pytest）。需要时用 `uv sync`（或 `uv sync --extra pdf`）；也可直接用 MOT 的 `.venv` 跑 PDF 提取
- Windows / macOS / Linux 均可；仓库含 `data/` 与 `site/`，clone 下来就有完整档案与站点
- 多机器协作：行尾由 `.gitattributes` 统一（入库一律 LF、`*.pdf` 按 binary 处理），任何
  `core.autocrlf` 配置下 `generate` 重写产物都不会有行尾假 diff；push 前先
  `git pull --rebase`——CI bot 每周二 / 五会推进远端

## 2. 第一次跑通

```bash
python -m src.pipeline collect    # 七源采集 → data/records.jsonl
python -m src.pipeline generate   # 生成 content/（队列 + 知识库 + 周报）与 site/（整站）
python -m src.serve               # 本地预览 → http://127.0.0.1:8787/
```

- 首次 collect 约几分钟，慢是**礼貌不是性能**：按 host 最小间隔节流（arXiv 6s、papers.cool 5s、
  HN 2s…），配置见 `config/sources.json` → `rate_limit`，带退避重试
- 源故障 / 离线：失败源告警降级跳过，不崩溃；`generate` 与 `serve` 纯本地，断网可跑
- 打标 / 评分 / 分诊每次 collect **全量重算**，改配置即全库生效，无需清数据；只想离线重算时用 `python -m src.pipeline rescore`（不联网、不增删记录，frontier 时间锚定 `data_anchor`，重跑幂等）

## 3. 日常节奏

自动化（GitHub Actions）每周二 / 周五 11:00（北京时间）自动 `collect + generate` 并回写仓库，
平时只需要在两个时机手动跑：

| 时机 | 命令 |
|------|------|
| 刚改了 config（关键词 / 阈值 / 画像），离线生效 | `python -m src.pipeline rescore && python -m src.pipeline generate` |
| 想连采集一起刷新 | `python -m src.pipeline`（collect + generate） |
| 只想刷新知识库 / 站点（不动网络） | `python -m src.pipeline generate` |

## 4. 站点导览（`python -m src.serve` 后）

| 页面 | 看什么 |
|------|--------|
| `/` 首页 | 近 7 天脉冲（新增论文 / 高分论文 / 行业信号）+ 近 7 天前沿精选（数据锚点滚动窗口） |
| `/papers/` 论文看板 | 全量论文：站内关键词搜索（标题/摘要 BM25）、主题筛选、前沿分/最新排序、0–100 热度条 |
| `/topics/` 主题 | 四方向脉象（共 N 篇 · 中位 · 最高）+ 各自按前沿分前 5 |
| `/digests/` 周报 | 按周归档索引，每周一页（论文取前 12 + 行业条目） |
| `/industry/` 行业 | 行业动态（HN / RSS，▲/💬 热度）+ 行业相关论文 |
| `/feeds/radar.json` 雷达前沿 feed | 只读 JSON（schema v1）：`quick_filters.radar` 命中 ∧ `radar-fusion` 命中词数 ≥ 2 ∧ 数据锚点往前 120 天，按 relevance / 日期排序截前 50 |

`site/` 是纯投影：整目录删掉 `generate` 即重建；也可直接托管（GitHub Pages 指向 `/site`
或任意静态托管），除看板筛选/检索 JS 外零依赖。`site/search-index.js` 是站内检索 BM25 索引（`<script src>` 加载，file:// 离线可用）；`site/feeds/radar.json` 是雷达前沿只读 feed（schema v1，锚点取数据水位），由 `autonomous_driving` 的 `scripts/sync_radar_feed.py` 消费成候选池；雷达学习域论文精读 SSOT 在 `D:/UGit/MOT/autonomous_driving/perception/radar/resources/papers/`。

## 5. 精读工作流

1. 在 `content/papers/queue.md` 里挑一篇（按兴趣方向分组、标注命中原因）
2. `python -m src.pipeline fetch arxiv:<id>` → PDF 落在 `content/papers/arXiv_<id>.pdf`
   （已存在即跳过 = 版本固化，精读报告引用的原文不随 arXiv 更新漂移）
3. 把 PDF 路径喂给 `paper-analyzer` 技能精读 → 产物自动落在同目录 `arXiv_<id>/`
4. 下次 generate 队列自动把该篇转入「已完成」；不想读的写进
   `config/reading_profile.json` 的 `skip_ids`

`fetch` 同样守按 host 礼节间隔，批量连发不会触碰 arXiv 红线。

`python -m src.pipeline reading-task arxiv:<id>` 可输出可直接交给 paper-analyzer 的任务简报：自动补齐 PDF（已有则跳过），不创建 `content/papers/arXiv_<id>/` 目录（避免队列把未精读误判为已完成）。

可选 PDF 全文提取：`python -m src.pipeline pdf-text [arxiv:<id>] [--force]`（省略 id 则处理全部已下载 PDF）→ 写 sidecar `content/papers/arXiv_<id>.txt` 并打印抽取式摘要；依赖 pypdf 或 PyMuPDF（惰性导入，默认零依赖 CI 不导入）。本机可用 MOT 环境执行：`D:/UGit/MOT/.venv/Scripts/python.exe -m src.pipeline pdf-text arxiv:<id>`。

## 6. 往知识库里写东西（人工区）

| 写什么 | 文件 | 位置 |
|--------|------|------|
| 主题导读 | `content/topics/<id>.md` | 「导读」节（锚点外） |
| 论文笔记 | `content/papers/arXiv_<id>.md` | 「笔记」节（文件即人工区） |
| 周报编者按 | `content/digests/YYYY-Wnn.md` | 「编者按」节（锚点外） |
| 精读顺序 | `content/papers/queue.md` | 「我的精读顺序」（锚点外） |

**锚点规则**：`<!-- aurora:begin -->` … `<!-- aurora:end -->` 之间是生成区，每次 generate
整段重建；标记之外生成器**永不碰**。每文件恰好一个锚点对。

高分论文卡片是**快照**：frontier ≥ `min_card_score` 且 relevance ≥ `min_card_relevance` 时创建、之后不随分数回写（实时分数看
站点）。想让某张卡按当前数据重建：删掉该 md 再 generate（笔记先备份，重建即失）。

## 7. 调配置

| 想改什么 | 改哪里 | 生效方式 |
|----------|--------|----------|
| 主题关键词 / 泛词 / 领域闸 / 主题色 | `config/topics.json` | `rescore` 或 collect 全量重算 |
| 加采集源 / 限速 / lookback | `src/collectors/` + `config/sources.json` | 下次 collect |
| 精读方向 / 关键词 / 阈值 / skip | `config/reading_profile.json`（`radar-fusion` 词表来源见 `_comment`） | `rescore` 离线重算（或 collect） |
| 论文卡片分数线 / 主题页条目数 | `config/sources.json` → `knowledge` | generate |
| 周报论文条数 | `config/sources.json` → `digest` | generate |
| frontier 调权（时效 / 来源 / 类型） | `config/sources.json` → `scoring` | collect（或 `rescore`，时间锚定 `data_anchor`） |
| 雷达前沿 feed 筛选 / 窗口 / 条数 | `src/generate/radar_feed.py` 常量（`MIN_RADAR_HITS` / `WINDOW_DAYS` / `MAX_ITEMS`）+ 上面两处词表 | generate |
| 站内检索（分词 / 停用词 / 标题权重） | `src/generate/search.py` 常量（`_STOPWORDS` / `_TITLE_BOOST`） | generate |
| PDF 全文提取（后端与断词/摘要规则） | `src/pdf_extract.py`（pypdf / PyMuPDF 惰性导入） | `pdf-text` 手动执行 |

## 8. 自动化与运维须知

- **CI**（`.github/workflows/collect.yml`）：周二 / 周五 UTC 03:00；并发触发自动取消旧跑；
  采集前先 `git pull --rebase` 同步远端（本地手动采集推送后 CI 不冲突）；无变更不提交；
  采集几分钟内远端再前进导致 push 被拒时本次失败、下一轮自动补上
- **周报 md 只写当周**：某周没跑流水线该周文件即缺位（站点周报页不受影响，直接从数据渲染）
- **`data/records.jsonl` 是底座，勿手改**：canonical id 幂等合并；误剔 / 误删的记录在 git
  历史里，扩关键词后 lookback 窗口内的源会自动重送
- **人工区保护**：生成器只写锚点内生成区，`content/` 手写内容永不被覆盖

## 9. 发版（维护者）

发版三步（版本号唯一真源 `src/__init__.py` 的 `__version__`，站点页脚随 generate 盖章）：

1. 改 `src/__init__.py` 的 `__version__`
2. 在 `CHANGELOG.md` 把 `[Unreleased]` 定稿为 `[X.Y.Z] - 日期`
3. commit 后打 `git tag vX.Y.Z` 随提交推送：`git push && git push origin vX.Y.Z`

## 10. FAQ

- **端口被占**：`python -m src.serve --port 9000`（服务端支持复用，Ctrl+C 后可立刻重启）
- **想重算分数 / 打标**：改 config 后跑 `python -m src.pipeline rescore`（离线，不增删记录；frontier 锚定 `data_anchor`）再 `generate`；要连采集刷新则直接 `collect`，全量重算，无需清数据
- **PDF 提取报缺 pypdf/PyMuPDF**：核心环境保持零依赖；用 MOT 的 uv 环境 `D:/UGit/MOT/.venv/Scripts/python.exe -m src.pipeline pdf-text arxiv:<id>`（或 `--force` 重提）
- **某条记录是噪声**：打标为空的 paper 本就不入库；news 未命中关键词不上行业页 / 周报
- **周报缺上周**：见 §8 第二条；需要补档可从站点周页对应周的数据重建
- **看板能公开吗**：能。`site/` 静态零依赖，任何静态托管皆可；`data/`、`content/` 不必部署

## 11. 换机器开发 checklist

- **旧机器收尾**：`git status` 确认干净并 `git push`（本地与 `origin/main` 持平再离场）
- **新机器就绪**：clone（tag 随行）；Python 3.12.10（`.python-version` 锁定）；跑一遍 `python -m src.pipeline generate`
  秒级验证环境——数据（`data/`）与产物（`content/`、`site/`）都在库里，clone 即完整
- **日常防撞**：开工先 `git pull --rebase`，push 前再 pull 一次——CI bot 每周二 / 五会推进远端
- **行尾无需配置**：`.gitattributes` 已统一（入库一律 LF、PDF 按 binary），任何 autocrlf 设置都安全
- **预期内的差异**：新网络环境首次 `collect` 部分源降级告警属正常；精读用的 `paper-analyzer`
  是 ZCode 侧技能，需在新机器重配

## 12. 与 autonomous_driving 联动（雷达前沿候选池）

依赖单向（aurora → autonomous_driving），无双向写入：

- **生产端（本仓）**：`python -m src.pipeline generate` 产出 `site/feeds/radar.json`（schema v1；公开 URL `https://hello-wangjj.github.io/aurora-autonomy/feeds/radar.json`）。筛选：`type=paper` ∧ `arxiv:` id ∧ `quick_filters.radar` 命中 ∧ `radar-fusion` 命中词数 ≥ 2 ∧ `published_at` 在数据锚点往前 120 天（含锚点日），排序 `(-relevance, -published_at, id)` 截前 50。锚点用 `data_anchor` 而非 wall clock，同一份 `records.jsonl` 重跑字节一致。
- **消费端（ad 仓根目录执行）**：`uv run python scripts/sync_radar_feed.py --feed D:/UGit/aurora-autonomy/site/feeds/radar.json`（或默认 Pages URL；`--out` 可改路径）。产物默认 `reports/radar_frontier_inbox.md`（ad 的 gitignore 目录，每次整文件重建）。
- **消费端处理**：按学习域 scope 过滤（雷达核心 + radar-camera 融合；海事/人体/无线/SAR/声学等非车载应用与纯视觉不收）→ 扫描 ad `perception/radar/resources/papers/**/README.md` 的 `arXiv:xxxx` 去重 → 输出新候选 / 已在库 / scope 过滤 / README 无 arXiv id 的表格条目行（不猜、不静默丢）。
- **边界**：消费端只读 feed 与自己的 README，**不写** `papers.md` / `resources_summary.md` / 目录 README；候选池是非 SSOT。雷达学习域论文的精读工作区 SSOT 在 `D:/UGit/MOT/autonomous_driving/perception/radar/resources/papers/`；aurora 只做发现、采集、队列与非雷达知识卡。
- **配置画像**：`config/reading_profile.json` 的 `radar-fusion` 词表人工对齐 ad `perception/radar/theory/README.md` 十域（2026-12-28），跨域泛词不收或收窄为专有短语；改词表后跑 `rescore && generate`。
- 完整设计与推进记录：`docs/linkage-autonomous-driving/DESIGN.md`、`PLAN.md`。
