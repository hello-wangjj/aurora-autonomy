# GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.02290`
- **前沿分**：64.4 ｜ **relevance**：79.3
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-08 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.02290) ｜ [PDF](https://arxiv.org/pdf/2612.02290)
- **信号**：▲ 28

## 摘要

Developing reliable robot controllers for long-horizon manipulation requires iterative debugging, task-specific adaptation, and the reuse of previously acquired capabilities. We introduce GigaEvo-Robotics, an agentic evolutionary framework for the automated development, refinement, and reuse of robot controllers. The framework combines coding agents, rollout-driven program refinement, and quality-diversity search to evolve executable closed-loop controllers operating on RGB or RGB-D observations and proprioception. Evaluating each offspring and its parent on identical task configurations yields paired rollouts that reveal improvements and regressions and guide evolutionary selection. Experience accumulated during search is distilled into a persistent library of executable skills, textual insights, and complete planners, allowing subsequent searches to build upon previously developed solutions. We conduct an extensive evaluation of GigaEvo-Robotics on long-horizon mobile manipulation, with evolved planners achieving a mean task-level Q-score of 0.689 across the 14 reported BEHAVIOR-1K tasks and perform manipulation tasks in previously unseen RoboCasa365 kitchens without further adaptation. We also evaluate real-to-sim-to-real transfer across different robot embodiments and test the controllers on memory-intensive tabletop tasks, where they achieve 98.36% success across 90 MIKASA-Robo-VLA tasks and 99.63% on RoboMME Original. Project website: https://gigaevo-robotics.com/

## 笔记（人工维护，生成器不碰）

1. 
