# ELiCv2: Learned LiDAR Geometry Compression under Real-Time Embedded Constraints

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.04174`
- **前沿分**：66.7 ｜ **relevance**：50.0
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-11-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.04174) ｜ [PDF](https://arxiv.org/pdf/2611.04174)

## 摘要

Improving learned LiDAR compression increasingly relies on heavier inference, making it harder to meet the constraints of real-time embedded systems. We present ELiCv2, which removes two sources of redundant computation in progressive coding. Its discrete entropy interface selects a precomputed integer CDF instead of materializing one from a per-voxel distribution, while its occupancy-driven kernel-map builder derives finer-level sparse-convolution kernel-maps directly from the decoded hierarchy, eliminating coordinate-based neighbor search. ELiCv2 reinvests the recovered computation budget in lightweight ego-motion-aware temporal conditioning that gathers local occupancy context from the aligned previous reconstruction. On four LiDAR datasets and an NVIDIA Jetson Thor, ELiCv2 achieves a mean BD-rate reduction of 30.97% over G-PCC with channel width C=32 while sustaining the 20Hz nuScenes capture rate. Increasing the channel width to C=64 improves the mean reduction to 35.22%.

## 笔记（人工维护，生成器不碰）

1. 
