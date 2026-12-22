# Enhancing 3D Visual SLAM via Roadside Infrastructure and Cloud-aggregated References

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.32457`
- **前沿分**：60.7 ｜ **relevance**：48.2
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-19 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.32457) ｜ [PDF](https://arxiv.org/pdf/2612.32457)

## 摘要

Visual SLAM is a promising approach for localization and mapping in autonomous driving using cost-effective visual sensors. However, existing visual SLAM frameworks suffer from substantial cumulative drift in real-world driving scenarios. In this paper, we propose VI-SLAM, a system that leverages distributed intelligent roadside infrastructure to achieve high-precision localization and globally consistent mapping for autonomous vehicles. VI-SLAM utilizes scene measurements from infrastructure nodes as global references to correct errors in the locally constructed vehicle map. To handle the non-uniform deformation caused by cumulative drift, VI-SLAM employs a novel elastic point cloud registration method that independently optimizes different parts of the local map for precise alignment with the infrastructure measurement. A lightweight factor graph optimization further corrects the vehicle trajectory and reconstructs the consistent global map. To address gaps in infrastructure coverage, VI-SLAM incorporates a cloud layer that aggregates corrected maps from prior vehicle trips and delivers compact backup references when infrastructure is unavailable or alignment is low-confidence. We implement VI-SLAM on real-world infrastructure testbeds and three vehicle platforms, and collect a dataset covering 17.6 km of driving trajectories with 44 infrastructure nodes across five road scenarios. Extensive evaluations show that VI-SLAM achieves decimeter-level localization and mapping accuracy with consumer-grade cameras across diverse scenarios, and the cloud layer maintains comparable accuracy where infrastructure is unavailable. A video demo is available at https://youtu.be/DMVpokZMNzQ.

## 笔记（人工维护，生成器不碰）

1. 
