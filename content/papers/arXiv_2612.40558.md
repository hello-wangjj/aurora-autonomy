# SuTaR: Surrogate-Guided Tactile Residual Learning for Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40558`
- **前沿分**：61.6 ｜ **relevance**：48.5
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-24 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.40558) ｜ [PDF](https://arxiv.org/pdf/2612.40558)

## 摘要

Adapting pretrained vision-language-action (VLA) models to contact-rich manipulation with limited tactile demonstrations remains challenging. Action-level supervision provides only indirect guidance on how tactile features should modify the policy's predictions. We introduce Surrogate-Guided Tactile Residual Learning (SuTaR), a post-training method that constructs explicit supervision for tactile residuals. SuTaR reuses a frozen pretrained tactile encoder and integrates its features through lightweight adapters that add contact-conditioned residuals to intermediate action-expert features. During training, a response surrogate predicts how candidate residual modifications change the policy's flow-velocity prediction and guides a search for modifications that reduce prediction error. The current policy verifies the selected candidates, and only residuals from candidates that reduce the error become supervision targets for the adapters. The surrogate is used only during training; deployment runs the adapted policy directly. Across six UniVTAC simulation tasks, SuTaR achieves mean success rates of 72.0% with GR00T and 69.0% with SmolVLA, improving over the corresponding baselines by 24.7 and 41.8 percentage points, respectively. Across three real-robot tasks, SuTaR achieves 62.7% mean success, compared with 49.3% for tactile residual adaptation trained without surrogate guidance and 26.7% for GR00T.

## 笔记（人工维护，生成器不碰）

1. 
