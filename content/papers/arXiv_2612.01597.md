# CurbDrive: Curbing Residual Perturbation via Late-Stage Bounded Reliability Fusion for Safe End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.01597`
- **前沿分**：63.2 ｜ **relevance**：49.0
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-01 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.01597) ｜ [PDF](https://arxiv.org/pdf/2612.01597)

## 摘要

Even strong vision-only end-to-end driving planners, despite reliable routine cruising, remain vulnerable in short-horizon, safety-critical closed-loop interactions such as abrupt braking and tight-clearance maneuvers. Full retraining or large-teacher distillation is costly and risks eroding native capabilities. We present CurbDrive, a lightweight plug-in safety adaptation framework for frozen end-to-end planners without a separate external teacher during adaptation. Through 11-variant closed-loop ablations and layer-wise diagnostics, we isolate two failure modes of naive agent-level fusion in multi-layer planning decoders: injecting agent-level cues into early-to-intermediate layers--even with gating and a 15% cap--amplifies frozen-layer query drift and underperforms tail fusion in Driving Score (DS) on our 54-route ablation panel, whereas removing gating and capping at the tail layers triggers outlier residual spikes and closed-loop regression. These diagnostics are consistent with early visual-attention perturbation leading to late braking, while ego-history inertia drives erroneous acceleration in sudden risk windows. CurbDrive addresses both bottlenecks. Late-Stage Bounded Reliability Fusion confines compact interaction and forecast readouts to the tail decoder layers under reliability gating, explicit zero-target fallback, and a stop-gradient 15% relative norm cap; Risk-Window Asymmetric Safety Supervision combines PID-aligned longitudinal braking, heading-corrected geometric clearance, anti-inertia history dropout, and clean-window speed preservation. Instantiated on Orion-Lite with +0.995% parameters and +2.32% latency, CurbDrive raises Bench2Drive 220-route DS from 78.34 to 82.49 (+4.15), improves Strict Success Rate by +7.73 pp, cuts collisions by 22.1%, and boosts emergency braking from 66.67% to 78.33%. Code will be made publicly available upon publication.

## 笔记（人工维护，生成器不碰）

1. 
