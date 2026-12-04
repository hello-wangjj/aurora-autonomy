# Forecasting ROI-Local Sparse 3D Geometry with Rigid Annotation Proxies

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03161`
- **前沿分**：65.4 ｜ **relevance**：49.6
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-02 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.03161) ｜ [PDF](https://arxiv.org/pdf/2612.03161)

## 摘要

Trajectory forecasters typically reduce an object to future centers or boxes, whereas dense occupancy models predict substantially more than many object-centric interfaces require. We study the intervening problem of ROI-query local sparse 3D forecasting: given a tracked region of interest (ROI) and its current LiDAR points, predict the short-horizon future position of each point in that set. Because future scans do not preserve point identity, we introduce a reproducible rigid annotation proxy that transports current ROI-local points through future annotated box poses. The resulting nuScenes-derived benchmark spans the complete trainval split: 34,149 keyframes, 321,969 ROI groups, and 6,418,429 point samples. We also develop a 67,315-parameter residual-over-constant-velocity reference that learns geometric corrections through selective prediction and rigid-aware training. Across four seeds, rigid-aware weighting reduces ADE/FDE from 0.2639/0.4219 to $0.2076\pm0.0003 / 0.3235\pm0.0006$; geometry-consistency refinement reaches $0.2067\pm0.0003 / 0.3219\pm0.0005$. A same-protocol 11.75M-parameter MTP adaptation obtains 0.2417/0.3695. These results establish a measurable bridge between box-trajectory forecasting and dense 4D prediction, while retaining the explicit limitations of a rigid, annotation-defined target.

## 笔记（人工维护，生成器不碰）

1. 
