# Control-Aware Tokenization for Video World Models of Physical Interaction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28335`
- **前沿分**：65.2 ｜ **relevance**：49.6
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-17 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.28335) ｜ [PDF](https://arxiv.org/pdf/2612.28335)

## 摘要

Latent video world models typically rely on a frozen image autoencoder pretrained solely for per-frame pixel reconstruction. Yet a latent space optimized to compress static appearance does not automatically make future states easy to forecast under control inputs. We introduce Control-Aware Tokenization (CAT), a dynamics-aware tokenizer adaptation recipe tailored to each subcategory of physical dynamics. Before training the world model, CAT fine-tunes the autoencoder with an action-conditioned latent prediction loss (backpropagating into the encoder through both input and target frames) alongside SIGReg regularization, then refits the decoder with the encoder frozen to restore sharpness. Under a controlled protocol that fixes the causal diffusion transformer, dataset, and compute budget, whitens every adapted latent space via channel-wise ZCA, and gives a reconstruction-only control matching decoder refinement, reconstruction fidelity and rollout predictability decouple across five ACWM-Phys regimes. Domain adaptation alone drives the largest jump over a frozen SD-VAE and is the necessary baseline. Over this budget-matched control, CAT consistently improves rollouts on articulated arm, deformable cloth, and rope pushing while matching it on passive fluid and granular scenes, despite reconstructing static frames less accurately. Finally, we show that predictive training aligns latent speed with visual motion and straightens latent trajectories, and we identify a temporal motion-collapse failure mode on rigid scenes with a simple diagnostic and mitigation. Project website in https://xavihart.github.io/CAT/.

## 笔记（人工维护，生成器不碰）

1. 
