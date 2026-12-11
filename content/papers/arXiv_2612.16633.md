# PhAIL: Real-Robot Policy Benchmarking from First Principles

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.16633`
- **前沿分**：69.1 ｜ **relevance**：65.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-10 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.16633) ｜ [PDF](https://arxiv.org/pdf/2612.16633)

## 摘要

Benchmarking physical AI across fast reactive policies, slow-thinking language models, and human teleoperators faces a practical trilemma: fixed task suites require re-running every prior model when tasks are added, pairwise arenas discard tied runs and output shifting Elo scores instead of task completion rates, and raw averages confound policy skill with lucky task or session draws. We address this from first principles with a closed-loop real-robot benchmarking framework, deployed as PhAIL (https://phail.ai). By running multi-policy batches on shared tabletop setups, an $L_2$-regularized additive log-odds model separates policy capability from task complexity and session variation, producing calibrated completion rates and 95% confidence intervals across sparse, unequal runs -- even when policies specialize across skills. Using those uncertainty estimates, an active scheduler selects which task and policy subset to run next by maximizing expected information gained per minute of lab time, automatically pairing new models and unseen tasks with fast calibrated reference policies (anchors). Validated on a 10,000-run simulation bank and deployed across 3,800 physical trials on 289 DROID tasks, PhAIL places eight robot policies, four zero-shot large language models, and human teleoperation (95.6%) on one completion scale. Video- and world-action models (61-68%) outperform standard vision-language-action policies (37-52%) across every skill family, and zero-shot OpenAI GPT-6.2 Astra leads autonomous models at 81.1%, yet every autonomous paradigm stays at or below 37% on multi-step tasks. Meanwhile, public simulator leaderboards correlate weakly with physical rankings (Kendall $τ= 0.42$-$0.50$), underscoring why continuous real-robot evaluation is essential.

## 笔记（人工维护，生成器不碰）

1. 
