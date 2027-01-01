# SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.46121`
- **前沿分**：81.1 ｜ **relevance**：84.3
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-29 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.46121) ｜ [PDF](https://arxiv.org/pdf/2612.46121)

## 摘要

Temporal modeling is fundamental to end-to-end autonomous driving (E2EAD), enabling the reuse of historical context for consistent planning. Existing methods typically incorporate temporal context through bird's-eye-view (BEV) features or task-specific instance queries. In this paper, we present SimpleAD, a scene-centric and perception-free E2EAD framework that integrates latent scene prediction into a temporal driving policy. SimpleAD encodes the environment into sparse scene tokens with global context, from which a lightweight planning decoder directly predicts future waypoints. This compact design dispenses with explicit perception supervision, reducing annotation costs and inference latency while mitigating cascaded perception errors. For temporal modeling, SimpleAD formulates scene propagation as a predict-update estimation process. An action-conditioned transformer-based scene predictor serves as a latent world model, producing task-relevant priors that directly inform planning at subsequent time steps. A cross-attention temporal encoder then updates these priors with current observations, yielding posterior scene representations for planning and further propagation. Trained solely with camera inputs and expert trajectory supervision, SimpleAD achieves 86.7 PDMS at 86.2 FPS on the large-scale NAVSIM benchmark with a ResNet-34 backbone, demonstrating a favorable balance between planning accuracy and computational efficiency. With a stronger self-supervised backbone, SimpleAD achieves state-of-the-art performance among perception-free methods, outperforming many perception-supervised approaches. On the photorealistic closed-loop benchmark, SimpleAD also matches or surpasses current leading baselines.

## 笔记（人工维护，生成器不碰）

1. 
