# Denoising Predictive Coding: End-to-End Generative World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.07941`
- **前沿分**：60.4 ｜ **relevance**：63.1
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-04 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.07941) ｜ [PDF](https://arxiv.org/pdf/2612.07941)

## 摘要

World models predict how an environment evolves from past observations and actions, a basis for policy learning and planning. Real-world observations are partial and bury high-level structure in perceptual detail, calling for a stochastic world model whose representation is learned end to end with the dynamics. However, existing stochastic world models predict in pixels or in reconstruction-oriented VAE features fixed before the dynamics are learned. To address this, we propose Denoising Predictive Coding (DPC), which turns a video generative model into a Joint-Embedding Predictive Architecture (JEPA): its high-level representation is learned end to end by predictive coding with the denoising loss itself, the error in denoising future latents from past ones. On real-world driving and navigation, DPC improves over a frozen representation and deterministic prediction. DPC-WAM, our World-Action Model trained from scratch on 4,500 hours of robot data, is comparable to recent vision-language-action and world-action models with far fewer parameters.

## 笔记（人工维护，生成器不碰）

1. 
