# R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.30211`
- **前沿分**：68.9 ｜ **relevance**：80.7
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-18 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.30211) ｜ [PDF](https://arxiv.org/pdf/2612.30211)

## 摘要

Vision-Language-Action (VLA) models have emerged as a promising paradigm in trajectory planning for end-to-end autonomous driving, with post-training playing a key role in correcting planning failures. However, its effectiveness is constrained by substantial computational overhead and the high cost of collecting additional long-tail failure data. To address these challenges, we propose R$^2$-VLA, the first framework for efficient trajectory optimization through Representation Repair on intermediate VLA features. It leverages failure cases solely from existing training data while keeping the vision-language model (VLM) and action head completely frozen. Specifically, we first develop a Contrastive Repair Consolidation (CRC) module to construct a bank of repair operators that capture shared patterns across scenes. These operators are derived from feature shifts obtained by contrasting the base VLA's failed trajectory predictions with corresponding ground-truth trajectories, using solely the existing training set. We then introduce Repair-Preview Routing (RPR), a lightweight routing network that selects an appropriate repair operator based on scene observations and trajectory previews. The selected operator is applied to the VLM representation, which is subsequently fed into the action head to generate the final trajectory. Extensive experiments on NAVSIM demonstrate that R$^2$-VLA boosts PDMS from 90.48 to 92.76 and ePDMS from 86.30 to 91.04, achieving an average gain of 47.9 points across 1,251 failure scenarios without fine-tuning either the VLM or the action head.

## 笔记（人工维护，生成器不碰）

1. 
