# One Memory, Three Interfaces: Aligned Latent Codes for Shared World Memory and the Capacity-Interference Limit

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05638`
- **前沿分**：60.6 ｜ **relevance**：33.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.05638) ｜ [PDF](https://arxiv.org/pdf/2612.05638)

## 摘要

World models now keep persistent, geometry-consistent latent memory, but each consumer rebuilds its own copy: a latent cache for video generation, a rendered snapshot for language queries, a token bank for action policies. The same opened drawer is stored three times, and the copies can disagree. Recent "unified" models share a backbone, attention or an action vocabulary, not the memory itself. We propose BindGram, an alignment representation that makes one latent memory readable and writable by a generative, a language-query and an action interface while every backbone stays frozen. The test is cross-interface transfer: memory written through one interface must be read correctly through another. Two results delimit when this is possible. A capacity-interference lower bound shows that below a critical code budget no encoder can drive all three interface distortions to zero; interference is moved, never removed. A transfer bound shows that cross-interface error is at most the adapter's Lipschitz constant times the write-alignment residual, and is tight. In a controlled synthetic domain, constraining the write side raises cross-interface consistency from chance to 0.94, while an unconstrained shared store reaches only 0.43. We also evaluate on embodied generation, question answering and manipulation benchmarks.

## 笔记（人工维护，生成器不碰）

1. 
