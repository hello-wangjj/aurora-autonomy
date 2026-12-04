# CAMEO: Context-Aware Multimodal End-to-End Optimal Control

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05069`
- **前沿分**：73.3 ｜ **relevance**：67.0
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.05069) ｜ [PDF](https://arxiv.org/pdf/2612.05069)

## 摘要

This paper proposes Context-Aware Multimodal End-to-End Optimal Control (CAMEO), a framework that learns task objective functions from demonstrations while embedding them within a model-based solver that rigidly preserves analytical system dynamics and explicit constraints. The learned objective evaluates trajectories conditioned on visual observations, task context, and system information. Sampling-Based Optimization generates control sequences through model rollouts and objective evaluations, avoiding repeated differentiation of the multimodal objective during trajectory optimization. To train the objective end-to-end, we develop a Gradient Generator that efficiently computes analytical trajectory gradients without Hessian computations or a control-Hessian invertibility requirement. The proposed framework is validated on the LIBERO benchmark and the Waymo Open Dataset. The run-time inference frequency is 27.6 Hz for manipulation and 221 Hz for autonomous driving. The experiments also demonstrate zero-shot adaptability to varying constraints and obstacle avoidance without retraining.

## 笔记（人工维护，生成器不碰）

1. 
