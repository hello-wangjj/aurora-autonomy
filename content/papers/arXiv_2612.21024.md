# ReGen: Agentic Video World Modeling with Synergized Reasoning and Generation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.21024`
- **前沿分**：70.4 ｜ **relevance**：51.1
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-13 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.21024) ｜ [PDF](https://arxiv.org/pdf/2612.21024)

## 摘要

Video world models aim to simulate environmental dynamics under interaction. However, most existing approaches entangle transition reasoning with pixel-level generation within a single model, thereby limiting narrative continuity and long-horizon coherence. We reformulate video world modeling as an agentic process that synergizes reasoning and generation, and present ReGen, which couples a streaming vision-language planner with a causal diffusion generator. At each step, the planner infers a structured action-state specification from history, while the generator realizes it as the next video segment. The planner further verifies the outcome and decides to continue, end, or re-generate, forming a closed-loop sense-plan-act-verify pipeline. To support this formulation, we carefully construct a large-scale action-grounded video dataset with over 2M segments that instantiates the planner-generator interface, and introduce action-grounded reward alignment that turns the action specification into an enforced reward and mitigates semantic drift across segments. Experiments show that ReGen improves long-horizon narrative coherence over prior work, supporting autonomous long-horizon rollouts without step-by-step user intervention.

## 笔记（人工维护，生成器不碰）

1. 
