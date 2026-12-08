# RAMACoBench: A Real-Time Asynchronous Closed-Loop Benchmark for Autonomous Driving under Realistic Temporal Constraints

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10347`
- **前沿分**：63.8 ｜ **relevance**：79.1
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-07 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.10347) ｜ [PDF](https://arxiv.org/pdf/2612.10347)

## 摘要

As autonomous driving models become increasingly capable and computationally intensive, balancing model complexity with real-time execution has emerged as a crucial challenge. However, many existing closed-loop benchmarks still rely on synchronous lockstep execution, where the simulation environment remains frozen during algorithm computation. As a result, runtime latency and its impact on actuation timing are largely masked, obscuring temporal misalignment among observation, decision-making, and actuation. Meanwhile, route-level aggregate metrics provide limited insight into how driving performance evolves over sustained operation. To address these limitations, we present RAMACoBench, a real-time asynchronous closed-loop benchmark designed to capture the temporal characteristics of real-world autonomous driving systems. Through process separation and asynchronous execution, RAMACoBench decouples the driving pipeline from environment progression, allowing actual runtime latency to directly affect actuation timing and naturally expose decision delays, information staleness, and other temporal pressures encountered in real-world deployment. On this foundation, RAMACoBench integrates sustained long-horizon operation with online time-resolved evaluation and introduces a hierarchical multidimensional evaluation system for fine-grained performance assessment. Experimental results show that the asynchronous mechanism of RAMACoBench effectively exposes temporal effects obscured by synchronous lockstep execution, while the relative performance of representative driving methods differs from that observed in mainstream synchronous benchmarks. Long-horizon experiments further reveal method-specific performance patterns and bottlenecks during sustained closed-loop operation. Overall, RAMACoBench provides a unified benchmark for system-level closed-loop evaluation under realistic temporal constraints.

## 笔记（人工维护，生成器不碰）

1. 
