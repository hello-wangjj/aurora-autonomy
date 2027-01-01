# PHAME: Polar Hierarchical Adaptive Multi-task Encoder for Joint 3D Detection and Occupancy Prediction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.50817`
- **前沿分**：79.7 ｜ **relevance**：83.9
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-31 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.50817) ｜ [PDF](https://arxiv.org/pdf/2612.50817)

## 摘要

Bird's-eye view (BEV) representation has become the dominant paradigm for multimodal autonomous driving perception, enabling cross-sensor alignment and dense shared feature learning. However, depth estimation errors, calibration biases, and ego-motion distortions cause cross-modal BEV misalignment and degrade fusion performance. To address this geometric misalignment, we propose PHAME, a three-stage pipeline. At the pre-fusion stage, estimated visual depth is adaptively fused with sparse LiDAR priors, and vision-LiDAR temporal receptive windows are aligned to alleviate geometric inconsistency. At the fusion stage, a multi-scale hierarchical multimodal fusion module with polar adaptive Gaussian-weighted sampling mitigates cross-modal misalignment. At the task stage, PHAME supports joint 3D detection and occupancy (OCC) prediction: inter-task feature disentanglement stabilizes joint optimization, and a multi-scale cross-attention two-stage detector boosts recall via motion-compensated historical proposals. Evaluations on nuScenes show that PHAME outperforms recent single- and multi-task baselines on both tasks under comparable or weaker settings. With a stronger LiDAR backbone, PHAME delivers state-of-the-art-level performance on both tasks with lower BEV grid resolution. Furthermore, it holds engineering potential for pruning into a lightweight fully-convolutional variant, with anticipated negligible performance drop and promising cross-hardware adaptability for onboard deployment.

## 笔记（人工维护，生成器不碰）

1. 
