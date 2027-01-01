# How Much Context Do 3D Object Detectors Need? An Oracle-Based Sensitivity Analysis

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.45651`
- **前沿分**：62.0 ｜ **relevance**：63.6
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.45651) ｜ [PDF](https://arxiv.org/pdf/2612.45651)

## 摘要

Modern LiDAR-based 3D object detection operates on increasingly dense point clouds, where background regions dominate the data, imposing a massive, often redundant computational burden. Our spatial analysis of the nuScenes dataset reveals that over 90\% of points belong to background classes, which typically contribute zero value to bounding box localization. By leveraging pointwise semantic ground-truth annotations, we isolate the intrinsic impact of spatial context on deep perception stacks. We subject six distinct pillar- and voxel-based architectures to a clean-slate evaluation in fully filtered environments, alongside a controlled analysis of spatial context scaling to measure background dependence. Our empirical findings uncover a sharp architectural asymmetry: while pillar-based frameworks achieve the highest absolute gains in detection accuracy (up to $\mathbf{+28.8\%}$ mAP), voxel-based detectors exploit spatial sparsity to secure dramatic computational savings, slashing complexity by up to $\mathbf{50.7\%}$ GFLOPS. Furthermore, we track end-to-end carbon footprints, demonstrating an $\mathbf{81.5\%}$ drop in estimated $\mathbf{CO_{2}}$ emissions for localized inference. This systematic exploration maps the trade-offs among geometric detail, localized context, and system latency, providing foundational insights for designing next-generation 3D object detectors. The source code for our experiments is publicly available at https://github.com/UFSCar-LaSID/bg_gt_filter.

## 笔记（人工维护，生成器不碰）

1. 
