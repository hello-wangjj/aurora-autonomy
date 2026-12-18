# GMWorld: Geometry-Aware Multimodal Generation for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28461`
- **前沿分**：70.5 ｜ **relevance**：51.1
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-17 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.28461) ｜ [PDF](https://arxiv.org/pdf/2612.28461)

## 摘要

Joint camera and LiDAR generation supports data augmentation and simulation-based testing for autonomous driving. Existing cascaded methods rely on intermediate outputs. Although single-stage generation avoids this, cross-modal correspondence remains ambiguous due to differences in sensor projection and sampling. Moreover, existing single-modal fidelity metrics do not capture cross-modal geometric consistency. To this end, we propose GMWorld, a geometry-aware framework for multimodal generation. To establish cross-modal geometric correspondence, we introduce a Ray Geometry Prior (RGP) to construct geometric candidates and employ Bidirectional Geometric Interaction (BGI) to select and transfer complementary information. Reliability-aware Geometric Refinement (RGR) further adjusts candidate weights and modulates message strength during training. Besides, we introduce X-Metric, an evaluation suite that quantifies cross-modal geometric consistency in terms of regional distributions, boundary alignment, local range ordering, and pointwise range consistency. On nuScenes, GMWorld achieves an FID/FVD of 2.72/8.83 for video generation, an MMD/JSD of $0.13 \times 10^{-4}$/0.027 for point-cloud generation, and an aggregate cross-modal consistency score (XMC) of 75.83. The generated data also improve downstream perception, highlighting GMWorld's potential for data generation in driving simulators.

## 笔记（人工维护，生成器不碰）

1. 
