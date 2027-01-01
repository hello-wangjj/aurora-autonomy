# ACA: Adaptive Action Chunking for Efficient Vision-Language-Action Asynchronous Inference

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.44403`
- **前沿分**：60.6 ｜ **relevance**：63.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-28 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.44403) ｜ [PDF](https://arxiv.org/pdf/2612.44403)

## 摘要

In real-time vision-language-action (VLA) execution, adaptive action chunking determines not only how long the robot executes without new feedback, but also the time window available to hide the latency of the next asynchronous inference. Given the selected chunk length, the inference start time must be carefully scheduled: starting too early leads to stale observations and premature results that remain buffered until handover, whereas starting too late risks delaying the next prediction and stalling robot execution. We present ACA, a training-free framework for Adaptive Action Chunking for VLA Asynchronous Inference that addresses these two sequentially dependent decisions. ACA first extracts action-level tail activity from intermediate states of a single flow matching denoising trajectory and selects the longest execution prefix within a cumulative risk budget. With the execution boundary fixed, it then minimizes an asymmetric empirical timing cost over recent latency samples to balance late-arrival waiting against early-result buffering. At handover, ACA aligns the new prediction with executed actions while preserving the pretrained policy and its decoder. In simulation, ACA achieves $1.30$--$1.57\times$ end-to-end speedups while maintaining comparable success rates. In real-world experiments, ACA improves average success by 6 percentage points and achieves a $1.66\times$ end-to-end speedup over $π_{0.5}$.

## 笔记（人工维护，生成器不碰）

1. 
