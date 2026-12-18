# Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28604`
- **前沿分**：67.1 ｜ **relevance**：80.1
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-17 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.28604) ｜ [PDF](https://arxiv.org/pdf/2612.28604)

## 摘要

Testing autonomous vehicles in simulation requires realistic scene initialization and closed-loop behavior simulation. Existing scene initializers predict all poses in the ego vehicle's frame, which can cause vehicle overlap and lane misalignment. We propose Agent-Centric Flow (ACF), a flow-matching scene initializer that predicts each agent's pose in its own frame to learn local relations and applies collision guidance to physical states. For behavior simulation, recent policy fine-tuning methods give all actions of a rollout the same credit, so a collision can penalize unrelated agents. We therefore propose future-replacement (FR) credit, which credits each action by replacing the acting agent's future statistics with their mean over the other rollouts and recomputing the reward, without a critic or computationally expensive additional simulation. ACF outperforms state-of-the-art scene initializers on nearly all initial-scene metrics and all closed-loop metrics. A SMART-based policy fine-tuned with FR achieves state-of-the-art realism on the Waymo Sim Agents benchmark, and our simulator ranks first among closed-loop methods on the Waymo Scenario Generation benchmark.

## 笔记（人工维护，生成器不碰）

1. 
