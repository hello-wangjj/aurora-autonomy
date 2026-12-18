# LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.25437`
- **前沿分**：69.3 ｜ **relevance**：65.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-15 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.25437) ｜ [PDF](https://arxiv.org/pdf/2612.25437)

## 摘要

Planning a safe trajectory requires anticipating how the driving scene will evolve. World-action models (WAMs) predict the future scene together with the ego actions, so that the future itself supervises planning. A central choice is the space in which the future is predicted, since it determines what the model learns to anticipate and, in turn, what the plan can rely on. Many recent WAMs predict in the latent space of a video generator, learned to reconstruct pixels. Vision Foundation Model (VFM) features provide a more semantic representation, but are likewise learned without planning in mind. We therefore propose LaDrive, which learns a compact prediction space on top of frozen, general-purpose VFM features, shaped jointly by forecasting and planning. A tokenizer and a single transformer are trained end-to-end to predict future scene latents and ego actions, while a reconstruction loss preserves information from the VFM features. LaDrive learns from driving demonstrations alone, using a single front camera. Experiments show that the learned latent space is key to strong planning, outperforming raw VFM features and representations learned for reconstruction or forecasting alone. Despite its simplicity, LaDrive achieves strong performance on NAVSIM, generalizes zero-shot to HUGSIM, and drives well in closed loop on Odyssey and AlpaSim, often outperforming substantially more complex models. We provide the implementation code and model weights at https://github.com/Sta8is/LaDrive.

## 笔记（人工维护，生成器不碰）

1. 
