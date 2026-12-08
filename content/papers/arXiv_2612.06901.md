# Clutch: Reasoning by Consequence with Selective Chain-of-Thought for Driving VLAs

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.06901`
- **前沿分**：63.8 ｜ **relevance**：64.1
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-04 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.06901) ｜ [PDF](https://arxiv.org/pdf/2612.06901)

## 摘要

Embodied agents must decide when explicit reasoning improves an action, and then carry out the action the reasoning states. Driving vision-language-action models (VLAs) write their reasoning as a chain of thought (CoT) before they output a trajectory, yet always using CoT yields small gains over never using it and can even degrade driving performance. Across six VLAs, we find that CoT improves driving performance when the car must act, such as passing a stopped car or taking a turn, and degrades it when the car should keep going in its lane. CoT degrades driving performance for two reasons: the CoT can be wrong, or the trajectory can fail to `listen' to a right CoT. We train a router, Clutch, that decides whether to execute the trajectory generated with CoT or the one generated without it, so that the car does not act on a wrong CoT. The trajectory fails to listen because its decoder learns to rely on the high-dimensional sensor input, which predicts the driver's action in most scenes. Counterfactual supervision removes this shortcut: we train the decoder on CoTs that state a different action, each paired with a trajectory that carries it out. Clutch outperforms always and never using CoT for every VLA in every evaluation and achieves over $7\times$ the gain of a prior router. With counterfactual supervision, CoT improves driving performance over $4\times$ more when the car must act, and Clutch achieves its largest closed-loop gain. These findings echo a lesson from human cognition: the value of reasoning depends on both its influence on action and the judgment to use it selectively.

## 笔记（人工维护，生成器不碰）

1. 
