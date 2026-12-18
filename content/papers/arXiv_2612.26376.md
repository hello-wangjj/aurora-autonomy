# RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.26376`
- **前沿分**：76.3 ｜ **relevance**：37.9
- **主题**：感知与多传感器融合、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-16 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.26376) ｜ [PDF](https://arxiv.org/pdf/2612.26376)

## 摘要

Camera-based 3D semantic occupancy prediction requires inferring geometry and semantics behind visible surfaces, where foreground and occluded objects may belong to different classes along the same camera ray. Standard Lift-Splat-Shoot lifts 2D image features into 3D by assigning scalar-weighted copies along each ray, yielding a per-ray representation of rank at most one. Our analysis shows that, if scalar weighting alone provides insufficient feature separation across depths, the model requires additional variation from surrounding rays to confidently distinguish different semantic classes. We introduce RayLift, which relaxes the rank-one restriction by learning multiple feature heads per ray and using geometry-conditioned optimal transport routing to form depth-dependent feature mixtures before voxel aggregation. Near-to-far spatial propagation and visibility-conditioned temporal fusion additionally support occupancy inference in occluded regions. Experiments on Occ3D-nuScenes, SurroundOcc, and Occ3D-Waymo demonstrate consistent improvements. Notably, RayLift achieves 45.4 RayIoU on Occ3D-nuScenes and 36.6 mIoU on Occ3D-Waymo, exceeding ALOcc by 1.7 and 6.5 points, respectively.

## 笔记（人工维护，生成器不碰）

1. 
