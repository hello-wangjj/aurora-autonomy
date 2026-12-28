# TransFuser: Imitation with Transformer-Based Sensor Fusion for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的经典论文卡片（经典种子层，不受 frontier 衰减门槛限制），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2205.15997`
- **前沿分**：32.5 ｜ **relevance**：54.8
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2022-05-31 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2205.15997) ｜ [PDF](https://arxiv.org/pdf/2205.15997)

## 摘要

How should we integrate representations from complementary sensors for autonomous driving? Geometry-based fusion has shown promise for perception (e.g. object detection, motion forecasting). However, in the context of end-to-end driving, we find that imitation learning based on existing sensor fusion methods underperforms in complex driving scenarios with a high density of dynamic agents. Therefore, we propose TransFuser, a mechanism to integrate image and LiDAR representations using self-attention. Our approach uses transformer modules at multiple resolutions to fuse perspective view and bird's eye view feature maps. We experimentally validate its efficacy on a challenging new benchmark with long routes and dense traffic, as well as the official leaderboard of the CARLA urban driving simulator. At the time of submission, TransFuser outperforms all prior work on the CARLA leaderboard in terms of driving score by a large margin. Compared to geometry-based fusion, TransFuser reduces the average collisions per kilometer by 48%.

## 笔记（人工维护，生成器不碰）

1. 
