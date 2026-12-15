# NAVSIMv2+: When Does LiDAR Help End-to-End Driving?

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.18155`
- **前沿分**：63.8 ｜ **relevance**：49.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-11 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.18155) ｜ [PDF](https://arxiv.org/pdf/2612.18155)

## 摘要

NAVSIM and NAVSIM v2 have made end-to-end (E2E) planning research comparable and reproducible at scale, and they continue to accelerate it. E2E planners on these benchmarks are mostly camera-only, yet many works exploit the advantages of LiDAR to improve performance. Two conditions are still outside the scope of these benchmarks: navhard, the hardest protocol of NAVSIM v2, renders only cameras, and navtest contains only daytime driving, so the value of LiDAR has never been measured where it should matter. Building on them, we introduce NAVSIM v2+, which provides validated synthetic LiDAR for navhard and synthetic-night versions of navtest and navhard, a condition that is hard for cameras. With paired camera-only and camera+LiDAR planners, we show that adding LiDAR improves performance when the architecture uses it. The gain comes from more precise far-range road boundaries, which reduce drivable-area failures. Under synthetic night on navtest, the camera-only planner of each pair degrades more than its camera+LiDAR counterpart. Based on these findings, we present FuseDrive, a state-of-the-art fusion-based planner. FuseDrive achieves the best navtest scores averaged over day and synthetic night and is comparable to the best methods by day. Project page: https://thatnn-jin.github.io/navsimv2plus/

## 笔记（人工维护，生成器不碰）

1. 
