# GeoSCope: Grounded, Stable and Controllable Driving World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41463`
- **前沿分**：64.6 ｜ **relevance**：49.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-11-25 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.41463) ｜ [PDF](https://arxiv.org/pdf/2611.41463)

## 摘要

Generative driving world models produce realistic video but lack grounding in a real location. Conditioned on their own predictions, they modify road layout and surrounding structures, causing long-horizon rollouts to diverge from the recorded scene. A policy evaluated in such rollouts is effectively tested on a different scene than the one recorded. We propose GeoSCope, a method that grounds driving world models in the geometry of a real route using only a single monocular recording. A dynamics-aware SLAM pipeline reconstructs a static 3D map of the route, which is rendered at the camera pose of each frame prior to its generation and used to condition a generative world model. Although the rendered signal is sparse and imperfect, the model learns to exploit it selectively. Experiments with three world models on four datasets show that this anchoring substantially reduces long-horizon drift and preserves scene structure without suppressing dynamic objects. Since the map can be rendered along arbitrary trajectories for conditioning, the same model supports counterfactual rollouts, turning existing video-based world models into grounded, stable, and controllable neural simulators. With geometric conditioning trained only on nuPlan, the approach transfers zero-shot to Waymo, MARS and nuScenes, and sets a new state of the art on the Ann-Arbor-City-Bench multi-traversal benchmark. Code and weights will be released soon.

## 笔记（人工维护，生成器不碰）

1. 
