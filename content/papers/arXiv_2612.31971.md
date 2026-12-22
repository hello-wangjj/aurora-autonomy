# Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.31971`
- **前沿分**：72.3 ｜ **relevance**：66.7
- **主题**：端到端 / VLA 自动驾驶、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-19 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.31971) ｜ [PDF](https://arxiv.org/pdf/2612.31971)

## 摘要

Reasoning is expected to help vision-language-action (VLA) models drive in out-of-distribution (OOD) situations. However, recent works challenge this expectation, showing that reasoning tokens bear little causal relationship to the predicted actions. This raises the question of how reasoning VLAs act in extreme driving cases and OOD situations. This work provides a systematic view of the problem. Our analysis shows that reasoning carries real information, but it is systematically \emph{ignored} during trajectory production in normal driving. In most driving scenes the vehicle only needs to go straight ahead, so the models learn to produce their final straight driving action without the need of reading the reasoning tokens. In OOD and extreme driving situations, the reasoning tokens become significantly more relevant to the trajectory, yet they continue to be ignored. This combination is the root cause of the weak causal relationship between reasoning and action. We propose a method, named Reasoning Enforcement (REnF), that strengthens the influence of the reasoning tokens during trajectory sampling. One important observation is that in extreme driving and OOD situations, the reasoning model is also more likely to hallucinate. To limit the consequences of hallucinated reasoning in these cases, we propose the VLA Trajectory Scorer (VLATS), a scorer trained on NavSIM with trajectories from the VLAs and from REnF. It detects the trajectories, obtained through reasoning, that would cause accidents with other objects or leave the map. Together, REnF and VLATS achieve 15\% to 35\% improvement on OOD settings and hard driving cases.

## 笔记（人工维护，生成器不碰）

1. 
