# SHARC-Drive: Hardware-Aware Simulation for Real-Time Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.41626`
- **前沿分**：63.7 ｜ **relevance**：64.1
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-25 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.41626) ｜ [PDF](https://arxiv.org/pdf/2612.41626)

## 摘要

Control algorithms for autonomous vehicles are often designed assuming instantaneous computation, while processor architectures are typically evaluated on generic workloads. When a controller runs on constrained embedded hardware, the computation time may exceed the sampling period, causing deadline misses that degrade performance and can compromise safety. We present a co-simulation framework that couples SHARC (Simulator for Hardware Architecture and Real-time Control) with the CARLA driving simulator to evaluate how hardware and controller design choices jointly affect closed-loop safety. The framework simulates the controller on a parameterized cycle-accurate processor model, producing realistic computation delays that feed back into a high-fidelity vehicle simulation. We evaluate controllers across different driving scenarios and processor configurations. Results show that the deadline miss rate depends strongly on the hardware parameters and that a high miss rate causes collisions in safety-critical scenarios.

## 笔记（人工维护，生成器不碰）

1. 
