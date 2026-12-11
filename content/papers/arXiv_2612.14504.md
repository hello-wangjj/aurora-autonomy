# InteractVLA: Self-Improving Autonomous Driving through Imagined Interaction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14504`
- **前沿分**：69.5 ｜ **relevance**：65.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-09 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.14504) ｜ [PDF](https://arxiv.org/pdf/2612.14504)

## 摘要

Vision-Language-Action (VLA) models have shown strong potential for autonomous driving, yet their learning remains largely confined to fixed offline demonstrations. Such offline training provides little supervision from the states and consequences induced by the policy's own decisions, limiting continual self-improvement. We present InteractVLA, a framework for self-improving autonomous driving through imagined interaction. Rather than using predicted futures only for reasoning or action evaluation, InteractVLA converts action-conditioned future transitions into multi-step policy-induced experience for policy optimization. To enable efficient imagined interaction, we introduce an Asymmetric Action-Transition Dual Transformer that jointly performs action generation and transition modeling within a single forward pass, while compact transition tokens capture action-induced changes without reconstructing complete future observations. We further propose interaction-aware feedback to maintain reliable supervision as imagined states deviate from logged traffic, together with an interaction-specific return-to-go objective for temporal credit assignment under GRPO. On NAVSIM v1, NAVHARD, and Bench2Drive, InteractVLA achieves 93.2 PDMS, 41.2 EPDMS, and a Driving Score of 91.13, respectively. Under 5-second continued planning on NAVSIM, it achieves 88.3 PDMS, outperforming DynVLA by 8.4 points. These results demonstrate the effectiveness of learning from imagined interactions for self-improving autonomous driving.

## 笔记（人工维护，生成器不碰）

1. 
