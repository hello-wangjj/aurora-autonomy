# STaR: Learning Radar Semantic Occupancy with Spatially Grounded Temporal Aggregation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.27906`
- **前沿分**：82.6 ｜ **relevance**：54.8
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-17 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.27906) ｜ [PDF](https://arxiv.org/pdf/2612.27906)

## 摘要

Radar-based semantic occupancy prediction enables dense scene understanding under adverse illumination and weather conditions. However, sparse radar observations provide incomplete information about surrounding objects and surfaces. We present STaR, a spatially grounded temporal aggregation framework that integrates information from successive radar observations for semantic occupancy prediction. STaR maintains an ego-motion-aligned recurrent BEV representation, progressively incorporating historical information through a learned gated update. When cameras are available, features of an adapted vision foundation model provide complementary semantic information. Experiments on nuScenes Occupancy and OmniHD Scenes datasets demonstrate improvements in geometric and semantic occupancy performance over existing methods in both radar-only and radar-camera settings. Temporal aggregation also improves the robustness to missing and degraded radar observations. Experiments on NVIDIA Jetson platforms demonstrate that STaR supports real-time inference at the evaluated operating rate.

## 笔记（人工维护，生成器不碰）

1. 
