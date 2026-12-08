# Multi-Observer Assessment of Driving Behavior for Cooperative Traffic Safety

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10035`
- **前沿分**：63.3 ｜ **relevance**：34.0
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-06 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.10035) ｜ [PDF](https://arxiv.org/pdf/2612.10035)

## 摘要

Assessing the behavior of surrounding vehicles is essential for safe maneuvering in connected traffic, yet existing approaches often rely on coarse behavioral categories and assessments from individual observers. This paper presents PeerLens, a multi-observer framework that assigns a continuous behavior score in (0,1] to each vehicle based on kinematic information observable to neighboring vehicles. Each observer extracts five behavioral features, selected from a survey of 225 road users, and uses observation windows that adapt to local congestion. A Self-Organizing Map (SOM) discovers behavioral patterns, and the Kullback-Leibler divergence between each pattern and an evolving safe-driving reference is used to derive behavioral scores. A cloud-based aggregation mechanism combines scores reported by multiple observers, accounting for monitoring duration, observer credibility, and proximity, to maintain persistent vehicle ratings. Evaluated on NGSIM US-101, WUT-NGSIM, and a modified Waymo Open Dataset, PeerLens achieves 82-85% accuracy and macro-F1 in three-level risk classification. With observer-report corruption under 20%, PeerLens aggregation limits accuracy degradation to 0.3 to 0.4 percentage points. PeerLens offers continuous, multi-observer assessment of driving behavior to inform risk-aware cooperative maneuvering and traffic management.

## 笔记（人工维护，生成器不碰）

1. 
