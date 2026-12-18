# JEPA-SIM: Render-Free Closed-Loop Driving Simulation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.27831`
- **前沿分**：69.2 ｜ **relevance**：65.8
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-17 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.27831) ｜ [PDF](https://arxiv.org/pdf/2612.27831)

## 摘要

Closed-loop driving simulation requires observations that respond to a driving policy's executed actions. Rendering camera images and re-encoding them incurs repeated computation and can introduce reconstruction artifacts into the policy's inputs. We present JEPA-SIM, a render-free simulator that predicts multi-camera features directly while keeping the downstream driving model frozen. Following the principle of joint-embedding predictive architectures (JEPA), the predictor learns from real-image features produced by the same frozen encoder, conditioned on feature history, executed ego motion, and camera-space agent and map layouts. We train the predictor on its own predicted histories to expose it to accumulated errors during closed-loop rollout. On nuScenes and OpenScene, JEPA-SIM improves open-loop planning consistency over rendering-based simulators, with $10$-$18\times$ faster observation generation on nuScenes and $8$-$26\times$ on OpenScene. In closed-loop autoregressive rollouts against the driving model's real-vehicle trajectories, it achieves the lowest error on six of seven consistency metrics and an $8\times$ observation-generation speedup.

## 笔记（人工维护，生成器不碰）

1. 
