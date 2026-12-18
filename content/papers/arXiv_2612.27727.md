# RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.27727`
- **前沿分**：64.6 ｜ **relevance**：49.4
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-17 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.27727) ｜ [PDF](https://arxiv.org/pdf/2612.27727)

## 摘要

Reconstructing dynamic urban scenes from RGB videos requires disentangling camera motion, scene geometry, and object motion. Existing methods often simplify the task by relying on externally provided camera poses, LiDAR measurements, or object annotations. We present RigiTree, a method for reconstructing dynamic urban scenes as explicit 4D Gaussians using only images from a calibrated moving camera rig. Our central insight is that all cameras of a rig share one body trajectory, which constrains the reconstruction. RigiTree combines rig-aware structure-from-motion for pose estimation, cross-camera association that keeps a moving object as one track across camera views, and an ego-motion-compensated scene-flow test that also detects cars moving along the driving direction. To evaluate novel view synthesis away from the training path, we introduce ReplayDrive, a CARLA benchmark. We evaluate our approach using a single 360-degree camera in ReplayDrive and the surround-view camera rig of Argoverse 2. RigiTree reduces pose estimation error by an order of magnitude compared with single-camera estimation. With the same depth input, RigiTree outperforms methods that use ground-truth poses and 3D bounding boxes on ReplayDrive, both on and away from the training path. On real Argoverse 2 data, it also renders held-out frames with higher PSNR than box-based methods. These results show that camera rig geometry provides a powerful constraint for image-only 4D reconstruction of dynamic scenes. Code is available at https://github.com/Irautak/Panoramic_rec4D

## 笔记（人工维护，生成器不碰）

1. 
