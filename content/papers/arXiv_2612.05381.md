# CLoSe-WAM: Closed-Loop Self-Correction for World-Action Driving Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05381`
- **前沿分**：61.3 ｜ **relevance**：63.4
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-03 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.05381) ｜ [PDF](https://arxiv.org/pdf/2612.05381)

## 摘要

Driving world-action models (WAMs) jointly generate future video and vehicle trajectories. A WAM trained on human driving logs sees the outcomes of the driver's actions but receives no feedback on its own plans. We introduce CLoSe-WAM, which uses closed-loop self-correction to improve both the plans it generates and how closely the vehicle follows them. During training, the WAM drives in scenes reconstructed from real logs until a privileged teacher takes over. This slow loop trains the WAM on both the teacher's recovery trajectory and the video rendered along it. In a second round, we train on counterfactual pairs of drives through the same scene. For example, the teacher demonstrates how to respond both when a lead vehicle brakes and when it keeps moving. At deployment, the fast loop compares requested turns with measured heading changes and increases the lateral displacement of the next plan when the vehicle consistently turns less than requested. This calibration requires neither retraining nor a controller model. On the NavSafe closed-loop benchmark, our 16B model achieves a mean driving score of 75.8 across three evaluation seeds, setting a new state of the art for both world-action models and end-to-end planners.

## 笔记（人工维护，生成器不碰）

1. 
