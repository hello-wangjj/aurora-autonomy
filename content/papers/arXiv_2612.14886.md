# PRESAGE: Predictive RErouting for Safe Action GEneration

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14886`
- **前沿分**：60.7 ｜ **relevance**：33.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-09 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.14886) ｜ [PDF](https://arxiv.org/pdf/2612.14886)

## 摘要

From diffusion planners to vision-language-action models, generative motion policies learn complex manipulation from demonstrations. However, they have no mechanism to avoid collisions with a previously unseen or moving obstacle. We present PRESAGE, a training-free safety layer that uses a single control barrier function specification to protect the whole arm of a robot under a frozen generative policy against collisions. The specification is enforced as soft guidance at generation time, as a model predictive control filter at execution time, or as both. The layer reroutes every arm link and the carried object around the obstacle, using its predicted motion, instead of restricting the constraint to the end effector or braking along the motion plan. The layer is generator-agnostic and embodiment-agnostic by construction. We evaluate it on diffusion and flow-matching policies, across two manipulation tasks, four simulated robot arms and a real robot, with a human arm model as the moving obstacle. In the pick-and-place task with a moving human arm, the filter raises the safe success rate of Diffusion Policy from 20.5% to 61.5% with no collision, while no baseline exceeds 32.7% with our generators. Furthermore, we evaluate it on two vision-language-action benchmarks, where it lowers the collision rate of two checkpoints of a frozen policy without retraining. To the best of our knowledge this is the first training-free safety layer that reroutes the whole arm of a robot under a frozen generative policy around a moving obstacle, as is common in shared human-robot workspaces.

## 笔记（人工维护，生成器不碰）

1. 
