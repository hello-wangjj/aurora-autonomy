# IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41178`
- **前沿分**：74.1 ｜ **relevance**：37.2
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-11-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.41178) ｜ [PDF](https://arxiv.org/pdf/2611.41178)

## 摘要

Reconstructing dynamic driving scenes for controllable re-simulation requires accurate reconstruction of individual traffic participants and their motion, together with the ability to manipulate them independently. Existing feed-forward approaches primarily target scene-level visual fidelity, while instance-level modeling and control often rely on auxiliary models or 3D annotations. Our key observation is that persistent instance associations allow complementary visual cues to be aggregated across frames for joint Gaussian reconstruction and motion estimation. Therefore, we present IGGLoop, an instance-grounded framework for feed-forward 4D driving scene reconstruction that unifies instance segmentation, tracking, Gaussian reconstruction, and motion estimation. Instance queries predict object masks and maintain identities across frames, enabling Gaussian and motion queries to aggregate complementary observations of each instance. A shared-weight Looped Transformer iteratively refines multi-frame geometric features for camera pose and depth estimation. Experiments on Waymo, nuScenes, and Argoverse 2 demonstrate competitive reconstruction quality, with a 2.57% PSNR gain over the state-of-the-art pose-free baseline on Waymo, only 6.4% of its parameters, and a 3.45x speedup. Using the predicted instance identities and motion, we further aggregate cross-frame observations and recover complete Gaussian assets while preserving their scene poses. These assets support independent instance insertion, removal, and repositioning for controllable re-simulation.

## 笔记（人工维护，生成器不碰）

1. 
