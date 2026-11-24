# WeaveVLA: 3D Relational Grounding for Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.31126`
- **前沿分**：63.3 ｜ **relevance**：49.0
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-24 ｜ **来源**：papers_cool（多源：papers_cool、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2611.31126) ｜ [PDF](https://arxiv.org/pdf/2611.31126)
- **信号**：▲ 7

## 摘要

Vision-language-action (VLA) models leverage pretrained vision-language representations for instruction-conditioned robot control, yet their understanding of task-relevant 3D relations and how these relations evolve during manipulation remains largely implicit. To address this challenge, we introduce \textbf{WeaveVLA}, a framework that enhances VLA action generation by explicitly modeling task-relevant relative 3D relations and maintaining relational context across observations. WeaveVLA employs a task-conditioned sparse graph neural network to encode relative 3D relations among objects, the gripper, and nearby references. Pair-specific recurrent edge states integrate geometric evidence across observations to maintain evolving spatial context. A learned-query readout summarizes the updated graph representations into compact relational tokens, which condition the action expert alongside the original vision-language context. An auxiliary geometry reconstruction objective further encourages spatial structure preservation. We instantiate WeaveVLA on StarVLA-GR00T and $π_{0.5}$, achieving over 98\% average success on LIBERO with both backbones. On LIBERO-Plus, WeaveVLA improves success from 74.9\% to 82.0\% and from 85.7\% to 87.8\%, respectively, with additional improvements on CALVIN D$\rightarrow$D. On three real-world tasks, the StarVLA-GR00T-based variant improves average success from 55.6\% to 70.0\% under standard conditions and from 33.3\% to 53.3\% under OOD perturbations, surpassing the $π_{0.5}$ baseline in both settings.

## 笔记（人工维护，生成器不碰）

1. 
