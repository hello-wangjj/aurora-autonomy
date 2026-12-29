# Narua-0: An Agentic-Native Model for Embodied Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.42510`
- **前沿分**：71.3 ｜ **relevance**：66.4
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-26 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.42510) ｜ [PDF](https://arxiv.org/pdf/2612.42510)

## 摘要

Agentic navigation offers a clear path toward general embodied navigation. Prior systems, however, still rely either on end-to-end vision-language-action (VLA) models trained on millions of samples or on closed frontier models hosted in the cloud that prevent onboard deployment. We introduce Narua-0, the first agentic-native navigation model built inside an embodied harness. Inside this harness, Narua-0 plans, observes, and recovers from errors without remote models or dense action prediction, while remaining compact enough for onboard deployment. To collect closed-loop supervision over long routes, we propose Autonomous Rollout with Ground-Truth-Guided Recovery (ARGR), which turns failed rollouts into clean trajectories containing realistic errors and recovery steps. After post-training inside the harness, Narua-0 reaches 71.5% success on R2R-CE and 73.3% on RxR-CE from only 4.3k simulation episodes and 18 H100 GPU-hours, lifting the base model from 9.3% and 10.4%. It outperforms zero-shot closed VLM systems and matches or exceeds large VLAs using $20\times$ to $200\times$ less training compute. Trained only in simulation, the frozen model transfers zero-shot to real-world deployment and long-horizon reconstructed scenes. Compact agentic-native models can therefore generalize across scenes and embodiments with far less data.

## 笔记（人工维护，生成器不碰）

1. 
