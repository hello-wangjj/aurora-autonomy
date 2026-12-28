# Aurora Autonomy 仓库核查与问题清单

> 核查日期：2026-12-28 ｜ 核查方式：仓库状态 / CI 日志 / 数据 / 产物实查
> 状态更新：2026-12-28 报告内问题已全部收尾（雷达/经典种子层 + P0–P3，详见 §五）

## 一、现状核验（实查）

| 项 | 实查结果 |
|---|---|
| 代码 | 10-03 后冻结，11-05 只改过 `AGENTS.md`（`3f9e2f4`）；近 12 次提交全是 CI bot 的 `chore(data)` |
| CI | 近 10 次全成功，单次 3.2–5.7 分钟；12-25 那轮 `445 incoming → 2444 total`，7 源里 6 源正常 |
| 数据 | 2444 条（paper 1772 / news 672），每轮稳定 +400 左右；frontier ≥ 60 仅 49 篇 |
| 站点 | 54 页、2.89 MB，`site/papers/index.html` 单页约 1.9 MB（全量内嵌）；`site/` 绝对路径 `href="/` 为 0 |
| 仓库设置 | **private**、`has_pages: false`、无 homepage → 站点从未上线 |
| 本地 `generate` 复跑 | 能跑通，但会产生 2 处 diff（见问题 2） |

## 二、问题清单

### P0 · 站点从未上线（最核心的「没人看」）

- 仓库 `hello-wangjj/aurora-autonomy` 是 **private**，`homepageUrl` 为空，Pages API 404（从未启用）。
- GitHub Pages 对私有仓需要付费计划。两条路：
  - **A**：仓库转 public + 开 Pages（内容全是公开论文/新闻，无敏感信息；`site/` 相对链接已查过，0 个绝对路径，放 `github.io/aurora-autonomy/` 子路径可用）→ 加 deploy workflow，或直接 Pages 指向 `/site`。
  - **B**：仓库保持 private，用 Cloudflare Pages / Vercel 接私有仓构建（要多一个外部账号）。
- 待爸爸拍板 A / B。

### P1 · 真实使用是零（最核心的「没人用」）

- 精读队列：待精读 254 篇、已下载 1 篇（队列口径）、**已完成 0 篇**；`content/papers/` 下没有任何精读产物目录。
  - 另：磁盘上有 2 个 PDF（`2609.39601` 13.9 MB、`2609.39995` 6.8 MB，共 20.7 MB），后者 relevance 37 低于阈值 60，未进队列。
- 4 个主题页「导读」全是「（待写…）」；13 篇周报（W40–W52）「编者按」全空；780 张论文卡片「笔记」区全空。
- 观测站跑了 3 个月，进料管道很健康，但**消化端一次没启动**。
- 建议：从队列挑一篇（`arxiv:2612.40282`，relevance 83.4 / frontier 78.0 最高分；或已下载的 `2609.39601`）跑 paper-analyzer，产物落 `content/papers/arXiv_<id>/`，验证队列自动转「已完成」；同时把 `config/reading_profile.json` 的 `min_relevance` 从 60 提到 70（待读 254 → 90 篇）；补 1 篇主题导读 + 1 篇周报编者按。

### P2 · 周中跑 `generate` 不幂等，周二首页天然塌陷

- 周一（2026-W53 第一天）跑 `generate`：首页脉冲从「83 篇 / 8 条」变成「**0 篇 / 0 条**」，并新生成空周报 `2026-W53.md`。
- git 历史实证：周二提交的首页脉冲 12-22 **20/1**、12-15 **31/6**、12-08 **29/2**；周五 83/8、101/15、105/17。**每周二固定出现一次「空首页」**。
- 根因：`src/generate/site.py:332` 用 `datetime.now(timezone.utc).isocalendar()` 取当前 ISO 周，周二刚开周只有周一发布的少量论文。
- 附带后果：`generate` 结果依赖运行日期，无法用「跑一遍看有没有 diff」当回归检查。
- 建议：首页脉冲「本周」改「近 7 天」或「上一完整 ISO 周」。

### P2 · 论文卡片通胀，「约前 15%」已失真

