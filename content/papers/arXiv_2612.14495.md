# Hybrid Episodic-Recurrent Memory-Augmented Vision-Language-Action Models for Long-Horizon Manipulation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14495`
- **前沿分**：66.0 ｜ **relevance**：49.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-09 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.14495) ｜ [PDF](https://arxiv.org/pdf/2612.14495)

## 摘要

Vision-Language-Action (VLA) models have emerged as a powerful paradigm for closed-loop robot control, yet their limited memory remains a critical bottleneck for long-horizon embodied manipulation. Existing memory-augmented VLAs typically rely on short temporal windows, recurrent memory, or keyframe-based visual memories. These approaches either emphasize recent context, compress away long-range information, or commit to keyframes before later decisions reveal what is needed, making it difficult to jointly maintain temporal continuity and preserve task-relevant evidence over long horizons. To address these limitations, we propose \textbf{HERM-VLA}, a Hybrid Episodic-Recurrent Memory Vision-Language-Action model that pairs a compact working state with fine-grained episodic memory accessed through query-dependent retrieval. The \textbf{Recurrent Working Memory} summarizes task progress in a small latent state updated at every decision, while the \textbf{Episodic Evidence Memory} stores backbone visual representations of past camera views. The backbone accesses this memory through hybrid memory attention in several layers, where each attention query attends to the current context together with a fixed number of the most relevant stored views. This hybrid design allows HERM-VLA to maintain temporal continuity and retrieve task-relevant evidence on demand, while keeping the token-level attention cost constant as the history grows. Extensive experiments on RMBench show that HERM-VLA surpasses the strongest prior method by 15.8 points in average success rate, demonstrating its effectiveness.

## 笔记（人工维护，生成器不碰）

1. 
