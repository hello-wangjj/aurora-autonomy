# DRUM: Dense Reliability Utilization Module for Robust Autonomous Driving Perception

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.24207`
- **前沿分**：63.6 ｜ **relevance**：64.1
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-15 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.24207) ｜ [PDF](https://arxiv.org/pdf/2612.24207)

## 摘要

Robust autonomous driving perception requires effective LiDAR-camera fusion to understand complex driving scenes. However, existing Bird's-Eye View (BEV) fusion methods often combine modalities without considering the region-dependent reliability of each sensor. This design limits robustness against camera and LiDAR degradation caused by occlusion, visual corruption, adverse weather, and long-range sparsity. To overcome this limitation, we propose DRUM (Dense Reliability Utilization Module), a reliability-aware BEV fusion framework that modulates each modality according to how informative it is in different parts of a scene. Rather than using a fixed fusion rule, DRUM learns a spatially varying gating signal from camera and LiDAR features that responds to local sensor degradation, strengthening informative regions and suppressing degraded observations. This enables the fused representation to adapt to local sensor quality. DRUM achieves state-of-the-art performance on aiMotive across diverse scenarios, controlled corner cases, and long-range detection, and further generalizes to nuScenes with competitive accuracy while maintaining efficient fusion-module overhead. Controlled degradation experiments further show that the learned gates respond selectively to the degraded modality. (Project page: https://bellissimo-ai.github.io/DRUM-page/)

## 笔记（人工维护，生成器不碰）

1. 
