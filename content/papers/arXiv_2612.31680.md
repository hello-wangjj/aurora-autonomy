# Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.31680`
- **前沿分**：71.2 ｜ **relevance**：81.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-18 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.31680) ｜ [PDF](https://arxiv.org/pdf/2612.31680)

## 摘要

Vision-Language-Action (VLA) models aim to guide autonomous robots directly from RGB observations and natural-language instructions without requiring prebuilt maps. NVIDIA recently introduced Alpamayo 2 Edge for Robotics and reported strong results on indoor route-following and object-goal navigation benchmarks. However, independent closed-loop evaluations comparing foundation VLA navigation against conventional modular stacks in realistic robotic setups remain limited. To this end, this paper presents an empirical comparison of zero-shot Alpamayo, Alpamayo wrapped with a reactive LiDAR safety shield (Alpamayo + shield), and a modular ROS 2 Nav2 baseline across two legged robots (the Unitree G1 humanoid and the Unitree Go2 quadruped), two simulators (MuJoCo and NVIDIA IsaacSim), two reconstructed buildings, six routes, and five unmapped obstacle scenarios across 540 closed-loop simulations, including 360 default-camera runs and 180 G1 camera-configuration runs. Under default cameras and a 0.60m collision-free criterion, Nav2 achieved 76.7% success with zero falls, whereas Alpamayo reached 6.7% and collided in 70.8% of runs. Adding Nav2's reactive LiDAR shield worsened results, dropping success to 4.2% while increasing collisions and falls. Matching the G1 camera to Alpamayo's benchmark setup raised success from 8.3% to 43.3%, still below Nav2 (70.0%), and relaxing the arrival radius up to 5.0m showed the same conclusions. These results favor modular navigation for the mapped indoor routes evaluated and demonstrate how aggregate success rates can conceal regressions, physical collisions, and sensitivity to deployment configurations.

## 笔记（人工维护，生成器不碰）

1. 
