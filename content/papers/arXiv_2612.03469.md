# Efficient Multi-View 3D Perception by Dynamic Layer Selection (DLS3D)

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03469`
- **前沿分**：70.4 ｜ **relevance**：66.1
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-02 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.03469) ｜ [PDF](https://arxiv.org/pdf/2612.03469)

## 摘要

Multi-view three-dimensional (3D) perception plays a central role in robotics and automated driving. In automated driving systems, it includes core 3D tasks such as 3D object detection and bird's-eye-view (BEV) semantic segmentation. Recent multi-view 3D perception methods increasingly adopt large-scale pre-trained vision transformer (ViT)-based foundation models as backbones for image feature extraction, but their high computational complexity limits deployment. To address this problem, state-of-the-art (SOTA) methods for efficient 3D perception employ various token selection strategies during training and inference to reduce the input sequence length for the ViT backbone layers. However, these strategies provide limited efficiency gains, as all layers of the ViT backbone are retained during inference. To further improve efficiency, we look beyond token-level reduction and analyze the learned feature representations across ViT backbone layers, revealing substantial layer-wise redundancies. Accordingly, in this work, we propose a similarity-aware dynamic layer selection method \texttt{DLS3D} that selects task-relevant layers during inference to accelerate multi-view 3D perception methods. For multi-view 3D object detection, across three methods, \texttt{DLS3D} decreases active parameters by $34\%\ldots42\%$, GFLOPs by $9\%\ldots22\%$, and inference latency (on an \texttt{NVIDIA-GV100} GPU) by $19\%\ldots22\%$ across NuScenes and Argoverse 2 datasets, while being on-par with SOTA token selection methods w.r.t.\ typical metrics. Similarly, for BEV segmentation, it decreases active parameters by $27\%$ and inference latency by $24\%$ on NuScenes, while being on-par w.r.t.\ mean intersection over union.

## 笔记（人工维护，生成器不碰）

1. 
