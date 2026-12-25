# Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.36025`
- **前沿分**：66.5 ｜ **relevance**：50.0
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.36025) ｜ [PDF](https://arxiv.org/pdf/2612.36025)

## 摘要

Effective simulation-based testing of autonomous driving systems (ADSs) requires realistic and safety-critical scenarios in which surrounding vehicles interact with the ego vehicle to expose unsafe decisions. However, search-based methods rely on costly simulation runs to observe such interactions, whereas learning-based methods are either constrained by predefined behavior templates or primarily guided by adversarial objectives that overlook the resulting interactions. In this paper, we present DiffScenario, an interaction-aware scenario generation framework that combines a conditional diffusion model with a latent world model. The world model predicts how the ego vehicle responds to candidate trajectories of surrounding vehicles and evaluates the scenario risk and interaction intensity, which are used to fine-tune the diffusion model to generate safety-critical scenarios. Furthermore, smoothness guidance during sampling ensures that the generated trajectories can be tracked by simulator controllers. We evaluate DiffScenario against four baselines on two ADSs: one end-to-end and one modular. The results show that, after filtering out false-positive collisions, DiffScenario achieves the highest valid collision rates of 21.00% and 18.50% on the two ADSs, outperforming the strongest baseline by 31.25% and 23.33%, respectively, while maintaining the realism and executability of the generated trajectories.

## 笔记（人工维护，生成器不碰）

1. 
