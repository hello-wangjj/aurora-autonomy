# Dependency-guided Partitioning and Scheduling for Accelerating Vision-Language-Action Inference

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28082`
- **前沿分**：69.9 ｜ **relevance**：51.0
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-17 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.28082) ｜ [PDF](https://arxiv.org/pdf/2612.28082)

## 摘要

Diffusion-based vision-language-action (VLA) models incur substantial computation and data movement during iterative action generation, challenging real-time robot control. Identifying reusable computation across these iterations is difficult because reuse boundaries depend on model-specific attention and conditioning mechanisms. We introduce VLA-DPS, a dependency-guided partitioning and scheduling framework for accelerating VLA inference without approximating the original computation. Starting from annotated inputs, VLA-DPS propagates dependencies through a captured dataflow graph to extract reusable and atomic subgraphs, minimizing redundancy as well as enhancing pipeline flexibility. Its runtime manages boundary tensors and overlaps subgraph execution while preserving the original intermediate and output values. Evaluated on LIBERO and DROID, VLA-DPS achieves average amortized inference speedups of 1.82$\times$, 1.73$\times$, and 1.45$\times$ for GR00T-N1.6, GR00T-N1.7, and $π_{0.5}$, respectively.

## 笔记（人工维护，生成器不碰）

1. 
