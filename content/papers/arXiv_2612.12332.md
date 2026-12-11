# Scene-Level Conformal Guarantees for Bird's-Eye-View Object Detection with Per-Axis Uncertainty Scales

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.12332`
- **前沿分**：61.3 ｜ **relevance**：33.4
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-08 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.12332) ｜ [PDF](https://arxiv.org/pdf/2612.12332)

## 摘要

Autonomous vehicles plan their motion around the bounding boxes predicted for surrounding objects' locations, and underestimated prediction can cause an unsafe maneuver. Thus, quantifying prediction uncertainty and providing statistical bounds on the errors are crucial. Conformal prediction (CP) provides such bounds by enlarging predicted boxes to contain the true boxes with a guaranteed probability. Under object-level calibration, however, this guarantee holds only on average over objects, not within each driving scene. Detections in a scene share weather, traffic, and sensor conditions, so coverage failures concentrate in difficult scenes. This paper shifts the guarantee from the object to the scene: The proposed post-hoc method guarantees that a prescribed fraction of the objects detected in a new scene lie entirely within their expanded bird's-eye-view boxes. To limit excessive conservativeness in conformal prediction region, the per-axis adaptive uncertainty scaling method is proposed, which adapts each object's expansion margins along the longitudinal and lateral directions. The proposed method is validated by applying four different detectors on nuScenes and Waymo datasets and compared to baseline methods including the object-level CP and hierarchical CP. The results show that our method increases percentage of scenes satisfying the required within-scene coverage by 15.6-34.8 percentage points compared to the baselines. Additionally, the per-axis adaptive uncertainty scaling lowers the median area ratio of the expanded boxes by 18.8-44% relative to unscaled calibration.

## 笔记（人工维护，生成器不碰）

1. 
