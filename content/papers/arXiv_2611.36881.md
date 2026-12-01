# WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.36881`
- **前沿分**：72.3 ｜ **relevance**：81.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-11-27 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.36881) ｜ [PDF](https://arxiv.org/pdf/2611.36881)

## 摘要

Closed-loop simulation for autonomous driving has garnered widespread attention in recent years, yet, to our knowledge, no occupancy simulator is at once real-time, high-fidelity, long-horizon, and able to exercise diverse, learnable traffic. This shortfall stems largely from the prevailing practice of building occupancy simulators on a learned world model, which entangles scene evolution with the decision making of traffic participants (i.e., actors). We therefore rethink whether an occupancy simulator must rely on a learned world model, and propose WorldOcc, an occupancy simulator that is fast, faithful, and sustained over long rollouts, without a learned world model. At its core is a policy-scene disentangled architecture that models the scene transition and the actor policy independently, so each serves its own end, the transition for fidelity and the policy for diversity and flexibility. For high fidelity over a long horizon, we design an error-bounded rigid-operator transition, Ego Warp-Recenter and Actor Erase-Print, that reconstructs each occupancy state from its same-time recorded reference rather than recursively forecasting voxel labels. For diverse traffic behaviors, we tailor a plug-and-play actor policy network that learns and deploys behaviors, from normal to adversarial, effectively inside the simulator. WorldOcc's ego transition runs at about 1270 FPS on an RTX 4090 GPU with pooled IoU 75.6% over 16 s (the log-replay ceiling is 100%). Beyond simulation, we introduce WorldOcc-Bench, to our knowledge the first closed-loop benchmark for occupancy planners with diverse traffic, benchmarking six recent planner families. WorldOcc not only reveals the vulnerability of occupancy planners under closed-loop conditions with diverse traffic, but also shows potential as an effective post-training environment.

## 笔记（人工维护，生成器不碰）

1. 
