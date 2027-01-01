# DriveOPD: Multi-Teacher On-Policy Distillation for Closed-Loop Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.49845`
- **前沿分**：65.0 ｜ **relevance**：64.5
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-31 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.49845) ｜ [PDF](https://arxiv.org/pdf/2612.49845)

## 摘要

Combining the complementary strengths of multiple driving experts trained via reinforcement learning (RL) offers an appealing route to a unified planner with strong closed-loop performance. However, inefficient exploration complicates expert training, while distribution shifts hinder closed-loop capability transfer. We propose DriveOPD, an efficient framework that enables specialized policy improvement and closed-loop capability consolidation for flow-matching planners. DriveOPD introduces structured exploration in second-order-difference space, inducing temporally correlated trajectory perturbations for efficient RL. Using this strategy, we first train specialized experts on scenario subsets identified by distinct failure modes. Their complementary capabilities are then distilled into a unified student planner through closed-loop multi-teacher on-policy distillation (OPD). Experts supervise the student at both the environment states induced by its driving decisions and the intermediate flow states visited during trajectory generation. Efficient optimization is achieved through single-point flow approximation for RL and local velocity-field matching for OPD, without backpropagating through full flow integration. Experiments on nuPlan and interPlan demonstrate state-of-the-art planning performance, with DriveOPD outperforming the strongest prior methods by 4.84/2.28 points (NR/R) on Test14-hard and 3.41/7.09 points on interPlan10/Full.

## 笔记（人工维护，生成器不碰）

1. 
