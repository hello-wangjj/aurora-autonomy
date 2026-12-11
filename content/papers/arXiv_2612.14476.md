# Wireless World Model Toward AI-Native Air Interfaces: A Multimodal Foundation Model forGeneralizable Physical-Layer Intelligence

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14476`
- **前沿分**：69.4 ｜ **relevance**：50.8
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-09 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.14476) ｜ [PDF](https://arxiv.org/pdf/2612.14476)

## 摘要

Existing data-driven physical-layer methods often show limited generalization across different scenarios. Most primarily learn the statistical dependencies present in channel state information (CSI) and cannot explicitly model how user mobility through the propagation geometry drives channel dynamics. This paper presents the Wireless World Model (WWM), a multimodal foundation model that jointly encodes CSI, user trajectories, and point clouds. The WWM combines a multimodal mixture-of-experts (MMoE) encoder with a Joint-Embedding Predictive Architecture (JEPA) to predict latent representations of masked multimodal tokens. This objective is designed to suppress nuisance variations not explained by geometry and motion while emphasizing factors shared across the three modalities, steering WWM toward geometry- and mobility-dependent channel dynamics. To mitigate representation collapse, we develop electromagnetic sketched isotropic Gaussian regularization (EM-SIGReg). EM-SIGReg whitens latent temporal states with a propagation-dependent electromagnetic kernel, thereby aligning latent temporal statistics with the corresponding propagation conditions. We further use dense predictive loss and deep self-supervision to preserve fine-grained spatial and temporal structure. Pretrained on a large ray-traced multimodal dataset, WWM supports channel prediction, CSI feedback, beam prediction, localization, and wireless environment reconstruction. Across these tasks, WWM achieves state-of-the-art performance and generalizes well to unseen channel environments, velocities, and frequencies. These results suggest that WWM can serve as a common backbone for AI-native air interfaces, in which AI is fundamentally integrated into core physical-layer functions.

## 笔记（人工维护，生成器不碰）

1. 
