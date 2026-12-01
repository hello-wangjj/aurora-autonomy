# GAMMA: Gaussian Mixture Model Autoencoder for LiDAR Reconstruction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.40139`
- **前沿分**：66.4 ｜ **relevance**：49.9
- **主题**：感知与多传感器融合
- **发布**：2026-11-29 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.40139) ｜ [PDF](https://arxiv.org/pdf/2611.40139)

## 摘要

Accurate 3D geometric understanding is essential for autonomous navigation, yet raw LiDAR scans are sparse, irregularly sampled, and sensor-dependent. Furthermore, standard voxel-based encoders discard sub-voxel geometry and degrade under changes in beam density. We present GAMMA (Gaussian Mixture Model Autoencoder for LiDAR Reconstruction), a lightweight (1.4 M parameters) framework that encodes each scan into a latent volume and decodes continuous sub-voxel geometry in a single feed-forward pass at 20 FPS. A multi-scale GMM decoder predicts explicit mixture parameters, while occupancy-aware initialization and an exponential geometric-loss curriculum stabilize end-to-end training. Evaluated on the 64-beam View of Delft (VoD) dataset, GAMMA achieves F1@20 cm = 0.980 and L2 CD = 0.0131 m2. At the map level, pose-fused GAMMA predictions reach F1@20 cm = 94.93%, compared with 87.39% for SHINE-Mapping with a 20 cm leaf resolution, while providing a 62.8x speedup and reducing peak GPU memory and map storage by more than an order of magnitude. Finally, zero-shot evaluation confirms that the learned geometric prior transfers without fine-tuning across unseen 32-, 64-, and 128-beam LiDAR configurations, as well as to 4D radar (F1@20 cm up to 0.871) despite an 86.9x point-density gap.

## 笔记（人工维护，生成器不碰）

1. 
