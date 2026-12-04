# Look or Wait: Dispersion-Gated Sensor Acquisition for Driving Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.04672`
- **前沿分**：81.5 ｜ **relevance**：69.4
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-02 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.04672) ｜ [PDF](https://arxiv.org/pdf/2612.04672)

## 摘要

Driving vision-language-action (VLA) models commit to a trajectory from whatever sensors they are given, with no native signal that the stream is not enough. We ask whether that signal is already in the model: can its own sampling disagreement (dispersion, measured before acting) tell it when its sensors are insufficient, when to look or to wait, and which sensor to acquire? On a 10B driving VLA restricted to its forward camera, split-half dispersion predicts the committed plan's error across 768 held-out scenes (rho = +0.33) and, more usefully, where restoring the cameras pays: the camera gain grows from +0.58 to +1.49 m across dispersion quartiles. A calibrated threshold transfers to unseen clips, turning cameras on for 30% of frames while capturing 43% of the benefit; the same statistic drives deferral, closing 43% of the oracle risk-coverage gap; and a camera dose-response localizes the need to seeing further rather than wider: one added tele camera closes 86% of the late-horizon gap, two side cameras 34%. The loop replicates with LiDAR on a truncated-diffusion planner (NAVSIM), where dispersion beats the planner's own mode-based uncertainty, and two audits confirm the signal is information, not an order-statistics artifact. One statistic, read before acting, prices when to look, when to wait, and which sensor to turn on.

## 笔记（人工维护，生成器不碰）

1. 
