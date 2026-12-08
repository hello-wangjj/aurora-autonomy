# Cross-View Predictive Uncertainty Alignment for Bird's-Eye-View Segmentation from Multi-Camera Images

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.08529`
- **前沿分**：66.5 ｜ **relevance**：50.0
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-05 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.08529) ｜ [PDF](https://arxiv.org/pdf/2612.08529)

## 摘要

Bird's-eye-view semantic segmentation (BEVSS) from multi-camera images supports autonomous-vehicle planning and control. Reliable BEVSS requires accurate segmentation and calibrated uncertainty estimates under distribution shifts. Existing uncertainty quantification (UQ) approaches, including dropout and deep ensembles, estimate uncertainty directly in the BEV output space. They do not account for errors and information loss during multi-camera aggregation and projection. Consequently, uncertainty estimates for out-of-distribution (OOD) objects may become miscalibrated. We propose cross-view uncertainty alignment (CVUA), which models and transfers uncertainty during the camera-to-BEV transformation. CVUA quantifies predictive uncertainty in the camera view, where geometric and spatial structures are better preserved. It maps and aligns this uncertainty in BEV space through geometry-aware mapping. To mitigate mapping artifacts, we use a top-$k$ uncertainty regularization loss that selectively aligns BEV uncertainty within mapped high-uncertainty regions. Training uses data that contain pseudo OOD samples. CVUA does not use OOD labels during training. We evaluate on true OOD classes that differ from the pseudo OOD classes used during training. CVUA is architecture-agnostic. We evaluate it on CARLA and NuScenes with Lift-Splat-Shoot (LSS), Cross-View Transformer (CVT), CycleBEV, SimpleBEV, and GaussianLSS. CVUA consistently improves OOD detection. Compared with the strongest non-CVUA result in each setting, the gains reach 0.15 in area under the precision-recall curve (AUPR) and 0.19 in area under the receiver operating characteristic curve (AUROC) while maintaining comparable segmentation accuracy.

## 笔记（人工维护，生成器不碰）

1. 
