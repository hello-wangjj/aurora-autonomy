# Adapting Vision-Language-Action Policies to Moving Objects with Kinematic Residuals

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41679`
- **前沿分**：61.4 ｜ **relevance**：63.4
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2611.41679) ｜ [PDF](https://arxiv.org/pdf/2611.41679)

## 摘要

Vision-language-action (VLA) policies are developed mostly in quasi-static scenes and degrade sharply once the target object moves. The action chunks that realize the same grasp differ for every object velocity, and standard fine-tuning leaves the policy to learn this dependence from limited motion diversity. We propose Kinematic Residual Adaptation (KRA), which removes the predictable part of this dependence from the learning problem. KRA integrates a planning-time constant-acceleration forecast into object displacement over the action horizon and subtracts it from the translational targets of each demonstrated chunk. It then fine-tunes a pretrained flow-based VLA on the residual chunks and restores the same displacement after sampling. Training and generation are linked by an exact, invertible change of action coordinates that keeps the backbone's flow-matching objective and sampler. During execution, bounded velocity innovation adds a displacement-error correction without re-querying the policy. With simulator-state velocity, KRA raises the average success of a velocity-conditioned DynamicVLA on a low-clutter variant of the Dynamic Object Manipulation benchmark from 25.9\% to 30.8\%, improves three other VLA backbones, and increases moving-target tracking coverage at training and held-out speeds.

## 笔记（人工维护，生成器不碰）

1. 
