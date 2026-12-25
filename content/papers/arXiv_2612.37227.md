# Learning to Generalize across Visual Domains for Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.37227`
- **前沿分**：64.4 ｜ **relevance**：64.3
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-22 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.37227) ｜ [PDF](https://arxiv.org/pdf/2612.37227)

## 摘要

While Vision-Language-Action (VLA) models excel at mapping multimodal inputs to complex robotic actions within their training distributions, their success drops sharply under novel visual shifts (e.g., altered lighting or shifted camera poses), where fine-tuning requires costly target-domain data or gradient updates that hinder rapid deployment. To address this, we present COMET, a COndition-aware METa-learning framework that adapts VLA models to out-of-distribution visual domains. Specifically, we optimize a hypernetwork end-to-end across diverse visual domains using the action objective of the base VLA model. By encoding semantic and geometric representations, the hypernetwork directly outputs condition-specific LoRA weights. This single forward pass instantly adapts the frozen model to unseen environments, bypassing test-time fine-tuning or gradient updates. The framework remains model-agnostic, supporting VLA models with a differentiable action objective. To evaluate adaptation under various visual domains, we introduce the Ladder benchmark, a severity-graded evaluation protocol built upon LIBERO and RoboTwin, each grading several visual perturbation axes at three severity levels with compound conditions combining up to four simultaneous shifts. Extensive evaluations across simulations and real-world deployments demonstrate that COMET achieves robust out-of-domain adaptation across visual perturbation axes without compromising in-domain performance. The project page is at here.

## 笔记（人工维护，生成器不碰）

1. 
