# AETHER: An Autonomous-driving Evaluation Testbed with High-fidelity Environment Reconstruction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.37062`
- **前沿分**：68.4 ｜ **relevance**：50.5
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、端到端 / VLA 自动驾驶
- **发布**：2026-11-27 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.37062) ｜ [PDF](https://arxiv.org/pdf/2611.37062)

## 摘要

Closed-loop evaluation of end-to-end driving requires sensor observations that remain faithful once the policy departs from the recorded trajectory, and road users that respond to the ego rather than replay the log. We present AETHER, a testbed that turns real driving logs into interactive Gaussian environments for camera-LiDAR closed-loop evaluation of off-the-shelf end-to-end planners. AETHER renders both sensors from shared Gaussian geometry, restores novel views with a learned restorer, and flags each step by whether perception fidelity is preserved at the current deviation from the log. Vehicles move on a route-anchored ground with consistent attitude, while pedestrians and riders are driven by an online model that couples crossing intent, root motion, full-body pose, and ground contact. Across nuScenes and PandaSet with four representative planners, AETHER sustains high-fidelity camera and LiDAR observations under policy-induced viewpoint shifts, outperforming existing view restoration and matching dedicated LiDAR reconstruction at a fraction of its training cost, while its pedestrians and riders are behaviorally realistic and physically consistent. Our closed-loop study further reveals that replaying logged traffic inflates collision rates while under-counting collisions caused by the ego itself. Code is available at https://github.com/siyingli99/Aether.

## 笔记（人工维护，生成器不碰）

1. 
