# MapMT: Boosting Label Efficiency of Vectorized HD Map Construction via Semi-Supervised Learning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.33195`
- **前沿分**：67.0 ｜ **relevance**：50.1
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-20 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.33195) ｜ [PDF](https://arxiv.org/pdf/2612.33195)

## 摘要

Online HD map construction predicts vectorized map elements from onboard camera images, but supervised training requires costly map annotations. Recent semi-supervised methods exploit unlabeled driving data through task-specific components such as scene reconstruction, temporal refinement, or repeated traversals of the same location. We show that generic semi-supervised learning principles achieve stronger results once they are adapted to vectorized maps. We present MapMT, a mean-teacher framework that combines consistency between clean teacher and strongly augmented student views, masking in image and BEV space, BEV feature consistency, and pseudo-label filtering with a Chamfer-distance NMS, together with a training schedule tailored to the EMA teacher. MapMT requires no architectural changes and applies to the single-shot MapTRv2 and MapQR as well as the temporal StreamMapNet. On Argoverse 2, it consistently improves all three models across all fractions of labeled data, by up to 8.6, 6.4, and 8.7 mAP points, respectively, and increases label efficiency by up to 2.5x. On nuScenes, MapTRv2 with MapMT matches the fully supervised baseline using half the labels and outperforms PseudoMapTrainer, which leverages additional datasets, sensors and models, across the majority of evaluation bins.

## 笔记（人工维护，生成器不碰）

1. 
