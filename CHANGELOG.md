# 变更日志

格式参考 Keep a Changelog。版本号唯一来源是 `src/__init__.py` 的 `__version__`。

发版三步：改 `__version__` → 在此补条目 → commit 后打 `git tag vX.Y.Z` 随提交推送。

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
