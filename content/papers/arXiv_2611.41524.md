# GenOne: Generate Once, Render Multiple Views for Multi-Camera Driving Video Generation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41524`
- **前沿分**：60.1 ｜ **relevance**：33.0
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.41524) ｜ [PDF](https://arxiv.org/pdf/2611.41524)

## 摘要

Multi-camera video generation is essential for driving world models. However, existing methods typically generate a separate video representation for each camera, repeatedly synthesizing overlapping scene content while requiring additional mechanisms to maintain cross-view consistency, which introduces substantial redundancy and computational overhead. We present GenOne, a \textit{generate once, render multiple views} framework that replaces separate camera-specific video representations with a compact, unified global scene-token representation. By representing shared scene content only once, GenOne greatly reduces the number of tokens required for generation, decoupling the generative cost from the number of output cameras. To achieve this, we develop a scene tokenizer that consolidates multi-camera videos into shared scene tokens, which can be decoded into multiview videos. We further train a flow-matching model to generate these global scene tokens for efficient multiview video generation. Experiments demonstrate that GenOne substantially accelerates multi-view video generation with competitive visual quality.

## 笔记（人工维护，生成器不碰）

1. 
