# StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05243`
- **前沿分**：74.3 ｜ **relevance**：52.3
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.05243) ｜ [PDF](https://arxiv.org/pdf/2612.05243)

## 摘要

Vision-based 4D occupancy forecasting provides future scene states for autonomous-driving planning. Existing methods typically predict discrete future frames through latent transition or motion propagation, making them sensitive to accumulated errors and fixed output timestamps. We propose StreamOcc, a direct 4D field modeling framework that represents the forecasting interval using structured 4D Gaussian primitives. Historical multi-view image features and the current ego state are used to iteratively refine Gaussian queries and anchors, forming a unified spatio-temporal field. Semantic occupancy at multiple target timestamps can then be sampled independently and in parallel without autoregressive rollout. The refined ego-state representation also supports future trajectory prediction. Experiments on Occ3D-nuScenes show that StreamOcc achieves the best average semantic mIoU among the compared methods, strong motion planning performance, and an inference speed of 8.0 FPS.

## 笔记（人工维护，生成器不碰）

1. 
