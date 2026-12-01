# PseudoWorld: 3D Pseudo-Supervision for Semantic Occupancy World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.37459`
- **前沿分**：77.8 ｜ **relevance**：53.3
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-11-27 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.37459) ｜ [PDF](https://arxiv.org/pdf/2611.37459)

## 摘要

3D semantic occupancy world models provide rich semantic and spatial scene understanding of the environment evolution. However, their training typically requires expensive human-labeled 3D semantic annotations derived from LiDAR data. Existing approaches that avoid manual 3D annotations rely on 2D supervision, which provides only indirect constraints on 3D geometry and therefore underperforms. We propose PseudoWorld, a novel framework that leverages foundation models to generate 3D semantic pseudo-labels from posed multi-view images, enabling semantic occupancy world model training without human annotations or LiDAR data. Our pseudo-labeling approach identifies moving objects through long-term motion segmentation and completes their 3D shapes. We employ hybrid-resolution supervision that captures fine object details and harness the per-voxel motion annotations to introduce motion-guided losses, which steer the training of a sparse occupancy world model. PseudoWorld achieves state-of-the-art performance for weakly-supervised occupancy prediction on the established Occ3D-nuScenes benchmark and outperforms prior 3D label-free methods for 4D semantic occupancy forecasting on both Occ3D-nuScenes and Occ3D-Waymo, without using LiDAR depth or 2D semantic labels. Project page: https://pseudoworld.cs.uni-freiburg.de.

## 笔记（人工维护，生成器不碰）

1. 
