# DARS: Risk-Calibrated Trajectory Switching for Frozen Scorers in End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.36469`
- **前沿分**：63.1 ｜ **relevance**：48.9
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-22 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.36469) ｜ [PDF](https://arxiv.org/pdf/2612.36469)

## 摘要

Generation-and-scoring planners execute the best-scored of thousands of candidate trajectories, and their scorers are rarely retrained once released, because retraining needs labels for every candidate. On the NAVSIM benchmark, however, the trajectories chosen by two leading released scorers fall 10.5 points below the best candidate in their own pool on a 100-point driving score. This paper proposes dual-scorer abstaining risk-calibrated switching (DARS), which raises the score of the trajectory that a released planner executes. The key insight is that a released planner can be improved without retraining, by deciding in each scene only whether to replace its chosen trajectory with a better-scoring alternative that is no less safe. DARS draws at most six alternatives from the top-ranked candidates of different released scorers. From labels in which surrounding vehicles react to the ego vehicle, it learns by ridge regression how each alternative changes the score and every safety term. It switches only when the predicted gain exceeds a calibrated threshold after every predicted safety loss is penalized, and otherwise keeps the released trajectory. On unseen logs, DARS raises the driving score of two frozen scorers by 1.10 and 1.13 points, 2.4 to 3.4 times the gain of ensembling the same scorers, with every safety term essentially unchanged. Applied unchanged to a released two-stage scorer, it adds 0.72 points and cuts its collision and time-to-collision losses by 28% and 35%. With both scorers, the complete pipeline runs at 87 ms per scene on a consumer GPU.

## 笔记（人工维护，生成器不碰）

1. 
