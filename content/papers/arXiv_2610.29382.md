# RadioDreamer: A World Model for Radio Map Forecasting and Imagination-Based Optimization

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.29382`
- **前沿分**：66.6 ｜ **relevance**：65.0
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-10-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2610.29382) ｜ [PDF](https://arxiv.org/pdf/2610.29382)

## 摘要

Radio maps characterize the spatial distribution of wireless conditions and are fundamental to network planning and optimization. However, existing learning-based methods reconstruct isolated radio-map snapshots and do not model how network actions drive the evolution of the radio environment. In this paper, we present RadioDreamer, a two-stage world model that unifies action-conditioned radio-map forecasting and imagination-based network optimization within a latent space. To learn causal environmental transitions from sequential interactions, we introduce a structured spatio-temporal transformer backbone coupled with dynamic-region supervision, enabling accurate modeling of action-sensitive areas. Second, rather than relying on conventional physical trial-and-error, RadioDreamer establishes a general planning paradigm that generates counterfactual latent trajectories to evaluate and optimize long-horizon network parameter configurations. Experiments show that RadioDreamer improves both multi-step rollout forecasting and closed-loop network optimization. It reduces full-map forecasting error by 25.2% on average and achieves approximately 80% accuracy in predicting the evolution direction of radio signals. More importantly, for long-horizon network configuration, imagination-based planning surpasses model-free policies optimized directly on radio-map observations by 8.8% in accumulated return.

## 笔记（人工维护，生成器不碰）

1. 
