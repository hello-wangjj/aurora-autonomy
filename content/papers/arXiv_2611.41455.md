# Zetta-RSR: Scaling VLA Post-Training with Interface-Guided Real-Sim-Real Data Collection

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41455`
- **前沿分**：64.4 ｜ **relevance**：64.3
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.41455) ｜ [PDF](https://arxiv.org/pdf/2611.41455)

## 摘要

Continual post-training of vision-language-action (VLA) models is constrained by the cost of human data collection. We propose Zetta-RSR, which bootstraps multiple rounds of autonomous data collection and training through Real--Sim--Real from a small set of human demonstrations. In simulation, the agent explicitly explores the VLA's capability boundary and constructs skill interfaces grounded in states observable across domains to guide skill handoff and failure recovery on the real robot. Verified real-world corrective trajectories are used to post-train the VLA, and its updated capability boundary guides exploration in the next round, progressively transforming the agent's external assistance into the policy's autonomous action capabilities. In evaluations on an ARX Lift robot with pi0.5 and GR00T, Zetta-RSR uses 6 hours of additional human effort to collect valid trajectories equivalent to 48 hours of human data collection, and improves OOD success rate by 51.6 percentage points while reducing agent takeover rate by 24.3 percentage points through multiple iterations.

## 笔记（人工维护，生成器不碰）

1. 
