# Agentic Controller Design from Quantitative and Natural-Language Feedback

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22550`
- **前沿分**：64.1 ｜ **relevance**：49.2
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.22550) ｜ [PDF](https://arxiv.org/pdf/2612.22550)

## 摘要

Desired closed-loop behaviours are often easier to describe in words than to encode in a scalar cost function. For example, a driver may want a vehicle to overtake earlier without making the manoeuvre too aggressive, while a drone operator may accept longer arrival times in exchange for smoother trajectories and more reliable settling. We present ACTA (Autonomous Controller Tuning Agent), a framework in which a human expresses such preferences in natural language and a coding agent based on a large language model translates them into modifications of the controller configuration. At each iteration, the agent proposes a candidate based on the operator's feedback and the record of previous experiments, which is then evaluated in closed loop and inspected by the operator, whose feedback guides subsequent modifications. When closed-loop performance can be measured by a scalar cost, ACTA supports quantitative tuning: the agent uses the cost to guide its proposals, while a predefined acceptance rule accounts for variability in controller synthesis. ACTA is evaluated on three case studies: (i) in-hand cube reorientation with a dexterous hand, where ACTA tunes a reinforcement learning policy and outperforms random search and Bayesian optimization with one third of their training runs; (ii) overtaking in the CARLA driving simulator, where ACTA tunes a model predictive controller and a path planner from qualitative driver feedback to achieve fast and cautious driving styles; and (iii) a multi-quadrotor crossing task, where operator feedback guides trade-offs between settling performance, flight safety, and trajectory smoothness.

## 笔记（人工维护，生成器不碰）

1. 
