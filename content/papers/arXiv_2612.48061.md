# LaGym: Optimizing Autonomous Driving through Closed-Loop Interaction with Latent World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.48061`
- **前沿分**：75.2 ｜ **relevance**：67.6
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.48061) ｜ [PDF](https://arxiv.org/pdf/2612.48061)

## 摘要

Latent world models offer an efficient way to anticipate the consequences of driving actions. However, existing methods on real-world driving data use these predictions for planning, without closed-loop interaction for policy learning. To close this gap, we introduce LaGym, the first latent world model framework that supports end-to-end policy learning and closed-loop interaction in real-world driving scenes. Starting from sensor observations and ego state, an end-to-end policy repeatedly plans from imagined states. To train the framework, we construct LaGym-Data through targeted trajectory sampling in reconstructed real driving scenes, providing action-conditioned sensor sequences and offline reward supervision. Latent rollouts avoid image synthesis, enabling efficient model-based RL and test-time optimization (TTO). Both use learned dynamics and rewards without further simulator interaction or externally computed rewards. LaGym achieves state-of-the-art closed-loop performance with an HD-Score of 42.1 on HUGSIM and a scene score of 91.04 on AlpaSim nuPlan. It also delivers leading safety-critical performance with a driving score of 68.98 on NavSafe-$\infty$ and competitive open-loop performance with a PDMS of 90.9 on NAVSIM v1. Code is available at https://github.com/OpenDriveLab/LaGym.

## 笔记（人工维护，生成器不碰）

1. 
