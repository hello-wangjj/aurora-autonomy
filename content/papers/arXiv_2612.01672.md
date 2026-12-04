# AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.01672`
- **前沿分**：72.6 ｜ **relevance**：51.8
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-01 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.01672) ｜ [PDF](https://arxiv.org/pdf/2612.01672)

## 摘要

Three-dimensional semantic occupancy provides a structured representation of scene geometry, free space, and unobserved regions, offering a promising foundation for unmanned aerial vehicle (UAV) motion planning. However, onboard sensors provide only partial observations, motivating generative models that learn the spatiotemporal distribution of aerial occupancy as a foundation for future predictive world models. Existing 4D occupancy generation methods target autonomous driving, whose planar motion and constrained viewpoints differ from aerial environments. To address this gap, we introduce AeroOcc, a benchmark and geometry-aware framework for unconditional aerial 4D semantic occupancy generation. AeroOcc contains 41,497 frames from 431 flight episodes across 11 simulated environments, represented as 64*64*32 semantic occupancy grids with explicit free and unknown states. To address the limitations of fixed HexPlane feature fusion under spatially heterogeneous aerial observations, we propose Geometry-Adaptive Explicit Spatial Synthesis (GA-ESS), which adaptively modulates spatial plane features to improve semantic occupancy reconstruction. To enhance geometric interactions during latent diffusion, we introduce a 4D Geometric Anchor that explicitly establishes correspondence among factorized plane tokens through shared space-time coordinates. A complementary Vertical-Motion Bridge models self-predicted vertical displacement without external motion conditions. Extensive experiments demonstrate a 4.07-percentage-point improvement in masked semantic reconstruction mIoU (59.80% to 63.87%) and a 38.1% reduction in generative FID (85.48 to 52.95) over a retrained baseline.

## 笔记（人工维护，生成器不碰）

1. 
