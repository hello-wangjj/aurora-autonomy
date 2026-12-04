# Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05187`
- **前沿分**：73.6 ｜ **relevance**：52.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.05187) ｜ [PDF](https://arxiv.org/pdf/2612.05187)

## 摘要

World-Action Models (WAMs) unify predictive world modeling with closed-loop policy generation for autonomous driving, yet prevailing pixel-level and unconstrained latent reconstruction objectives suffer from a severe objective mismatch in complex urban scenes. We propose MinSu-WAM, a decoder-free Minimal Sufficient World-Action Model replacing generative observation reconstruction with Action-Sensitive Bisimulation Metric (ASBM) contraction, deterministic information bottleneck regularization, decoupled residual rectified-flow latent dynamics, and zero-initialized residual world guidance. Modeling driving as an Exogenous-Endogenous Block MDP, we prove that observation reconstruction induces exogenous mutual information that strictly inflates Conditional Flow Matching (CFM) action velocity variance (Theorem 1), whereas an ASBM-contracted latent flow WAM admits a closed-loop suboptimality bound independent of exogenous dimension and entropy (Theorem 2). Auditing 850 real-world Occ3D-nuScenes scenes shows that 73.8% of temporal 3D dynamics stem from exogenous background; across real-world probing and 1,800 closed-loop MetaDrive evaluations, MinSu-WAM cuts CFM velocity variance by 2.82x and achieves the highest route completion (61.0%) and success rate (29.0%) at 248 Hz. By substituting generative observation fidelity with provably exogenous-invariant, control-sufficient latent geometry, this work establishes a principled foundation for safe, lightweight, and shift-resilient driving world models.

## 笔记（人工维护，生成器不碰）

1. 
