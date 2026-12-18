# Objectness-Guided Adaptive Patch Tokenization for Efficient 3D Object Detection and Tracking

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28607`
- **前沿分**：66.3 ｜ **relevance**：64.9
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-17 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.28607) ｜ [PDF](https://arxiv.org/pdf/2612.28607)

## 摘要

Fast and accurate 3D object detection and tracking are essential for autonomous driving. Recent camera-based methods benefit from large pretrained vision transformers (ViTs) and high-resolution inputs, but their computational cost introduces substantial inference latency. We propose FocusFormer3D, which improves the accuracy-latency trade-off through objectness-guided adaptive tokenization. A learned objectness heatmap guides an adaptive quadtree patching scheme, allocating fine patches to object regions and coarse patches to context and background. This allocation preserves fine spatial detail around objects while reducing the number of tokens processed by the ViT. Extensive evaluations on nuScenes and Argoverse 2 show that FocusFormer3D benefits from high-resolution inputs while maintaining low inference latency, achieving competitive performance at a fraction of the computational cost of a standard ViT. Compared to state-of-the-art token compression methods, FocusFormer3D shifts the Pareto front towards faster and more accurate models. We make the code and pretrained models available at https://focusformer3d.cs.uni-freiburg.de .

## 笔记（人工维护，生成器不碰）

1. 
