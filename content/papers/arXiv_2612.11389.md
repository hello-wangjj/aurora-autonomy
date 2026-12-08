# Just Point Transformers

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.11389`
- **前沿分**：75.4 ｜ **relevance**：52.6
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-07 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.11389) ｜ [PDF](https://arxiv.org/pdf/2612.11389)

## 摘要

Point cloud Transformers achieve strong performance but often rely on specialized spatial data structures, sparse convolutions, and multiscale backbones. We present Just Point Transformers (JPT), a flat Transformer backbone with fixed spatial resolution and channel width, built from standard attention and tensor operations. We aggregate local geometry with progressive patch projections and use cross-attention to reduce the number of tokens processed by the Transformer. A single z-order serialization supports both patch projection and attention, while axial 3D rotary positional encoding captures relative geometry without sparse convolutions. We evaluate JPT on indoor and outdoor benchmarks for semantic segmentation, instance segmentation, and object detection. JPT achieves state-of-the-art segmentation performance on larger datasets with tens of thousands of training samples, including Waymo, nuScenes, and Structured3D. It remains competitive on smaller datasets with around 1k training samples, such as ScanNet and ScanNet200. These results demonstrate that a simple 3D Transformer can deliver strong performance across diverse point cloud understanding tasks. Our code and models are available at https://github.com/octree-nn/jpt.

## 笔记（人工维护，生成器不碰）

1. 
