# QSRadar: Query-Conditioned Sparse Radar-Camera Fusion for Efficient 3D Object Detection

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.30023`
- **前沿分**：60.6 ｜ **relevance**：63.2
- **主题**：感知与多传感器融合
- **发布**：2026-11-23 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2611.30023) ｜ [PDF](https://arxiv.org/pdf/2611.30023)

## 摘要

Reliable 3D object detection for autonomous trucks requires both the semantic detail provided by cameras and the geometric and motion cues measured by 4D radar. Existing radar-camera detectors commonly construct global radar bird's-eye-view (BEV) representations, whose computational and memory costs grow with the perception range. Sparse query-based detectors offer greater efficiency, but global feature construction can obscure point-level radar geometry and motion information. We present QSRadar, a query-conditioned sparse radar fusion framework for efficient long-range 3D detection. Built on a Sparse4Dv3-style visual-temporal detector, QSRadar retrieves a compact set of raw radar points around each evolving object hypothesis. The selected points are represented in an anchor-aligned coordinate frame, augmented with motion residuals, radar cross section, and sweep timing, and aggregated by a query-conditioned set encoder. Radar neighborhoods are retrieved again after each anchor refinement, coupling evidence selection with object estimation. Under the official MAN TruckScenes validation protocol, QSRadar achieves 38.09 mAP and 52.20 NDS, compared with 37.08 mAP and 50.78 NDS for our reproduced Sparse4D-Radar global Radar-BEV baseline. In matched tests on an RTX 4090 D, QSRadar reduces latency by 45%, peak memory usage by 49%, and GFLOPs by 43%.

## 笔记（人工维护，生成器不碰）

1. 
