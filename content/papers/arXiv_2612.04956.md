# OWA-LAD: Open-World Agentic Component Modeling for Training-Free Logical Anomaly Detection

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.04956`
- **前沿分**：68.7 ｜ **relevance**：50.6
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.04956) ｜ [PDF](https://arxiv.org/pdf/2612.04956)

## 摘要

Industrial anomaly detection requires identifying both structural defects and violations of product composition. Existing component-aware methods often rely on predefined vocabularies, mask annotations, or product-specific rules, hindering adaptation to new products. We propose OWA-LAD, an agentic open-world framework for training-free logical and structural anomaly detection. Given normal images of a new product, OWA-LAD autonomously discovers semantically meaningful fine-grained components and constructs pixel-level masks. Closed-loop self-refinement combines semantic verification with generative visual grounding to obtain reliable seeds, while video-based cross-image mask propagation builds reusable frozen reference queues. Component-aware anomaly modeling then combines appearance, quantity, and spatial occupancy, without training neural networks on target data or invoking MLLMs at test time. On MVTec LOCO AD, OWA-LAD outperforms state-of-the-art training-free methods in logical anomaly detection. Results on MVTec AD and VisA further show that this capability is achieved while retaining competitive performance on conventional structural anomalies. On the logical anomaly benchmark VID-AD, it achieves 90.52% mean image-level AUROC and ranks first under all five capture conditions. The code will be made publicly available.

## 笔记（人工维护，生成器不碰）

1. 
