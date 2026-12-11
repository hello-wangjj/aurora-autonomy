# FAWN: Future-Aligned World-Model Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14854`
- **前沿分**：62.4 ｜ **relevance**：78.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-09 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.14854) ｜ [PDF](https://arxiv.org/pdf/2612.14854)

## 摘要

Image-goal visual navigation requires predicting navigation trajectories toward visually specified targets while generalizing across diverse environments. Existing navigation world models often rely on future visual generation and candidate trajectory evaluation, introducing substantial computational overhead. In this paper, we propose FAWN (Future-Aligned World-Model Navigation) to directly predict navigation waypoints from future latent visual states. Given a goal image and a history of visual observations, a goal-conditioned transition model and an autoregressive forward model predict future latent representations without explicit action inputs or RGB reconstruction. A future-aligned decoder then maps each future latent state to its corresponding waypoint, directly connecting visual dynamics prediction with navigation trajectory generation. The framework is jointly trained using waypoint supervision and latent future prediction objectives. FAWN achieves competitive or superior performance across diverse benchmarks, generalizing effectively to the unseen EgoWalk dataset. In zero-shot closed-loop navigation on Habitat MP3D, it raises success rates at the 1 m and 0.2 m thresholds by about 11 and 30 percentage points over the strongest world-model baseline, RAE-NWM, while running $\sim$8,300$\times$ faster.

## 笔记（人工维护，生成器不碰）

1. 
