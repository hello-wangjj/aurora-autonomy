# RoadSplat: Feed-forward Road Surface Reconstruction with Meshgrid Gaussian

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10383`
- **前沿分**：64.5 ｜ **relevance**：34.4
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-07 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.10383) ｜ [PDF](https://arxiv.org/pdf/2612.10383)

## 摘要

Accurate 3D road reconstruction is crucial for autonomous driving. Recent 3D Gaussian Splatting (3DGS) methods achieve high-fidelity rendering but rely on time-consuming per-scene optimization. Feed-forward architectures bypass this bottleneck but predict unconstrained primitives, causing severe geometric fragmentation on texture-less asphalt. To resolve this, we propose RoadSplat, an optimization-free, feed-forward 3DGS framework. RoadSplat introduces a strong geometric prior by anchoring Gaussian primitives to a trajectory-guided reference meshgrid. Furthermore, a height-adaptive pillar sampling mechanism lifts multi-view features into a structured Bird's-Eye-View (BEV) representation. This design robustly recovers the true 3D topology and decodes physical attributes in a single forward pass. Extensive experiments on large-scale datasets demonstrate that RoadSplat achieves state-of-the-art rendering fidelity and geometric consistency. By eliminating per-scene optimization, our method delivers a superior accuracy-efficiency trade-off while simultaneously outputting accurate 2D semantic maps. Our project page is at https://zackh2002.github.io/RoadSplat_HomePage/

## 笔记（人工维护，生成器不碰）

1. 
