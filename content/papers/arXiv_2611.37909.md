# Pisco Sour: Blending Distillation and Demonstrations for End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.37909`
- **前沿分**：64.6 ｜ **relevance**：79.4
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-11-27 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.37909) ｜ [PDF](https://arxiv.org/pdf/2611.37909)

## 摘要

End-to-end driving policies that imitate human driving logs are limited by the state coverage of the recordings, which makes these models prone to compounding errors in closed-loop deployment. Addressing this via closed-loop training, such as reinforcement learning (RL), remains challenging. RL for end-to-end driving requires exploration in costly sensor simulations to optimize a reward function that specifies only a subset of the desired qualities of driving behavior. In this work, we propose {Pisco Sour}, a post-training recipe for end-to-end driving models that mixes on-policy distillation of a student policy from a privileged RL teacher (Pisco) with human demonstrations (Sour). The teacher is trained with RL in lightweight simulations of bounding boxes and maps, while our distillation in a sensor simulator uses about $700\times$ fewer environment interactions than training the teacher. Regularizing the distillation with human demonstrations reduces undesired behaviors that the student would otherwise inherit from the teacher's limited observation space and reward function. In AlpaSim, Pisco Sour raises the distance driven per infraction of a 68M-parameter TransFuser from 1.7 to 3.1 km and of the 10B-parameter vision-language-action model FlashDrive from 0.9 to 5.6 km. Pisco gives most of the score gain, and Sour restores human driving norms at equal or higher score.

## 笔记（人工维护，生成器不碰）

1. 
