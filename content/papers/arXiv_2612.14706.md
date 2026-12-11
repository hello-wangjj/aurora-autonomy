# Data-Driven Predictive Control for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14706`
- **前沿分**：70.4 ｜ **relevance**：51.1
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-09 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.14706) ｜ [PDF](https://arxiv.org/pdf/2612.14706)

## 摘要

Data-driven predictive control (DPC) optimises a system's behaviour directly from measured input--output trajectories without relying on an explicit state-space model. This property is attractive for autonomous driving, where accurate models can be difficult to obtain across operating conditions. In practice, however, more data improves prediction quality at the cost of a larger optimisation problem, creating a tension between tracking accuracy and real-time feasibility. We complement the standard DPC formulation with a set of practical design choices that substantially affect numerical robustness and closed-loop performance in practice. We apply DPC to trajectory tracking on a scaled autonomous vehicle and investigate the trade-off between dataset size, tracking accuracy, and computational effort by varying the number of trajectories through random sampling. A model-based MPC controller using a known kinematic bicycle model serves as a baseline, providing context for the achievable tracking accuracy and computation time.

## 笔记（人工维护，生成器不碰）

1. 
