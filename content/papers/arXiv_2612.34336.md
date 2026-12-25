# StateVLA: Persistent 3D State Learning for Geometry-Grounded Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34336`
- **前沿分**：61.5 ｜ **relevance**：48.4
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-21 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.34336) ｜ [PDF](https://arxiv.org/pdf/2612.34336)

## 摘要

Recent advances in Vision-Language-Action (VLA) models have enabled robotic agents to integrate multimodal understanding with precise action execution. However, existing 3D VLA models rarely preserve metric geometry throughout policy inference. Point clouds serve mainly to render multi-view images, after which reasoning proceeds over RGB tokens, leaving a geometry bottleneck between 3D perception and action prediction. We propose StateVLA, a geometry-grounded VLA model that bridges this gap with a persistent 3D state interface. From calibrated multi-view RGB-D observations, StateVLA lifts vision-language features onto a fused point cloud and enriches them with hierarchical geometric structure. Semantics therefore remain attached to their metric supports. Since task identity and scene geometry transform differently under camera and object motion, this state is factorized into camera-invariant task tokens and an SE(3)-equivariant geometric field, enabling robust task identification and transformation-consistent action grounding. A coarse-to-fine point-action decoder then grounds the target in the global metric workspace and refines the end-effector pose from waypoint-centered geometry. As a result, where to act and how to act follow from a single geometric representation rather than from image-plane projection. StateVLA establishes new state-of-the-art success rates across three benchmarks and real-robot deployment, improving robustness to viewpoint changes and generalization to unseen tasks. Code is available at https://github.com/peacelwh/StateVLA.

## 笔记（人工维护，生成器不碰）

1. 
