# Preference-Adaptive Control in Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.06539`
- **前沿分**：61.6 ｜ **relevance**：48.5
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-10-05 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2610.06539) ｜ [PDF](https://arxiv.org/pdf/2610.06539)

## 摘要

In this paper, we present a preference-adaptive receding-horizon control framework for autonomous driving that accounts for passenger preferences and motion-sickness susceptibility. We formulate a finite-horizon optimal control problem with adaptive weights for speed, acceleration comfort, and motion sickness, while maintaining a fixed weight for collision risk. We predict motion sickness online using an individualized model on the Motion Illness Symptoms Classifi- cation (MISC) scale and update the preference weights offline from emotion-derived pairwise comparisons using Bayesian inference. A deterministic safety supervisor checks the planned trajectory and modifies the control command when necessary. We evaluate the framework using three simulated passenger profiles under three motion-sickness susceptibility levels. The learned weights yield distinct closed-loop behaviors, and the mean evaluation emotion score improves in seven of nine scenarios. No collisions occur in the full-method experiments, while the safety supervisor intervenes in 1.621% of the learning frames.

## 笔记（人工维护，生成器不碰）

1. 
