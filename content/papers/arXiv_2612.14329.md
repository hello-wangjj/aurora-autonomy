# Improving Obstacle Avoidance in NoMaD: Training-Free and Expert-Guided Fine-Tuning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14329`
- **前沿分**：64.1 ｜ **relevance**：49.2
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-09 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.14329) ｜ [PDF](https://arxiv.org/pdf/2612.14329)

## 摘要

We investigate obstacle avoidance in NoMaD, a goal-conditioned visual navigation policy, through closed-loop driving experiments in CARLA. While NoMaD reliably reaches goals in obstacle-free environments, its performance degrades when obstacles are introduced. Our analysis shows that in most failures none of the sampled trajectory candidates avoids the obstacle, whereas a suitable conditioning context enables the frozen diffusion policy to do so. Building on this finding, we explore two methods: (1) a training-free method that up-weights the goal-fusion contextualized token at inference time, and (2) an expert-guided approach that fine-tunes the visual encoders and Transformer on demonstrations collected by a hybrid expert combining NoMaD, Hybrid A*, and MPPI, while keeping the diffusion policy frozen. Across 60 closed-loop trials per method in Town04 and Town05, the training-free method raises the obstacle-avoidance success rate from 15.0% (original NoMaD) to 40.0%, while encoder fine-tuning further reaches 58.3%.

## 笔记（人工维护，生成器不碰）

1. 
