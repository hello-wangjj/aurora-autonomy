# LiRA-Merge: Online Model Merging for Test-Time Modality Rebalancing in LiDAR-RADAR 3D Detection

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.21097`
- **前沿分**：61.8 ｜ **relevance**：48.5
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-13 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.21097) ｜ [PDF](https://arxiv.org/pdf/2612.21097)

## 摘要

LiDAR-RADAR 3D detectors typically learn a fixed fusion strategy, yet deployment conditions can substantially alter sensor reliability. Adverse weather changes the relative usefulness of LiDAR and RADAR while both remain available, whereas sensor failure can remove one modality entirely. Existing online test-time adaptation (TTA) and model-merging methods can mitigate distribution shifts but often remain vulnerable to adverse weather and complete modality loss. We introduce LiRA-Merge, which performs online TTA by merging source-derived task vectors that encode different modality-reliance patterns. Rather than freely updating detector parameters, LiRA-Merge restricts adaptation to the directions spanned by these modality-reliance task vectors in the cross-modal interaction and detection-head layers and optimizes only their merging weights using entropy minimization. LiRA-Merge further routes batch-normalization statistics and coefficient initialization according to the available sensors. This structured update rebalances LiDAR-RADAR reliance online while reducing the instability and computational cost of unconstrained parameter-space adaptation. We evaluate clear-to-adverse weather shifts on K-RADAR and complete LiDAR or RADAR loss across K-RADAR, View of Delft, and nuScenes. Across these settings, LiRA-Merge achieves strong performance under adverse conditions while maintaining robustness to missing modalities. It also operates efficiently in an online setting, requiring substantially less time than competing methods.

## 笔记（人工维护，生成器不碰）

1. 
