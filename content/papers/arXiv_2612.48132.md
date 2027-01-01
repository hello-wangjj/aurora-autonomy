# ESD: Beyond Data and Model Scaling for Embodied Self-Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.48132`
- **前沿分**：75.9 ｜ **relevance**：67.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.48132) ｜ [PDF](https://arxiv.org/pdf/2612.48132)

## 摘要

Scaling end-to-end (E2E) autonomous driving typically relies on expanding dataset volume or online model capacity. Under standard trajectory imitation, however, each logged scene is supervised primarily by a single executed ego trajectory, leaving spatial context, short-horizon traffic dynamics, and multi-objective behavioral constraints under-exploited. We formulate supervision efficiency--maximizing decision-relevant learning signals extracted per recorded frame under a fixed dataset, perception interface, and onboard budget--and instantiate it in ESD (Embodied Self-Driving), a compact BEV-to-trajectory planner built around a 64-token scene bottleneck. ESD couples three offline-concentrated mechanisms: (i) an asymmetric Global + Navigation Query bottleneck (32G+32N) separating route-agnostic global context from route-anchored corridor retrieval; (ii) a lightweight, training-only residual world model that trains global queries to predict short-horizon dynamic-foreground evolution atop detached current geometry at zero runtime cost; and (iii) DriveOptimizer, a post-training gradient coordinator that decomposes auxiliary kinematic, safety, and comfort objectives around the primary imitation anchor to prevent trajectory drift. Trained on 7.31M planning frames and evaluated on a clip-disjoint 7,510-frame benchmark, ESD reduces five-second displacement errors ($\mathrm{ADE}_5$/$\mathrm{FDE}_5$) by 21.85%/23.47% and raises the collision-free rate (NC) by 5.62 percentage points (to 96.74%) over a homogeneous 64-token baseline, within 10.21M active parameters and 18.23 ms FP32 latency on a single A100 GPU. Structured spatial, temporal, and gradient-level supervision thus markedly improves E2E planning accuracy and safety under a fixed corpus and nearly unchanged online footprint.

## 笔记（人工维护，生成器不碰）

1. 
