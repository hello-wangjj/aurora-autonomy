# MoSoLoco: Monocular 3D Human Localization through Visual Latent Features and Social Context

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.03189`
- **前沿分**：61.3 ｜ **relevance**：33.4
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-11-02 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.03189) ｜ [PDF](https://arxiv.org/pdf/2611.03189)

## 摘要

Estimating the metric 3D position of people from a monocular camera is important for robot navigation and motion prediction. Lightweight pose-based localizers are attractive for robotic hardware with limited computational resources because they operate on compact 2D keypoints. However, they typically discard the richer visual representations computed by the pose estimator. We introduce MoSoLoco, a per-frame monocular 3D human localizer that combines the pose detector's internal visual features with the detected 2D skeleton, without requiring an additional RGB or depth encoder. MoSoLoco can further incorporate sparse same-frame multi-person context to refine individual position estimates. Experiments on JRDB and NuScenes show that reusing pose-detector representations improves localization, reducing the best JRDB error by approximately 23 percent relative to the strongest evaluated keypoint-based baseline. A sparse social-interaction module incorporates nearby detections from the same image for further refinement. Controlled trajectory-forecasting experiments show downstream benefits, while the complete pipeline remains suitable for efficient Jetson AGX Xavier inference.

## 笔记（人工维护，生成器不碰）

1. 
