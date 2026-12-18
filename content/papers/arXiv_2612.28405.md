# Counterfactual Value-Guided Adversarial Training in Self-Play for Robust Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28405`
- **前沿分**：61.6 ｜ **relevance**：33.5
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-17 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.28405) ｜ [PDF](https://arxiv.org/pdf/2612.28405)

## 摘要

Driving policies trained in self-play can converge to behaviors that rely on overly cooperative patterns, causing them to fail in real-world testing, where surrounding agents are not controllable and move differently. We show that this effect is even more accentuated under comfort-constrained dynamics, as it rules out infeasible short-term evasive maneuvers. Adversarial training offers a direct mitigation, but rewarding an opponent for the protagonist's failures encourages overly aggressive behaviors, such as trivial crashing, which makes the protagonist overly conservative. We introduce Counterfactual Value-Guided Adversarial Training (CoVa), which rewards a co-trained driving adversary for the attributed drop in the protagonist's predicted return, while penalizing the adversary for actual collisions. We obtain an attributable learning signal by masking only the adversary from the protagonist's observation and comparing the critic's predictions with and without it. The resulting counterfactual value guidance is dense, pair-specific, and requires neither a differentiable simulator nor a privileged expert. An exploration reward additionally drives the adversary to force the protagonist into novel states with inaccurate value estimates. This expands the set of challenging scenarios, ensuring the adversary discovers a wide diversity of protagonist weaknesses. On held-out high-interaction WOMD scenes, CoVa cuts the at-fault collision rate of a comfort-constrained policy under IDM traffic from 34.5% to 9.5% while improving goal reaching, and it transfers to non-reactive log replay, unseen learned behaviors, and the interPlan long-tail benchmark. It also improves policies with unconstrained classic dynamics.

## 笔记（人工维护，生成器不碰）

1. 
