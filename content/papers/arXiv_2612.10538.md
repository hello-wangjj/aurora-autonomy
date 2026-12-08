# LoRa-MOS: Density-Decay-Robust LiDAR Moving Object Segmentation via Logarithmic Spatial Representation and Range-Balanced Learning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10538`
- **前沿分**：64.2 ｜ **relevance**：64.3
- **主题**：感知与多传感器融合
- **发布**：2026-12-07 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.10538) ｜ [PDF](https://arxiv.org/pdf/2612.10538)

## 摘要

Moving object segmentation (MOS) is a fundamental component for safety in LiDAR-based autonomous driving. However, the performance of existing MOS frameworks drops sharply with distance, mainly due to the inverse-square decay of LiDAR point density and the near-field bias of standard training pipelines. Conventional bird's eye view (BEV) representations amplify this by allocating spatial resolution uniformly, leaving far-field regions severely under-represented. We propose LoRa-MOS, a far-field robust MOS framework that addresses these limitations through three complementary strategies. First, we introduce a logarithmic BEV projection that mitigates radial density decay by redistributing points to balance density across varying ranges for consistent feature extraction. Second, a range-balanced learning strategy prevents optimization from being dominated by dense near-field points. Third, we adopt a dual-branch semantic guidance scheme that couples a range-view movable predictor with a BEV moving predictor to exploit their complementary strengths. Extensive distance-stratified experiments show that LoRa-MOS achieves substantial far-field gains while maintaining competitive near-field IoU and real-time inference speed.

## 笔记（人工维护，生成器不碰）

1. 
