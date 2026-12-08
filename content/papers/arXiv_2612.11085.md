# PRISM: Prompt-Queried Rotation-Equivariant Representations for Outdoor Point Cloud Registration under Large Rotations

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.11085`
- **前沿分**：65.7 ｜ **relevance**：34.7
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-07 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.11085) ｜ [PDF](https://arxiv.org/pdf/2612.11085)

## 摘要

Large-rotation outdoor point cloud registration is a critical yet challenging problem for autonomous driving, long-term localization, loop closure, and large-scale mapping, where LiDAR scans may be captured from substantially different viewpoints without a reliable initial pose. In such scenarios, severe rotational discrepancies, sparse long-range geometry, partial overlap, and repetitive outdoor structures jointly make correspondence mining and pose estimation highly unstable. To address these challenges, we propose PRISM, a prompt-queried representation learning framework for robust outdoor point cloud registration under large rotations. PRISM introduces a Prompt-Queried Aggregation module to selectively capture salient intra-patch geometry and construct rotation-aware patch representations. Based on these representations, a Multi-scale Hypothesis Proposer generates pose hypotheses from global, patch, and point levels, combining global geometric consistency with local rotation equivariance. Finally, a Super-Resolution Refinement strategy reconstructs sub-voxel correspondences from original-resolution geometry for high-fidelity pose estimation. Experiments on KITTI and nuScenes demonstrate that PRISM consistently outperforms state-of-the-art methods, with particularly pronounced gains on the large-rotation benchmarks LaRotKITTI and LaRotNuScenes. Code is available at: https://ea510chan.github.io/PRISM.

## 笔记（人工维护，生成器不碰）

1. 
