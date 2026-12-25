# Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40652`
- **前沿分**：83.7 ｜ **relevance**：70.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-12-24 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.40652) ｜ [PDF](https://arxiv.org/pdf/2612.40652)

## 摘要

World models enable closed-loop safety testing for autonomous driving, yet many video-oriented approaches do not explicitly model endogenous multi-agent interactions and persistent driving style heterogeneity, limiting authentic interaction diversity. We propose the Diverse Interactive World Model (DIWM), which uses a Paired Recursive Architecture to concurrently evolve factual and counterfactual traffic worlds from a shared prior state. Integrating a dual-pathway spatiotemporal interaction network and a compositional style modulation and control decomposition module, DIWM maps distinct style labels into heterogeneous control adjustments while preserving factual consistency. On the Waymo Open Motion Dataset, DIWM outperforms state-of-the-art baselines in factual accuracy, interaction propagation, and false-response suppression, while more than tripling physically valid style diversity. Across held-out real maneuvers, it achieves the lowest behavioral distribution discrepancy and follower trajectory error and uniquely satisfies physical jerk bounds, eliminating false-safe avoidance illusions. In closed-loop testing, style-diverse traffic uncovers 1.7 to 2.9 times more braking planner defects than homogeneous simulation, and coupled 4D rendering and video diffusion synthesize geometry-aligned counterfactual videos without trajectory drift. Thus, DIWM provides a physically compliant foundation for safety testing and controllable driving video generation.

## 笔记（人工维护，生成器不碰）

1. 
