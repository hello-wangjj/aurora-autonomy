# Lord of the Rigs: One Tokenizer to Drive Them All

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.09726`
- **前沿分**：71.6 ｜ **relevance**：66.5
- **主题**：感知与多传感器融合、端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-06 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.09726) ｜ [PDF](https://arxiv.org/pdf/2612.09726)

## 摘要

Vision-centric autonomous driving models are typically developed for fixed camera configurations, limiting their generalization to vehicles with different camera rigs. Existing geometry-based approaches rely on explicit spatial representations that constrain architectural scalability, while geometry-agnostic models often struggle with camera variations. We introduce LoRD, a scalable transformer-based scene tokenizer that encodes arbitrary camera configurations into a fixed-size set of latent tokens. LoRD operates on canonical virtual cameras to improve robustness to intrinsic variations . We pretrain it by combining geometry-aware pretraining with camera-rig augmentation to learn spatially grounded representations without explicit geometric transformations at inference. Our experiments demonstrate that LoRD significantly improves cross-rig generalization across three distinct downstream tasks: 3D object detection, BEV vehicle segmentation, and end-to-end trajectory planning, on real-world and synthetic datasets. The code is available at https://github.com/valeoai/lord.

## 笔记（人工维护，生成器不碰）

1. 
