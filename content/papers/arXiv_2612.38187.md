# Exo-UMI: An In-the-Wild Robot Teaching System with Exoskeleton Tracking and the Action-Conditioned Tactile Expert

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.38187`
- **前沿分**：65.6 ｜ **relevance**：49.7
- **主题**：感知与多传感器融合、端到端 / VLA 自动驾驶
- **发布**：2026-12-23 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.38187) ｜ [PDF](https://arxiv.org/pdf/2612.38187)

## 摘要

Portable robot demonstration collection can scale imitation learning efficiently, but appearance-based tracking and vision-only policies remain brittle in contact-rich tasks. We present Exo-UMI, a portable robot teaching system that utilizes robust exoskeleton-based positioning. In a 30cm workspace, Exo-UMI achieves an average position error of 3.6mm, comparable to VR tracking at 3.5mm and substantially lower than T265 visual-inertial tracking at 15.6mm. For thin and durable piezoresistive tactile sensing, we introduce the Three-Channel Contact Image (TCCI), which assigns fixed semantics to contact magnitude, occupancy, and temporal change. We further introduce the Action-Conditioned Tactile Expert (ACTE) for general-purpose robot policies. A probe-selected action memory predicts the touch implied by a tactile-free plan. The discrepancy between measured and predicted touch then drives bounded corrections to undispatched actions while the semantic planner remains frozen. Across seven data-collection tasks on two robot platforms, Exo-UMI collects 1407 demonstrations in 479 minutes and achieves 80% mean success. The full ACTE model raises soft-cube stacking success from 65% to 90% over the no-tactile baseline. Our tactile pretraining shows a 5%-10% success advantage over the compared alternatives.

## 笔记（人工维护，生成器不碰）

1. 
