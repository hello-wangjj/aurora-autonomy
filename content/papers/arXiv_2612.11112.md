# ActionTTT: Geometry-Grounded Test-Time Training for Driving Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.11112`
- **前沿分**：78.8 ｜ **relevance**：53.6
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-07 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.11112) ｜ [PDF](https://arxiv.org/pdf/2612.11112)

## 摘要

Pretrained driving models, including end-to-end planners, vision-language-action models, and world action models, can generate ego trajectories that appear plausible yet conflict with the estimated obstacle geometry in a test scene. While trajectory-obstacle conflicts can be measured before execution without labels, obstacle penalties alone do not specify road-compliant, intent-preserving trajectory corrections. Existing test-time training methods often rely on indirect objectives rather than explicit geometric clearance feedback, and traditional test-time optimization can push trajectories off the road because it lacks scene priors. We propose ActionTTT, a geometry-driven test-time training framework that freezes the pretrained action model, retains its original decoder for a reference trajectory, and adds a lightweight TTT trajectory head on the backbone features. Crucially, offline training supervises the post-update trajectory with ground-truth driving examples by backpropagating through a single network parameter update, teaching the head how to translate geometric feedback into trajectory-scene-consistent corrections. For camera-only input, DepthTTT lifts 2D images to 3D metric obstacle points through a one-step depth-head update under odometry-scaled reprojection. PointAhead forecasts 4D time-indexed obstacle points, aligning geometric feedback with future waypoints and accounting for space vacated by moving traffic. On NAVSIM and Bench2Drive, ActionTTT reaches state-of-the-art performance and reduces closed-loop collisions.

## 笔记（人工维护，生成器不碰）

1. 
