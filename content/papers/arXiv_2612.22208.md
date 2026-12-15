# KA-VLA: A Kinematics-Aware Vision-Language-Action Model for Cross-Embodiment Transfer

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22208`
- **前沿分**：60.5 ｜ **relevance**：48.1
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-14 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.22208) ｜ [PDF](https://arxiv.org/pdf/2612.22208)

## 摘要

Learning from diverse robot embodiments requires VLA models to capture both shared manipulation skills and embodiment-specific kinematics, making effective representations of robot structure important for policy learning and cross-embodiment generalization. We propose KA-VLA, a kinematics-aware vision-language-action model that explicitly conditions action generation on robot morphology. At its core is a structure encoder that uses the Product-of-Exponentials (POE) formulation to encode diverse robot kinematics in a shared latent space. Pretrained on synthetic embodiments with forward and inverse kinematics objectives, the encoder learns structural representations that are combined with joint states to form joint-level kinematic tokens. These tokens provide explicit structural and state information alongside visual and language inputs, enabling the policy to incorporate the target robot's kinematics without target-policy fine-tuning. The learned representation generalizes to unseen robot morphologies. On X-RoboTwin, KA-VLA raises held-out-target success from 54.3% to 64.3%, exceeding a baseline trained with target-robot demonstrations (60.0%). Multi-embodiment mid-training further increases success to 68.6%, demonstrating the benefit of broader robot experience.

## 笔记（人工维护，生成器不碰）

1. 
