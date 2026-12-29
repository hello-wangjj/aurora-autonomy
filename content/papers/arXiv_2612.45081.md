# ST-JEPA: JEPA-Enhanced Temporal Scene-Trajectory Representation Learning for End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.45081`
- **前沿分**：75.3 ｜ **relevance**：67.6
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.45081) ｜ [PDF](https://arxiv.org/pdf/2612.45081)

## 摘要

End-to-end autonomous driving requires compact representations that preserve planning-relevant spatial and temporal context. Recent ViT-based E2E planners often introduce trajectory queries only after visual feature extraction, which limits the interaction between planning intent and visual representation learning during encoding. In compact-token variants, scene tokens typically receive auxiliary supervision without direct self-supervision on their latent representations. To address these limitations, we present ST-JEPA, a temporal scene-trajectory representation learning framework with two key designs: scene-trajectory encoding and JEPA-enhanced representation learning. First, ST-JEPA injects camera-aware scene tokens and ego-conditioned trajectory tokens directly into the visual encoder, enabling them to interact with image patches throughout feature extraction. Interleaved temporal global-register attention further aggregates cross-frame context and propagates the updated representations through subsequent backbone blocks. Second, ST-JEPA uses two complementary mechanisms for joint-embedding predictive learning. An online scene-trajectory JEPA objective predicts compact scene and trajectory representations from masked observations, using targets produced by an EMA teacher from unmasked inputs. This training-only objective provides latent self-supervision directly at the compact planning bottleneck. In parallel, we adapt JEPA pretraining to driving videos, project the resulting spatiotemporal latent features into the token space, and fuse them with the native scene representation in the planner's memory. ST-JEPA achieves state-of-the-art performance on NAVSIM-v1, NAVSIM-v2, and the closed-loop HUGSIM benchmark, with systematic ablations validating the benefits of scene-trajectory encoding, temporal interaction, and JEPA-based representation learning. We will release the code.

## 笔记（人工维护，生成器不碰）

1. 
