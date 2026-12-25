# RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.38470`
- **前沿分**：66.3 ｜ **relevance**：64.9
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-23 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.38470) ｜ [PDF](https://arxiv.org/pdf/2612.38470)

## 摘要

Multi-camera bird's-eye-view (BEV) perception models are commonly trained and evaluated on a fixed camera rig. However, real deployment may involve camera-mounting changes on the same vehicle or transfer to different vehicle platforms. Existing evaluations rely on proxies rather than reproducing such camera-geometry changes. Extrinsic-only perturbation leaves the input images unchanged, whereas cross-domain generalization entangles camera geometry with domain shift. We introduce RoboGeo, a CARLA-based benchmark for camera-geometry robustness in multi-camera BEV perception. RoboGeo re-renders the same scenes under changed camera geometry, producing geometrically consistent image-extrinsic pairs. We define three diagnostic conditions that separate extrinsic-only perturbation, viewpoint change with base extrinsics, and viewpoint change with the corresponding extrinsics. RoboGeo provides two protocols, viewpoint perturbation and cross-platform transfer to the SUV and Bus layouts. Robustness under each is quantified by the mean Viewpoint Robustness Score (mVRS) and the Cross-Platform Transfer Score (CTS), respectively. We benchmark representative BEV segmentation and 3D object detection models, providing insights into the relationship between view transformation and camera-geometry robustness. Project page: https://robogeo2027.github.io

## 笔记（人工维护，生成器不碰）

1. 
