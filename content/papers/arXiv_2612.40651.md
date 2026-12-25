# IntelX: Autonomous Indoor Exploration via Local Coverage Gain Prediction and Structure-Aware Planning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40651`
- **前沿分**：60.6 ｜ **relevance**：33.2
- **主题**：感知与多传感器融合
- **发布**：2026-12-24 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.40651) ｜ [PDF](https://arxiv.org/pdf/2612.40651)

## 摘要

Autonomous exploration requires a robot to decide where to move next based on what it has observed so far. Classical frontier methods only use the geometry of the occupancy grid and commit to targets that yield little new coverage at the cost of longer traversal. Recent learned methods instead complete the unseen map with a generative model, which synthesizes geometry the planner never consumes and risks hallucinating structure. In this paper, we show that exploration needs only an estimate of how much new area a candidate goal would reveal. We propose IntelX, a framework that learns this estimate with a single lightweight U-Net, regressing coverage gain densely over a robot-frame occupancy image under supervision from a simulation oracle that measures the coverage actually obtained from every reachable nearby goal. The network returns the field over a 20 m window in 8.1 ms, and because its input is an occupancy image it can potentially adapt to other sensor configurations. We show that the same field also exposes topological structure, with junctions appearing as multi-peaked angular mass. The IntelX planner commits to their branches weakest-first, clearing terminating branches before corridors that stay reachable later. Our experiments on three held-out floor-plans and three out-of-distribution corpora show that IntelX reaches the 99% coverage target over paths up to 20% shorter than the closest baselines on the held-out and out-of-distribution maps, achieving the highest area covered per meter and per second on the two larger floor-plans and all three corpora. The code, video and live demo are available at https://irvlutd.github.io/IntelX/.

## 笔记（人工维护，生成器不碰）

1. 
