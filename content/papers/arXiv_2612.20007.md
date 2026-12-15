# ROS-EVS: Reliable Off-Trajectory Supervision for Extrapolative View Synthesis for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.20007`
- **前沿分**：71.8 ｜ **relevance**：66.5
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-12 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.20007) ｜ [PDF](https://arxiv.org/pdf/2612.20007)

## 摘要

Extrapolative view synthesis (EVS) is essential for closed-loop autonomous driving training and evaluation, yet reliable off-trajectory rendering remains challenging due to geometric inaccuracies and viewpoint-dependent visibility changes beyond the recorded trajectory. Existing methods attempt to improve extrapolative rendering with LiDAR constraints, depth priors, or pseudo-view supervision. However, the problem remains fundamentally unresolved: sparse and inconsistent source geometry fails to provide the reliable geometric support required under viewpoint displacement, while visibility changes further induce supervision errors and occlusion artifacts. To tackle these limitations, we propose Reliable Off-Trajectory Supervision for Extrapolative View Synthesis (ROS-EVS), a framework that addresses both unreliable source geometry and visibility-inconsistent supervision. It establishes reliable geometry through complementary Gaussian seeding and selective depth calibration, then generates off-trajectory supervision with boundary-preserving surfaces and target-view visibility reasoning, enabling robust extrapolative rendering beyond the recorded trajectory. Our method achieves state-of-the-art (SOTA) extrapolation performance on Waymo and CARLA across both quantitative and qualitative evaluations, consistently outperforming the evaluated publicly reproducible baselines and achieving the best overall extrapolation performance, demonstrating the effectiveness of ROS-EVS for robust off-trajectory view synthesis.

## 笔记（人工维护，生成器不碰）

1. 
