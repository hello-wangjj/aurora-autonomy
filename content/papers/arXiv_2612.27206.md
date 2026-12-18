# LidarCity: LiDAR Simulation in a Procedurally Generated World

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.27206`
- **前沿分**：77.4 ｜ **relevance**：53.2
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-16 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.27206) ｜ [PDF](https://arxiv.org/pdf/2612.27206)

## 摘要

We present LidarCity, a novel approach for LiDAR generation that harnesses frontier LLMs to automatically construct procedural simulators. Existing approaches to LiDAR generation typically rely on end-to-end generative models, which require large training budgets, extensive tuning, and have unclear failure modes. In contrast, LidarCity uses LLM agents to tune a procedural generator, which then creates new scenes without any further LLM inference. Our approach mimics how humans build simulators: (1) real driving sequences are reconstructed as 3D scenes, (2) high-quality assets are extracted from these reconstructions, and (3) the procedural generator is automatically tuned for each region. To produce a LiDAR scan, we generate a static scene with the tuned procedural model, insert animated dynamic assets, and perform raycasting. We validate our results on the KITTI-360 and Waymo Open datasets and demonstrate that our approach achieves competitive results while being significantly faster at inference time and using less than 4% of the training data. Our source code and video visualizations are available at https://zyrianov.org/lidarcity.

## 笔记（人工维护，生成器不碰）

1. 
