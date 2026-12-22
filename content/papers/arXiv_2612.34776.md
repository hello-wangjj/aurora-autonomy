# AutoRSI: Recursive Self-Improvement for End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34776`
- **前沿分**：70.6 ｜ **relevance**：81.2
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34776) ｜ [PDF](https://arxiv.org/pdf/2612.34776)

## 摘要

End-to-end driving models rely heavily on large datasets but make limited use of their own planning experience. Can they continue to improve without collecting new driving data? AutoRSI is a framework for recursive selfimprovement in end-to-end autonomous driving. Its Future Motion Encoder (FME) maps current observations to a representation of future motion, enabling the planner to retrieve past driving experiences relevant to the current scene. Simulation-verified trajectories from these experiences guide the search for new plans, while a Recursive Score Corrector (RSC) learns to reduce bias in candidate scores. In each round, the updated planner revisits the same training scenes and adds better trajectories to memory. Its selection errors guide the training of the next corrector. Experiments on the NAVSIM benchmark show that after four recursive updates, all three planners achieve a mean PDMS above 96 on NAVTEST, with the highest mean 96.3 PDMS and 92.4 EPDMS.

## 笔记（人工维护，生成器不碰）

1. 
