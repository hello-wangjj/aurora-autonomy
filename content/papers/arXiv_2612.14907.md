# RectifiedSF: Mamba-Fused Rectified Flow for Point Cloud Scene Flow Estimation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14907`
- **前沿分**：70.8 ｜ **relevance**：36.2
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-09 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.14907) ｜ [PDF](https://arxiv.org/pdf/2612.14907)

## 摘要

3D scene flow estimation recovers per-point motion between consecutive point clouds, where ambiguous cross-frame correspondences remain a central obstacle. Existing diffusion-based methods estimate scene flow via conditional denoising, where training reference paths are typically curved and update directions vary with generation time. We propose RectifiedSF, to the best of our knowledge the first Rectified Flow framework for LiDAR scene flow, which formulates estimation as continuous probability transport from noise to target flow. Linear interpolation between noise and target samples constructs straight reference paths with a constant velocity target for each pair, while direct scene flow prediction captures inter-point motion relationships and determines continuous update directions from the difference between predicted and current estimates. To adapt to changing matching states, dynamic guidance conditioning combines source features with implicit geometric conditioning and cross-frame matching conditioning updated from the flow estimate, while a dual-branch Mamba predictor integrates local point cloud geometry with global motion context through spatial and feature orderings via gated fusion. Experiments on FlyingThings3D, KITTI, Waymo Open, and Argoverse demonstrate the effectiveness of the framework. With few parameters, RectifiedSF achieves state-of-the-art EPE3D of 0.0059 m and 0.0232 m on KITTI_s and KITTI_o, trained solely on synthetic data without KITTI fine-tuning.

## 笔记（人工维护，生成器不碰）

1. 
