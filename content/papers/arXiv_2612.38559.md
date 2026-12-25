# ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.38559`
- **前沿分**：70.8 ｜ **relevance**：81.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-23 ｜ **来源**：arxiv（多源：arxiv、alphaxiv）
- **链接**：[摘要](https://arxiv.org/abs/2612.38559) ｜ [PDF](https://arxiv.org/pdf/2612.38559)

## 摘要

Autonomous driving policies are commonly optimized by evaluating the quality of each predicted plan in isolation, despite being executed through continuous replanning. This formulation overlooks a distinct aspect of sequential decision-making: the quality of transitions between consecutive plans. As a result, a planner can produce individually high-quality trajectories while exhibiting unstable behavior over time, repeatedly altering its intended motion without a corresponding change in the scene. The missing ingredient is an explicit objective over inter-plan transitions, capturing whether successive predictions evolve coherently with the changing scene rather than merely optimizing each plan in isolation. We present ReTranDrive, which defines this objective by shifting the optimization target from single-step planning quality to sequential execution coherence: scoring a plan against the current observation alone becomes a transition-aware formulation over consecutive plan pairs. Applied to a VLM-conditioned diffusion planner as a differentiable term during imitation and a simulator-verifiable reward during reinforcement, it regularizes only those inter-plan changes not warranted by scene evolution rather than enforcing unconditional temporal consistency. To resolve the credit-assignment challenge inherent in pairwise scoring, we introduce an asymmetric scheme that assigns inconsistency strictly to the decision responsible for it. On the NAVSIM benchmark, ReTranDrive attains a state-of-the-art EPDMS of 90.94 under the extended metric and a PDMS of 94.40, reaching 99.58% of human driving performance. Code is available at https://github.com/AFARI-Research/ReTranDrive

## 笔记（人工维护，生成器不碰）

1. 
