# GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.38685`
- **前沿分**：70.9 ｜ **relevance**：36.3
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-23 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.38685) ｜ [PDF](https://arxiv.org/pdf/2612.38685)

## 摘要

Feed-forward 4D Gaussian Splatting (4DGS) enables scalable driving-scene reconstruction, yet synthesizing high-fidelity novel views remains challenging as unconstrained attribute regression and low-dimensional appearance compression often lead to incoherent surface coverage and blurred high-frequency details. We present GoForward, a feed-forward framework that couples geometry-grounded Gaussian prediction with query-time source observation reuse for photorealistic novel-view synthesis. Leveraging depth priors from a 3D foundation model, our Geometry-Grounded Gaussian Head (GeoHead) anchors primitive orientation, scale, and opacity residuals to local surface geometry and projection scales to construct a structurally coherent base scene. Building on this geometric scaffold, our Observation-Guided Appearance Recovery module (ObsRec) selectively replaces source contributions at observed endpoints and applies gated residual blending at novel views, retaining the base rendering where correspondences are unreliable. Extensive experiments on nuScenes and Waymo demonstrate that GoForward achieves state-of-the-art feed-forward performance in both scene reconstruction and novel-view synthesis, while exhibiting strong zero-shot cross-dataset generalization.

## 笔记（人工维护，生成器不碰）

1. 
