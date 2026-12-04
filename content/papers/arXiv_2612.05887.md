# What Does My Plan Change? Learning Plan-Conditioned Agent Responses from Matched Interventions

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05887`
- **前沿分**：60.9 ｜ **relevance**：48.3
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.05887) ｜ [PDF](https://arxiv.org/pdf/2612.05887)

## 摘要

Interactive planners query motion predictors with candidate ego plans, yet these predictors are trained on driving logs in which each state is observed under a single ego plan. We show in simulation that, at a fixed training budget, such supervision leaves a plan-conditioned forecaster nearly blind to the plan. On held-out CARLA scenes, a pretrained forecaster with a plan pathway recovers at most 14% of the agents' response to an alternative plan, even when it is trained on the futures realized under both plans with the same budget as our model. We obtain the missing supervision through matched interventions, which execute two plans from the same simulator state. Each plan is executed twice so that spontaneous switches in the simulated traffic are not mistaken for responses. On these pairs, we train Action-Agent Relational Injection (AARI), a small module through which a frozen Motion Transformer (MTR) attends to the ego plan. We supervise the difference between the two forecasts both in the predicted distribution and in each candidate trajectory. Compared with a control trained on the same executions and budget but without the paired losses, AARI reduces the response error by 42-56% in unseen towns and recovers 43-58% of the response. Single-plan rollouts with random plans and 2.5 times as many executions recover 35%, and a rule based on the Intelligent Driver Model (IDM) recovers 33%. The benefit carries over to unseen plans and to matched interventions on nuPlan logs with IDM agents.

## 笔记（人工维护，生成器不碰）

1. 
