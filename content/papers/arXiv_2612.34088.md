# Stable but Wrong: Revisiting Flow Matching Uncertainty in Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34088`
- **前沿分**：60.1 ｜ **relevance**：63.0
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34088) ｜ [PDF](https://arxiv.org/pdf/2612.34088)

## 摘要

A generative driving planner can repeatedly propose the same unsafe maneuver. What can a single generation trace tell us about this risk? We show that equivalent representations can reverse the correlation between velocity variation and predictive dispersion. Even a complete trace incurs a minimax error of 29.29% for rank identification in a Gaussian family, where one directional derivative resolves the ambiguity. We recover representation-invariant prediction revisions and differentiate a physical safety margin to estimate local violation probability. At matched clearances in 798 nuPlan scenes, the Jacobian estimator reduces Brier loss from 0.2186 with a fixed scale to 0.1932. Across 35,154 open-loop decisions it reduces overlap with logged traffic by 9.76% relative to FM-Unc. In closed-loop NAVTEST simulations with fine-tuned four-step flow matching, it reduces new-contact rates by 13.36% with logged traffic and 14.87% with follower response.

## 笔记（人工维护，生成器不碰）

1. 
