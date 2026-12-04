# UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05416`
- **前沿分**：69.6 ｜ **relevance**：50.9
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool、alphaxiv）
- **链接**：[摘要](https://arxiv.org/abs/2612.05416) ｜ [PDF](https://arxiv.org/pdf/2612.05416)

## 摘要

Understanding and reasoning about 3D environmental dynamics of diverse traffic scenes are both critical for safe navigation in autonomous driving. Existing priors can solely understand spatio temporal dynamics by a 4D occupancy forecaster, or ratiocinate 3D scenarios using a Vision-Language Model (VLM), with these two functionalities confined to separate systems. To bridge this divide, we propose UniCORN, a vision-centric framework that unifies 4D perception and reasoning within a consolidated VLM. By aligning 4D geometric representation and textual semantics into a shared latent space using a semantic-guided interaction module, UniCORN unifies the understanding and causal reasoning of 4D scene dynamics with a consolidated model. To support the training and standardized evaluation of future-oriented 4D reasoning, we introduce DriveReason-4D, the first largescale and temporally grounded 4D Visual Question Answering (VQA) benchmark for dynamic driving scenes. Given only historical multi-view observations, models are required to reason about future scene evolution. DriveReason-4D contains over 102K future-oriented QA pairs with human-verified Chain-of-Thought (CoT) rationales. Extensive experiments on nuScenes, OpenOccupancy, and DriveReason-4D demonstrate that UniCORN achieves competitive or better performance in both 4D occupancy forecasting and future-oriented scene reasoning.

## 笔记（人工维护，生成器不碰）

1. 
