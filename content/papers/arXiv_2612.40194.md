# VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40194`
- **前沿分**：65.5 ｜ **relevance**：49.6
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-24 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.40194) ｜ [PDF](https://arxiv.org/pdf/2612.40194)

## 摘要

World-Action Models (WAMs) ground robotic manipulation in anticipating how candidate motions reshape physical workspace states. However, view-indexed video and depth predictors expend multi-billion-parameter backbones on photometric appearance or tie geometric density to camera frustums, whereas Lagrangian 3D surface-point trajectories define no state variable at fixed workspace coordinates, leaving vacated free-space clearance and newly exposed occluded structures unsupervised. We present VoxWAM, a 3D-native world-action framework operating purely from calibrated multi-view RGB, language, and proprioception without hardware depth sensors. VoxWAM represents the workspace on a view-invariant 2 cm metric 3D semantic occupancy field under dual Eulerian state-transition and Lagrangian 3D-displacement supervision, unifying three components: (i) calibrated RGB-to-field perception combining depth-guided volumetric lifting, multi-scale volumetric enhancement, and shared 2D/3D prototype supervision; (ii) an action-conditioned 4D world model (VoxWAM-WM) built on a time-preserving causal 3D Occupancy VAE, conditioning a 4D spatiotemporal DiT uniformly on swept 3D robot volumes to simulate contact dynamics across diverse trained robot morphologies without kinematic retargeting; and (iii) a compact occupancy-native world-action policy (0.8B policy; 0.2B 4D DiT core) that couples hierarchical 3D field and perception features with the pretrained world trunk via causal-isolated pre-RoPE memory routing for single-prefill, future-decoding-free control.

## 笔记（人工维护，生成器不碰）

1. 
