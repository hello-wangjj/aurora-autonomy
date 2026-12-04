# System-Level Pipeline Architectures for Eliminating Inference and Data Redundancy in Autonomous Robots

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.04953`
- **前沿分**：68.7 ｜ **relevance**：50.6
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.04953) ｜ [PDF](https://arxiv.org/pdf/2612.04953)

## 摘要

Autonomous robots increasingly rely on vision-language and vision-language-action models for perception and reasoning, but running these models at every control step repeats work whose results are often still valid. This survey examines system-level approaches to reducing this redundancy through three complementary dimensions: scheduling, which determines when expensive inference is invoked; reuse, which retains previously computed results across the perception-to-action pipeline; and execution, which determines how the remaining computations are performed, where they run, and which results the controller must wait for. We classify scheduling methods by their invocation signals, reuse methods by the representations they retain, and execution methods by how they organize computation, overlap inference with action, and distribute work across devices. Across these dimensions, we analyze design assumptions, computational trade-offs, and reported effects on latency and task performance. Our review highlights that reducing computation or action waiting can leave the controller acting on older information, with consequences that depend on task dynamics and when updated actions take effect. Reported efficiency gains also depend on model architecture, hardware, and evaluation metrics, limiting direct comparisons across studies. We outline research directions in freshness-aware scheduling, coordinated reuse, adaptive execution under variable delays, and system-level evaluation of closed-loop responsiveness.

## 笔记（人工维护，生成器不碰）

1. 
