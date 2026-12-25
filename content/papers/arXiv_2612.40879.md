# Applications of world models in autonomous driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40879`
- **前沿分**：74.8 ｜ **relevance**：82.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-24 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.40879) ｜ [PDF](https://arxiv.org/pdf/2612.40879)

## 摘要

World models for autonomous driving predict how traffic scenes evolve and are increasingly used for data generation, representation learning, simulation and planning. The requirements for these applications vary considerably. A simulated driving sequence may provide useful training data yet offer little insight into how surrounding traffic would respond to an alternative manoeuvre. In this Review, we examine driving world models in terms of their future-state representations, rollout mechanisms and roles in the driving system. The choice between sensor observations, structured scene states and latent states affects which prediction errors are observable and how readily they can be assessed. How these errors accumulate depends in part on the rollout mechanism, whereas their consequences depend on the intended application. We examine the evidence for action-conditioned prediction and recursive rollout, two capabilities that require separate evaluation. Existing benchmarks reveal discrepancies between visual fidelity, trajectory adherence and closed-loop performance. To assess how long predictions remain useful for a particular task, we propose reporting the credible rollout horizon. We also consider how computational constraints and prediction reliability affect the use of world models in real-time driving systems.

## 笔记（人工维护，生成器不碰）

1. 
