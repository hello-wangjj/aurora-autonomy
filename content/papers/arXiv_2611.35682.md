# CrashDojo: Accident-Grounded World Models as Closed-Loop Safety Examiners for Autonomous Driving Planners

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.35682`
- **前沿分**：60.6 ｜ **relevance**：48.2
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-11-26 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.35682) ｜ [PDF](https://arxiv.org/pdf/2611.35682)

## 摘要

Evaluating autonomous-driving planners requires safety-critical traffic interactions that are rarely encountered in recorded data. Guided traffic generators can induce collisions and adapt to ego responses, but a collision objective alone does not fully specify the interaction being tested: which actor initiates the conflict, what maneuver it performs, and how strongly it intervenes. Accident evidence can inform these choices, yet closed-loop execution introduces a further challenge: fixed trajectories cannot adapt to the ego response, while unconstrained replanning may alter the intended maneuver and its timing. We present CrashDojo, which connects accident-grounded interaction selection to persistent request-guided control of a frozen traffic world model. Road structure, participant roles, and accident evidence rank candidate actor-mechanism requests, fixing the selected actor, maneuver parameters, and timing before rollout. Geometry-specific objectives guide target motion on the original request clock, while contextual motion references and observed ego-target proximity modulate contact pressure during execution. Candidate checks assess executable trajectory prefixes. Across five planners on 100 nuScenes and 100 nuPlan scenes, CrashDojo matches or exceeds SAFE-SIM in initial-target contact in three of four dataset-planner groups while reducing target-background contact and target body off-road rates in all four. Motion-distribution comparisons and a separate three-seed component study further characterize the generated encounters.

## 笔记（人工维护，生成器不碰）

1. 
