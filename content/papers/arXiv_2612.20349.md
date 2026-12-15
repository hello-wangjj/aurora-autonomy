# UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.20349`
- **前沿分**：82.0 ｜ **relevance**：54.6
- **主题**：感知与多传感器融合、端到端 / VLA 自动驾驶、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-13 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.20349) ｜ [PDF](https://arxiv.org/pdf/2612.20349)

## 摘要

Recent advances in multimodal driving generation enable controllable synthesis of RGB videos and LiDAR sequences. However, maintaining cross-modal geometric agreement while preserving fine LiDAR structure remains challenging. In this paper, we propose UniDriveDreamer2, a geometry-guided dual-stream diffusion framework that jointly generates multi-view RGB videos and LiDAR sequences from a first-frame RGB-LiDAR reference, layout conditions, and ego motion. The framework comprises separate RGB and LiDAR diffusion transformers linked by bidirectional bridges. The RGB branch combines history conditioning with cross-view attention for temporal and surround-view consistency. The LiDAR branch couples metric BEV voxels with a ray-aware temporal VAE and surface-ray decoding to recover sub-voxel geometry and scan structure, while semantic and height-aware layouts provide precise object control. Calibrated projection, depth-guided feature selection, and shared geometric supervision align the two streams during denoising. Furthermore, we conduct extensive experiments on nuScenes and Waymo. Specifically, on nuScenes, UniDriveDreamer2 reduces FID, FVD, JSD, and MMD by 6.41%, 9.88%, 28.21%, and 33.33%, respectively, relative to UniDriveDreamer, while maintaining strong RGB-LiDAR consistency. Our jointly generated data further improve downstream mAP and NDS by 0.31 and 0.16 percentage points, respectively.

## 笔记（人工维护，生成器不碰）

1. 
