# Boosting Driving World Models with LiDAR Supervision

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.17126`
- **前沿分**：74.8 ｜ **relevance**：52.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-10 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.17126) ｜ [PDF](https://arxiv.org/pdf/2612.17126)

## 摘要

Driving world models have made significant progress in generating realistic future frames conditioned on ego vehicle actions. Effective approaches rely on image-derived geometric supervision, however, overlook accurate $360^\circ$ LiDAR measurements available in many autonomous driving settings. We introduce JoLI, to the best of our knowledge, the first open driving world model that jointly generates RGB videos and LiDAR range images. Our dual-stream architecture uses ray-based cross-modal attention to leverage LiDAR measurements for improved video generation, without requiring LiDAR observations at inference. We further propose trajectory-aligned AdaLN with raxel-based conditioning for spatially explicit motion guidance and a ray-local coordinate system for cross-modal geometric alignment. Extensive experiments show state-of-the-art video quality and trajectory adherence on nuScenes, achieving an FVD of 59 and reducing mean ADE by 43% compared with the strongest competing baseline. Our method also demonstrates strong zero-shot generalization across driving datasets, and competitive LiDAR generation. Code is available at https://github.com/stephecw/JoLI.

## 笔记（人工维护，生成器不碰）

1. 
