# KKT-Inspired Learning for Balancing Safety and Progress in Driving Planners

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22782`
- **前沿分**：73.7 ｜ **relevance**：82.1
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.22782) ｜ [PDF](https://arxiv.org/pdf/2612.22782)

## 摘要

End-to-end driving planners predominantly rely on imitation learning, which implicitly entangles safety, progress, and other driving objectives within expert trajectories. Motivated by the distinct roles of safety constraints and progress optimization, we propose an asymmetric learning framework that combines explicit physical safety supervision with imitation learning. Inspired by the first-order structure of constrained optimization, we establish gradient-oriented design principles for safety penalties (boundary sensitivity, far-field gradient decay, and bounded constraint activation) and construct continuous, physically grounded penalties with state-dependent optimization behavior. For progress, we transfer coordinated safety-progress behaviors from offline scored trajectories, selecting near-optimal targets that minimize initial imitation discrepancy within a bounded quality tolerance. Controlled experiments reveal a positive interaction between explicit safety supervision and near-optimal expert learning, without additional network parameters or inference overhead. On NAVSIM, our supervised lightweight planning head achieves 92.3 PDMS, the highest among compared single-view direct planners. Code is available at https://github.com/lechenh/KKT-Driving

## 笔记（人工维护，生成器不碰）

1. 
