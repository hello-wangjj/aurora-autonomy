# GaLaDrive: An Efficient World-Action Model in Semantic Gaussian Latent Space

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22137`
- **前沿分**：64.2 ｜ **relevance**：34.3
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-14 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.22137) ｜ [PDF](https://arxiv.org/pdf/2612.22137)

## 摘要

World-action models (WAMs) support predictive planning for autonomous driving by jointly learning future world states and driving actions. Most existing WAMs build on video generation models, which must capture both scene dynamics and visual appearance. These methods typically rely on large pretrained video generation models, resulting in high parameter counts and inference costs. We therefore ask whether a compact 3D semantic scene representation can provide more direct information about world dynamics for planning, without making visual appearance the prediction target. We propose GaLaDrive, an efficient WAM that models world dynamics in semantic Gaussian latent space. GaLaDrive first fuses multi-view camera observations into a unified 3D semantic Gaussian scene. An autoencoder then compresses this scene into a compact latent representation. A Mixture-of-Transformers architecture connects world and action experts through world-to-action attention. With 421M online parameters, GaLaDrive achieves 90.0 and 36.7 EPDMS on NAVSIM v2 Navtest and Navhard, respectively. These results show that compact semantic Gaussian latents can provide useful predictive information for driving, offering a lightweight and efficient alternative to video-based world-action modeling.

## 笔记（人工维护，生成器不碰）

1. 
