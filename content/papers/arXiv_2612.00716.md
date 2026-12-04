# EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.00716`
- **前沿分**：75.7 ｜ **relevance**：67.7
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-01 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.00716) ｜ [PDF](https://arxiv.org/pdf/2612.00716)

## 摘要

Occupancy-based world models connect three-dimensional scene understanding with future prediction and planning for autonomous driving. Current methods have two limitations: limited perception quality leaves scene initialization incomplete, while the lack of explicit local rigidity constraints permits structural drift during prediction. We propose EvoGauss a multimodal structured Gaussian evolution world model that addresses scene initialization and predictive consistency within a unified framework. EvoGauss reuses semantic Gaussians and encoder features from camera--LiDAR perception, then recurrently evolves scene geometry and semantics together with ego-trajectory prediction. We further design a local consistency training objective that penalizes relative-distance changes within reliable source neighborhoods while allowing common translation and rotation. On Occ3D-nuScenes, EvoGauss achieves state-of-the-art performance among the compared sensor-input world models, with 33.54\% mean mIoU and 57.38\% mean IoU over 1/2/3\,s under camera-mask evaluation at 9.21 FPS on a single RTX 4090.

## 笔记（人工维护，生成器不碰）

1. 
