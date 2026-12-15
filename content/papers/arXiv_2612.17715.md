# AnnoAnything3D: Automatically Annotate Anything, Anywhere in 3D

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.17715`
- **前沿分**：66.3 ｜ **relevance**：49.9
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-10 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.17715) ｜ [PDF](https://arxiv.org/pdf/2612.17715)

## 摘要

3D object detectors depend on human-annotated 3D boxes, which are costly to extend to new categories and domains. A natural alternative is to generate these annotations with 2D foundation models, which recognize objects beyond fixed vocabularies. However, their predictions are not reliable labels. Semantic errors, such as background false positives and fine-grained confusions, pass into the 3D boxes and into any model trained on them. Lifting into 3D adds geometric noise: background points fall inside object masks, and per-frame boxes jitter over time. Moreover, the sparse points of a partially visible object do not determine its orientation. We present AnnoAnything3D, a framework that addresses each failure at its source. A selective vision-language model (VLM) verifier retains, relabels, or rejects the low-confidence candidates before they are lifted to 3D and keeps the high-confidence ones. Geometry-aware 3D recovery removes background points by density clustering and adds static points from neighboring frames, and trajectory refinement fuses and smooths the boxes of each object over time. Because appearance reveals heading even when the points cover only one surface, a visually predicted yaw serves as a prior for fitting the box orientation to the denoised points. With the same frozen models and settings, we evaluate AnnoAnything3D on Waymo, nuScenes, ScanNet20, and a synthetic UAV dataset collected in CARLA-Air, which cover driving, indoor, and aerial scenes. Without any 3D annotation, it reaches 51.0 mAP@0.25 on ScanNet, 14.7 points higher than the zero-shot Zoo3D. With each method at its best score threshold, it roughly doubles the vehicle 3D AP of the strongest baseline on Waymo and the UAV dataset (32.0 vs. 15.0 and 59.2 vs. 30.6) and exceeds AutoExpert by 3.7 3D mAP on nuScenes. Code and models will be released.

## 笔记（人工维护，生成器不碰）

1. 
