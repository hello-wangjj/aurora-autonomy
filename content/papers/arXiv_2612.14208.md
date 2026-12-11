# RGB Anchors, Event Updates: High-Rate Streaming Metric Depth with Geometry Foundation Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14208`
- **前沿分**：60.0 ｜ **relevance**：48.0
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-09 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.14208) ｜ [PDF](https://arxiv.org/pdf/2612.14208)

## 摘要

Metric depth estimation supports autonomous driving and robotic interaction, yet conventional RGB-based predictions are tied to image acquisition, leaving temporal gaps during rapid scene changes. Event streams provide complementary observations between frames, but exploiting them requires preserving the rich geometry priors acquired through RGB pretraining. We introduce a framework that uses events to continuously maintain pretrained RGB metric geometry. At RGB timestamps, a SlowPath establishes temporally stabilized metric anchors and applies gated event residuals to compensate for degraded visual evidence. Between frames, a recurrent FastPath evolves the anchored multi-scale features using incoming events without re-executing the RGB encoder. Both pathways reuse the same metric decoder, unifying spatial correction and temporal updating through constrained residual adaptation, endpoint feature supervision, and cross-rate consistency. Event normalization and explicit time conditioning support heterogeneous cameras and configurable RGB anchor and depth-query rates. A single checkpoint jointly trained on DSEC, M3ED, and EventKitchen outperforms dataset-specific baselines across all three benchmarks. Event compensation further reduces AbsRel by up to 18.3% under combined synthetic darkness and motion blur on DSEC. Qualitative results on self-recorded sequences, obtained without adaptation to the new sensor pair, suggest partial transfer to an unseen RGB-event camera.

## 笔记（人工维护，生成器不碰）

1. 
