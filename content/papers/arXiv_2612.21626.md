# RCGOcc: Scale-Adaptive Gaussian Splatting for Radar-Camera 3D Occupancy Prediction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.21626`
- **前沿分**：72.2 ｜ **relevance**：51.7
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.21626) ｜ [PDF](https://arxiv.org/pdf/2612.21626)

## 摘要

Reliable 3D semantic occupancy prediction is essential for autonomous driving. Despite recent advances in camera-based methods, depth ambiguity and adverse imaging conditions remain challenging, motivating radar-camera fusion to exploit radar's direct range measurements and environmental robustness. However, existing radar-camera occupancy methods primarily focus on multimodal fusion, leaving spatial representations and temporal fusion insufficiently tailored to occupancy prediction. Consequently, representational capacity is allocated according to occupied volume rather than the geometric detail required by scene elements, while temporal fusion either fails to align moving objects or retains only part of the scene. We propose RCGOcc, a Gaussian-based radar-camera framework with Scale-aware Gaussian Splitting (SGS), Multi-Scale Splatting (MSS), and Group-wise Temporal Merging (GTM). SGS and MSS construct a scale-adaptive representation: SGS allocates different numbers of primitives according to object scale, while MSS iteratively applies SGS at progressively finer voxel resolutions and fuses the resulting features across voxel scales. GTM aligns past Gaussians using ego motion and predicted velocities, then merges redundant Gaussians within each scale group into a compact set. RCGOcc achieves state-of-the-art performance on OmniHD-Scenes, outperforming the previous best radar-camera method by +4.4 SC IoU and +4.0 mIoU, and further demonstrates its applicability to conventional radar on Occ3D-nuScenes.

## 笔记（人工维护，生成器不碰）

1. 
