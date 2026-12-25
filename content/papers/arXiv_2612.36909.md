# Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.36909`
- **前沿分**：72.5 ｜ **relevance**：66.8
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-22 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.36909) ｜ [PDF](https://arxiv.org/pdf/2612.36909)

## 摘要

Recent driving vision-language-action models (VLAs) are trained to predict explicit spatiotemporal information about their surroundings. However, our analysis reveals that this knowledge does not always translate into safe actions. For example, in roughly one-third of Qwen-Drive's NAVSIM navtest collisions, its planned trajectory intersects its own forecasts of surrounding vehicles. This suggests that the VLA's scene representation contains collision-relevant information that its action expert does not reliably act on. We demonstrate this knowing-doing gap for two recent VLAs with different types of spatiotemporal knowledge, namely Qwen-Drive and DriveVLA-W0. To address the gap, we introduce RAWD (Reweighted Attention With self-Distillation). During training, a teacher network increases the action expert's attention to hazard tokens identified by the model itself. A student learns to reproduce this behavior, so that the model can be deployed without additional inference cost. On NAVSIM navtest, RAWD reduces collisions by 29% for Qwen-Drive and 27% for DriveVLA-W0, while reducing time-to-collision violations by 25% and 19% respectively. In contrast, plain trajectory-imitation fine-tuning on the same data reduces neither. The gains transfer zero-shot to nuReasoning, reducing agent collisions by 13% and 8%, and to closed-loop evaluation on held-out AlpaSim PAI-AV scenes, reducing time-to-collision infractions by 7% and 10%. Additionally, supervision based on ground-truth perception yields smaller collision reductions than supervision guided by the model's explicit spatiotemporal knowledge. Project page: https://gergi.tech/rawd

## 笔记（人工维护，生成器不碰）

1. 
