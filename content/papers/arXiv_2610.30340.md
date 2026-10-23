# Foundation4D: Towards a unified perception and reconstruction model for autonomous vehicles

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.30340`
- **前沿分**：81.8 ｜ **relevance**：54.5
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产、感知与多传感器融合
- **发布**：2026-10-23 ｜ **来源**：arxiv（多源：arxiv、papers_cool、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2610.30340) ｜ [PDF](https://arxiv.org/pdf/2610.30340)
- **信号**：▲ 2

## 摘要

We introduce Foundation4D, a unified feed-forward model for geometry estimation, 3D detection, semantic occupancy, and Gaussian reconstruction from multi-camera driving video. A shared backbone uses factorized spatiotemporal attention to efficiently combine observations across cameras and time. Our video inference pipeline uses pose graph optimization to refine camera trajectories and assembles object tracks across input windows. We also develop a data annotation pipeline and release PAI-Foundation4D, a benchmark with dense depth and semantic occupancy labels for 1,253 driving clips. With benchmark-specific fine-tuning, Foundation4D achieves the lowest depth AbsRel on Waymo and nuScenes, the highest detection mAP on nuScenes, and the highest occupancy mIoU on OpenOccupancy among the compared methods. Our task-combination study shows benefits for both detection and geometry: co-training detection with geometry and occupancy improves top-class mAP by 1.2 points over detection-only training, while co-training geometry with detection reduces camera-to-rig translation error by $13.4\%$ relative to geometry-only training. We further use the predicted geometry and trajectories as priors for lidarless NuRec, supporting reconstruction of driving scenes for simulation.

## 笔记（人工维护，生成器不碰）

1. 
