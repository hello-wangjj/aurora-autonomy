# A2O: Asset-to-Occupancy for Vision-Only Semantic 3D Occupancy Auto-Labeling

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05727`
- **前沿分**：70.1 ｜ **relevance**：51.0
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.05727) ｜ [PDF](https://arxiv.org/pdf/2612.05727)

## 摘要

Vision-only automatic annotation has emerged as a scalable alternative to LiDAR-based manual labeling for 3D semantic occupancy. However, existing methods struggle to recover complete object geometry under occlusion and limited viewpoints, producing incomplete labels for downstream occupancy learning. In this paper, we propose Asset-to-Occupancy (A2O), a novel automatic annotation framework that leverages image-to-3D models to obtain complete object geometry in dynamic driving scenes. Since the generated assets already provide the full shape of each object, the remaining problem is to determine their metric scale and pose in the scene, which we address in a coarse-to-fine manner. Specifically, Surface-Anchored Asset Alignment (SA$^3$) initializes the scale and pose of each asset from the partially observed surface, and Asset-Level Gaussian Optimization (ALGO) refines its pose through image-space supervision and its scale through temporal consistency, preserving the generated shape. Structure-aware Occupancy Splatting (SOS) then voxelizes the aligned assets together with the static scene, giving priority to objects and keeping a thin ground surface. On the Occ3D-nuScenes benchmark, A2O achieves state-of-the-art annotation quality among camera-only methods, outperforming the previous best method by 5.64\% mIoU. Furthermore, an occupancy model trained on A2O-generated labels outperforms its counterpart trained on existing auto-generated labels by 3.74\% mIoU.

## 笔记（人工维护，生成器不碰）

1. 
