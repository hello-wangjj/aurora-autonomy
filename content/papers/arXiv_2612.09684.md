# Fully autonomous long-horizon robotic in vivo surgery enabled by structural priors and embodied foundation model

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.09684`
- **前沿分**：61.4 ｜ **relevance**：33.4
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-06 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.09684) ｜ [PDF](https://arxiv.org/pdf/2612.09684)

## 摘要

Embodied foundation models have enabled robots to acquire versatile surgical skills. However, deploying these models for long-horizon in vivo surgery remains challenging, as respiratory motion and anatomical variation amplify intraoperative uncertainty and in vivo data are scarce owing to high costs and ethical constraints. Here we present SharpSurg, the first foundation-model-based surgical system to autonomously conduct long-horizon in vivo laparoscopic workflows on a commercial Toumai multi-arm surgical robot. The system integrates a trustworthy task planner guided by surgical structural priors, a confidence-quantification-based anomaly management module for diagnosis and recovery, and a phase-conditioned vision-language-action model to execute surgical skills adapting to respiratory motion directly from laparoscopic observations. With in vivo data comprising less than 2% of the training set, SharpSurg successfully completed 25-subtask cholecystectomy workflows in all three unseen live pigs. It resolved all 41 intraoperative anomalies without continuous supervision, autonomously recovering from 36 execution anomalies and proactively requesting surgeon takeover for five events requiring human intervention. Rather than acting blindly under low confidence, SharpSurg recognizes when to proceed on its own and when to seek assistance. SharpSurg generated respiration-synchronized motion patterns matching human demonstrations (speed correlation r = 0.925) while improving operational consistency by 56% compared with an expert surgeon. These results show that foundation models guided by structural priors offer a promising path toward greater surgical autonomy.

## 笔记（人工维护，生成器不碰）

1. 
