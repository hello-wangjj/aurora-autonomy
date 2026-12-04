# PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03194`
- **前沿分**：79.2 ｜ **relevance**：83.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-02 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.03194) ｜ [PDF](https://arxiv.org/pdf/2612.03194)

## 摘要

Imitation learning teaches end-to-end autonomous driving planners where to go, but does not force their predicted motions to stay within vehicle and road capabilities. Consequently, geometrically accurate trajectories can still demand accelerations or steering actions that the execution system cannot realize. Existing remedies are typically architecturally intrusive and environment-rigid, altering inference pipelines while overlooking varying vehicle platforms and road friction. To bridge this planning-to-execution gap, we propose PACR (Physics-AwareConstraintRegularization), a plug-and-play framework that explicitly aligns trajectory demands with vehicle--road capability limits. By normalizing analytically reconstructed motion and actuation demands against target capability limits, PACR establishes a unified feasibility boundary at $ρ=1$. Rather than suppressing motion indiscriminately, PACR selectively penalizes only local violations, preserving full driving agility within the capability while guiding the planner toward physically executable plans. To verify its closed-loop benefits across diverse execution environments, we further build Bench2Drive-PACR across multiple vehicle platforms and road-friction conditions. Experiments on Bench2Drive-PACR and NAVSIM show that PACR reduces physical violations and relieves controller saturation, translating improved planning feasibility into superior trajectory tracking and higher driving scores.

## 笔记（人工维护，生成器不碰）

1. 