- 卡片 780 张 / 论文 1772 篇 = **44%**，而当前分数 ≥ 60 的只有 49 篇。
- 原因：frontier 分数带 10 天半衰期，新论文入库时几乎都 ≥ 60 → 每轮 CI 建 30 张卡，只增不减；知识库正在变成 `data/` 的第二份拷贝，且 780 张里 0 张有人写笔记。
- 建议：建卡规则收紧为「每个 ISO 周 frontier 前 N 篇」或只给 relevance ≥ 某值建卡，把比例拉回 15% 量级（已建的 780 张可保留或归档）。

### P2 · RSS 源 403

- 最新 CI 日志（12-25）：`The Robot Report failed: HTTP Error 403: Forbidden`，`rss: 1/3 feeds failed`。三源行业信号实际只剩两源。
- 建议：换 UA / 换 feed URL，或直接换源。

### P2 · 新闻同题重复

- 归一化标题后 **19 组**重复（每组 2 条，同题不同链接，如 Waymo 罚款、AWS physical AI 等），会重复出现在行业页。
- 建议：新闻跨源去重按标题归一补一道。

### P2 · 文档错别字

- `USAGE.md:81`「谂速」→「限速」。

### P3 · 工程护栏缺位

- 仓库没有 tests、没有 lint，CI 只跑 collect 不跑任何检查；唯一验证手段是已经失效的「generate 无 diff」。
- 建议：给 `generate` 加日期注入参数 + 一个最小 smoke test（构造几条假 records 断言站点/队列/周报产物），进 CI 跑，替代现在的「无 diff」验证。

## 三、已处理

- **雷达类论文获取 + 看板快速进入**（2026-12-28，提交 `6f4d83e`，已推送）：
  - `config/topics.json` 新增 `quick_filters`（`radar`，关键词 radar / mmwave / mm-wave / millimeter wave 等），`src/generate/site.py` 按标题+摘要派生标签，看板筛选栏新增「雷达」chip（当前命中 76 / 1772 篇）。
  - `config/sources.json`：arXiv 补 `all:radar AND (all:driving OR all:autonomous OR all:vehicle)`；paper-insight 补 `4d radar`、`radar-camera` 查询。
  - `README.md` 同步说明；重新生成 `site/papers/index.html`。

## 四、下一步建议（按价值排序）

1. **P0 站点上线**（等 A / B 决策）
2. **P1 真跑一轮精读闭环**
3. **P2 修口径**：首页脉冲口径、卡片建卡规则、RSS 403、新闻去重、错别字
4. **P3 工程护栏**：日期注入 + smoke test 进 CI

## 五、处理进度（2026-12-28 更新）

- 已完成：P2-a `generate` 数据锚点 + 首页近 7 天（重跑字节级幂等）；P2-c 新闻同题去重（2444→2424）；P2-e 错别字；P3 smoke test 8+2 用例 + ci workflow；P2-b 方案 A（`min_card_relevance=60`，旧卡保留）；P2-d RSS 换源（The Verge Transportation + IEEE Spectrum Robotics，4/4 实测通过）
- 已完成：P0 仓库转 public + Pages 上线 <https://hello-wangjj.github.io/aurora-autonomy/>（首页/看板/主题/周报/行业 全部 200）
- 已完成：P1 `min_relevance` 70 + 雷达豁免 60（队列 254→97，雷达 10 篇保留）；已 `fetch` `arXiv_2612.40282.pdf`
- 已完成：P1 精读闭环——`content/papers/arXiv_2612.40282/`（PaddleOCR 8 页底稿 + 分析报告 + 4 张矢量裁剪图 + PyTorch 参考实现，实测 demo 通过）；`generate` 后队列自动转为「已完成精读（1 篇）」
- 已完成：P1 人工区推进——主题导读 **4/4** 已写（e2e-vla + perception-fusion + industry + datasets-sim）；周报编者按 **13/14** 已写（W40–W52，W53 本周未结束留待下周）；已精读的 `arXiv_2612.40282` 已写入卡片笔记（其余卡片笔记随精读节奏补，属人工区设计）
- 保留约定：卡片存量按当时决定不归档（当前 799 张 / 1803 篇 = 44.3%；新卡双闸只约束新建卡片）；`frontier_score` 保持时间热度原义，经典种子靠 `meta.classic` 标识
