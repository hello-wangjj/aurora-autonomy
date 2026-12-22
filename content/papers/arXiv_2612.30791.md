# Rectifying Class-Agnostic Supervision for Open-Vocabulary 3D Occupancy Prediction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.30791`
- **前沿分**：60.9 ｜ **relevance**：48.3
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-18 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.30791) ｜ [PDF](https://arxiv.org/pdf/2612.30791)

## 摘要

Self-supervised open-vocabulary 3D occupancy prediction aims to learn scene geometry and semantics without manual 3D annotations or a fixed set of classes. Class-agnostic supervision pursues this goal by distilling foundation-model features into 3D without assigning semantic classes, and its targets become dense when LiDAR sweeps are aggregated over time. Without annotated 3D boxes or semantic masks to align moving objects, however, naive aggregation leaves ghosting around them and underrepresents rare feature patterns. We rectify this supervision offline with two methods, requiring no manual 3D annotations or semantic class assignments. To suppress ghosting, flow-based motion compensation (FMC) carries moving points across consecutive sweeps with a pretrained scene-flow model. Hierarchical prototype-based reweighting (HRW) then addresses the imbalance by up-weighting rare feature patterns identified by coarse and fine prototypes. On Occ3D-nuScenes, the rectified supervision improves both camera-only and camera-LiDAR networks. With a lightweight camera-LiDAR network, it reaches 28.78% mIoU at 11.24 FPS on an RTX 4090, 4.44 points higher and about 20X faster than the strongest compared class-agnostic method.

## 笔记（人工维护，生成器不碰）

1. 
