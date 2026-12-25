# World2Code: Rethinking the Role of Video Diffusion in Code World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.41084`
- **前沿分**：65.8 ｜ **relevance**：34.7
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-24 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.41084) ｜ [PDF](https://arxiv.org/pdf/2612.41084)

## 摘要

Video world models leverage video diffusion models to generate dynamic and interactive virtual worlds, yet struggle to maintain persistent world states and causal consistency. Code World Models (CWMs) address these challenges through executable code and explicit 3D proxies. However, their reliance on detailed geometric proxies makes complex dynamics costly to model and often reduces video models to passive renderers. We introduce World2Code, a framework that integrates coarse-conditioned or freely generated video with inverse code world modeling to achieve both world controllability and generative flexibility. Our key idea is to leverage video models for world creation and dynamic event generation, while using executable code to maintain persistent states and govern causal interactions. Starting from a real-world, coarse-conditioned, or freely generated video, World2Code recovers an executable world with editable physical properties, interaction rules, and autonomous agent policies through geometric reconstruction, semantic reasoning, and physics-based verification. During world evolution, we introduce coarse-grained event proxies that allow video models to synthesize complex motions, interactions, and secondary effects without explicitly modeling every detail. Inspired by recursive self-improvement (RSI), we establish a feedback loop between video generation and inverse world modeling, progressively converting generated content into explicitly controllable world states. Qualitative results across diverse scenes demonstrate that World2Code transforms monocular videos into interactive 3D worlds supporting free exploration, causal interventions, and rich dynamic generation.

## 笔记（人工维护，生成器不碰）

1. 
