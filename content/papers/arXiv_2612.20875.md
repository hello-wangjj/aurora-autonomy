# Fast World Models Without Losing Sight of Objects

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.20875`
- **前沿分**：65.7 ｜ **relevance**：49.7
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-13 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.20875) ｜ [PDF](https://arxiv.org/pdf/2612.20875)

## 摘要

Latent world models built on Joint-Embedding Predictive Architectures (JEPAs) let embodied agents plan directly in a learned feature space, but current designs trade planning speed against object-level detail. Object-centric models keep objects separate, but plan slowly and blur boundaries on coarse patch grids; holistic models plan quickly, but lose objects under occlusion. We show that this trade-off is not inherent, because the two limits arise at separate stages that require different inductive biases. Perception on continuous images needs local spatial precision and multi-scale detail to separate objects from occluders, whereas dynamics and planning over unordered objects benefit from relational attention over compact states. We introduce StreamST-WM, an object-centric world model built around this separation. A feature-pyramid tokenizer follows each object as a pixel-aligned tube and summarizes it into a compact appearance-and-geometry token; a factorized predictor forecasts the whole planning horizon in one pass and matches slots directly on the GPU. Trained offline with simulator masks or prompt-free SAM 2 pseudo-masks, the model runs from raw RGB video alone at test time. Across occluded 2D manipulation, 3D multi-object rollouts, and complex video discovery on a consumer GPU, StreamST-WM plans roughly 30 times faster than a slot-based JEPA baseline and improves closed-loop occluded control over mask-free and same-supervision baselines. Single-factor controls confirm that compact tokens and single-pass prediction drive the speed, while the pyramid tokenizer cuts occluded pose error sixfold and makes the model nine times smaller than a matched ViT control.

## 笔记（人工维护，生成器不碰）

1. 
