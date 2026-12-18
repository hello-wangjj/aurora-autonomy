# Think, SteerACT, and Verify: Orchestrating Intent-Driven Robot Systems in Real Time

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.24688`
- **前沿分**：68.0 ｜ **relevance**：50.4
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-15 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.24688) ｜ [PDF](https://arxiv.org/pdf/2612.24688)

## 摘要

End-to-end robot foundation models, such as vision-language-action (VLA) and world action models (WAMs), face two bottlenecks in long-horizon manipulation. First, fine-tuning pretrained backbones on robot data causes catastrophic forgetting. Second, jointly training vision, language, and action in one model creates prohibitive data demands. Meanwhile, existing hierarchical or modular pipelines remain cumbersome, relying on heavy VLA/WAM controllers or complex external toolchains with high latency. To address these limitations, we present Think, SteerACT, and Verify (TSV), a lightweight dual-timescale framework that keeps pretrained backbones frozen. Outside the control loop, Think plans instruction-focus subtasks and is invoked on demand only for goal review and replanning. At control rate, SteerACT guides a frozen visual encoder with spatial attention bias and anchored temporal memory (16.6 ms per call; $11.5\times$ and $34\times$ lower per-call latency than $π_{0.5}$ and Fast-WAM), while Verify runs asynchronously on the same features to drive transitions and flush stale chunks. Across 7,050 simulation trials, our 470M-parameter policy achieves 98.70% on LIBERO, 48.07% on LIBERO-CF ($>2\times$ $π_{0.5}$), and 52.28% on LIBERO-Dynamic. Moreover, trained on 450 real-robot demonstrations without VLA pretraining, TSV reaches 71.7% across eight generalization probes (480 trials), outperforming $π_{0.5}$ by 27.1%.

## 笔记（人工维护，生成器不碰）

1. 
