# TILDE: Teacher-in-the-Loop Distillation from Embodied Foundation Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.25376`
- **前沿分**：60.7 ｜ **relevance**：33.2
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-10-23 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2610.25376) ｜ [PDF](https://arxiv.org/pdf/2610.25376)
- **信号**：▲ 2

## 摘要

Large-scale action pretraining equips Embodied Foundation Models (EFMs) with strong manipulation capabilities, with particular strengths in generalization and closed-loop robustness, but reproducing such pretraining requires substantial robot data and computation. To transfer these capabilities from pretrained EFMs to policies without action pretraining, we introduce TILDE (Teacher-In-the-Loop Distillation from EFMs), which synergizes on-policy distillation at student-induced states with learning from teacher-executed recovery trajectories. We further propose AutoDAgger, an autonomous data aggregation pipeline in which a robotic reward model is utilized to monitor task progress and trigger teacher intervention, thereby collecting recovery experience without human monitoring or manual control. AutoDAgger accelerates recovery-trajectory collection by more than 2times compared with the human-in-the-loop method. By unifying learning from demonstrations, on-policy teacher supervision, and teacher's corrective behavior, TILDE improves task performance by up to 4.1times over behavior cloning across three real-world tasks and supports effective cross-architecture distillation.

## 笔记（人工维护，生成器不碰）

1. 
