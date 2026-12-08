# Learn to Drive, Then Drive to Learn: Re-Querying World-Model Experts for One Closed-Loop Policy

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.11204`
- **前沿分**：70.2 ｜ **relevance**：66.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-07 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.11204) ｜ [PDF](https://arxiv.org/pdf/2612.11204)

## 摘要

Learning-based driving policies are commonly trained offline on expert demonstrations. Yet in closed-loop deployment, small action errors at each step will accumulate and eventually lead to states outside the expert data distribution. As such offline demonstrations cannot provide the policy with corrective labels in learner-induced states, a direct remedy is training the final policy online. However, training under sparse, delayed feedback and distinct reward structures is costly in practice. We therefore separate exploration from deployment, proposing Wander, a train-distill-adapt framework. Wander trains interactive scenario experts with world-model reinforcement learning, distills their soft action distributions into a unified Transformer-MoE policy that acts from bounded observation histories, and adapts it through On-Policy Distillation (OPD) by relabeling student-induced closed-loop trajectories with fresh expert action distributions. Across all three stages, Wander encodes the traffic prior that static road context conditions dynamic agent behavior. This factorization structures expert imagination, guides the unified student's MoE routing, and assists the student's further adaptation. On five interactive CARLA tasks, offline distillation achieves 76.8% mean success; OPD raises this to 90.4%, whereas continued offline distillation under matched updates drops to 68.5%.

## 笔记（人工维护，生成器不碰）

1. 
