# AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03209`
- **前沿分**：66.4 ｜ **relevance**：49.9
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-02 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.03209) ｜ [PDF](https://arxiv.org/pdf/2612.03209)

## 摘要

Recent work has explored augmenting Vision-Language-Action (VLA) models with Chain-of-Thought (CoT) reasoning to improve robotic manipulation by generating intermediate deliberative representations prior to action prediction. While CoT can improve task performance, it also introduces significant inference overhead and may even degrade performance in simple or unambiguous situations where direct action prediction is sufficient. This raises a practical question for closed-loop robot control: When is reasoning necessary before acting? To address this, we propose Action-Uncertainty-Conditioned Chain-of-Thought (AUC-CoT), a training-free, inference-time framework for token-based VLA models that invokes CoT reasoning based on action uncertainty. A key challenge is measuring uncertainty over tokenized actions. Unlike language tokens, action tokens are discretized values of continuous motions, yet existing measures such as entropy treat them as unordered categories. We therefore propose Action-Uncertainty Metric, which incorporates distances between action bins to capture ambiguity between meaningfully different actions. CoT reasoning is triggered only when the resulting action-uncertainty score exceeds a threshold; otherwise, the model executes the action directly. Empirical results on four tasks of the LIBERO benchmark show that (i) AUC-CoT preserves or improves task success while reducing inference latency by more than 79%, and (ii) our Action-Uncertainty Metric identifies decision-critical moments more accurately than entropy.

## 笔记（人工维护，生成器不碰）

1. 
