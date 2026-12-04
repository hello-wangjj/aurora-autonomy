# DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.06007`
- **前沿分**：79.2 ｜ **relevance**：68.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.06007) ｜ [PDF](https://arxiv.org/pdf/2612.06007)

## 摘要

High-resolution images and multi-view, multi-frame observations impose substantial inference costs on vision-language-action models for autonomous driving. Reducing these costs through visual token compression requires preserving planning-relevant information about traffic participants and drivable space, which involves two coupled decisions: how to select representative tokens and how to assign and aggregate source patches around them. To address this challenge, we introduce DriveZip, a geometry- and semantics-guided compression framework that operates within the vision transformer to reduce computation in subsequent visual blocks and the language model. For representative selection, DriveZip combines predicted actor and road support with visual diversity to prioritize driving-relevant regions while maintaining visual coverage. To construct informative representations around the selected tokens, it complements image-plane proximity with predicted relative depth for patch grouping and learns aggregation weights under the trajectory planning objective. At 10% post-compression token retention, DriveZip achieves the lowest average collision rates among the evaluated compression methods on both nuScenes planners. On NAVSIM, it achieves a Predictive Driver Model Score of 87.55, exceeding the strongest compression baseline by 3.28 points and retaining 95.2% of the uncompressed planner's score. On the evaluated NeuroNCAP rollouts, DriveZip obtains mean and macro scores of 2.22 and 2.07, compared with 2.14 and 2.02 for the uncompressed planner. Alongside these planning results, DriveZip delivers end-to-end speedups of $1.32$--$1.64\times$ across four inference configurations, including $1.40\times$ under SGLang compared with $1.18\times$ for the fastest compression baseline.

## 笔记（人工维护，生成器不碰）

1. 
