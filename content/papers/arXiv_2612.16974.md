# UMT-DD: Reliability-Guided Heterogeneous Teacher Distillation for Nighttime Monocular Depth Estimation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.16974`
- **前沿分**：70.2 ｜ **relevance**：0.0
- **主题**：感知与多传感器融合、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-10 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.16974) ｜ [PDF](https://arxiv.org/pdf/2612.16974)

## 摘要

Purpose: Nighttime monocular depth estimation is affected by weak texture, glare, reflections, and errors in teacher-generated supervision. Methods: We present UMT-DD, a framework that combines heterogeneous teacher distillation, early-feature illumination adaptation, and training-time reference-frame constraints. Teacher confidence proxies, prediction validity, and disagreement select among fused inverse depth, local ordinal supervision, anchor- teacher supervision, and reduced supervision. A Relative Illumination Geometry Adapter (RIGA) incorporates illumination differencing and neighborhood affin- ity into the early stages of a compact student. Reference-frame geometry and a daytime depth-distribution prior provide additional training constraints, while the deployed predictor retains a single-frame architecture. Results: On nuScenes-Night, UMT-DD achieves an AbsRel of 0.1884, com- pared with 0.1921 for md4all, with 14.431M active parameters. The quantitative comparison also includes 2026 baselines evaluated under the same settings. Single-frame FP32 inference takes 9.56 ms on a Tesla V100, compared with 5.45 ms for md4all. On Oxford RobotCar nighttime scenes, the model obtains 0.0854 AbsRel, 2.4128 RMSE, and 0.9027 δ1. A controlled embedded experiment with road-reference scale alignment yields a mean absolute trigger-distance error of 0.032 m over 40 trials at a 0.5-m threshold. Conclusion: These results characterize the accuracy and runtime of the complete framework and its use in a calibrated local distance-triggering task.

## 笔记（人工维护，生成器不碰）

1. 
