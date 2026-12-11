# DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.17071`
- **前沿分**：79.1 ｜ **relevance**：83.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-12-10 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.17071) ｜ [PDF](https://arxiv.org/pdf/2612.17071)

## 摘要

Controllable video generation synthesizes high-fidelity driving views, offering a promising foundation for interactive driving simulation. However, traffic events and participant behavior remain encoded in externally supplied layouts and trajectories rather than generated autonomously as the world evolves. We introduce DriveVerse, an agentic driving world model that autonomously constructs safety-critical scenarios and supports closed-loop interaction with driving policies. Built around a shared harness, DriveVerse integrates VLM-based subagents, a traffic execution layer, and a controllable multi-view video generator. Its inner interaction loop couples event composition, online actor control, state updates, and multi-view synthesis, while its outer refinement loop uses reference-grounded solvability assessment and experience memory to guide scenario construction. Using this framework, we construct the DriveVerse Benchmark of 90 Waymo-grounded scenarios featuring compound traffic conflicts, each supported by a successful reference rollout. Across 720 closed-loop rollouts, eight driving-policy configurations achieve success rates of only 20--50%, exposing substantial capability gaps. Further experiments validate targeted online actor control, reference-policy competence, and experience-guided scenario refinement. Our pipeline and benchmark will be publicly released.

## 笔记（人工维护，生成器不碰）

1. 
