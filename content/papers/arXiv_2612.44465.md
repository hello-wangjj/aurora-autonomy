# CAPO: Real-World Reinforcement Learning for VLA via Corrective Adjoint Policy Optimization

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.44465`
- **前沿分**：64.8 ｜ **relevance**：79.4
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.44465) ｜ [PDF](https://arxiv.org/pdf/2612.44465)

## 摘要

Human-in-the-Loop Reinforcement Learning (HiL-RL) offers a practical route for adapting Vision-Language-Action (VLA) models through real-world interaction guided by human interventions. Yet effectively leveraging these interventions remains challenging, their corrective signals must first support informative value learning and then be translated into effective updates of the VLA's multi-step flow policy. To address these challenges, we propose Corrective Adjoint Policy Optimization (CAPO), a real-world RL framework that couples Corrective Value Learning (CVL) with Adjoint-based Policy Optimization (APO). Specifically, CVL exploits human corrections both to learn action values from their observed outcomes and to provide comparative supervision against rejected policy proposals. Guided by the learned critic, APO propagates action-value gradients along the VLA's native flow trajectories and converts them into local policy updates, while preserving the original deployment sampler. Across six real-world manipulation tasks, CAPO achieves the highest mean autonomous success of 93.3% and the lowest intervention rate among the evaluated methods.

## 笔记（人工维护，生成器不碰）

1. 
