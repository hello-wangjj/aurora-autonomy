# PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.32028`
- **前沿分**：67.4 ｜ **relevance**：65.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-19 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.32028) ｜ [PDF](https://arxiv.org/pdf/2612.32028)

## 摘要

End-to-end autonomous driving has made substantial progress in routine scenarios, yet reliable decision-making in challenging long-tail scenarios remains difficult. Addressing this challenge requires policies to understand how surrounding traffic participants constrain ego motion across space and time. Inspired by the relationships among sources, potentials, and gradients in physical fields, we propose PhiDrive, a vision-language-action framework that learns traffic risk potentials before learning driving actions. Each traffic participant is modeled as a moving source of an anisotropic scalar potential, whose orientation, spatial extent, and strength are determined by its state and geometry. Temporal propagation and multi-source superposition combine these local contributions into a shared risk potential landscape. Potential values describe the spatial distribution of traffic influence, while negative gradients indicate directions of local potential decrease. To incorporate this structure into driving representations, we jointly supervise the adaptation of pretrained visual memory using potential values, spatial derivatives, and source attributes before trajectory learning. A conditional flow expert then integrates the adapted visual memory with explicit field memory to learn driving from expert trajectories, followed by Risk-GRPO policy refinement using driving rewards. PhiDrive achieves 92.84 PDMS with NAVSIM v1 evaluation and 86.29 EPDMS using v2 metrics. Stratified analysis further shows pronounced gains on difficult scenes: on 1,298 baseline-defined difficult scenes, mean PDMS improves by 86.2% before reward refinement. Risk potentials thus provide a unified, physics-inspired representation connecting traffic geometry, visual representation learning, and driving behavior.

## 笔记（人工维护，生成器不碰）

1. 
