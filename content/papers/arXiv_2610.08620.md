# LiDAR Resolution Recovery via Foundation-Model-Guided Diffusion

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.08620`
- **前沿分**：68.6 ｜ **relevance**：35.6
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-10-06 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2610.08620) ｜ [PDF](https://arxiv.org/pdf/2610.08620)

## 摘要

High-beam-count LiDAR sensors are costly, yet many perception pipelines require dense angular sampling. Using a pretrained Stable Diffusion model as the backbone, we fine-tune a LiDAR-conditioned depth model with pseudo-depth targets from a 2D foundation model. During training, the LiDAR conditioning is randomly decimated at different beam budgets. We then investigate how much of a LiDAR scan can be recovered from heavily decimated input and characterize performance across the input beam budget. We evaluate against physically held-out real beams on nuScenes and report recovery separately from fit accuracy. Our model yields its largest advantage in very sparse regimes, achieving a $δ_{1.25}$ accuracy of $66.8$% from $4$-beam input where scattered interpolation reaches only $45.1$%. A class-stratified error breakdown further reveals that planar surfaces recover first while objects introducing depth discontinuities degrade earliest. Together, these results quantify the recovery/resolution trade-off for foundation-model-guided LiDAR enhancement.

## 笔记（人工维护，生成器不碰）

1. 
