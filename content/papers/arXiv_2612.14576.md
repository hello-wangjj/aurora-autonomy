# SRCE: Sensor-Relative Context Encoding for Ultra-Sparse LiDAR Object Detection

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14576`
- **前沿分**：70.2 ｜ **relevance**：51.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-09 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.14576) ｜ [PDF](https://arxiv.org/pdf/2612.14576)

## 摘要

Reliable detection of distant obstacles is essential for autonomous driving, as it enables timely hazard assessment and motion planning. However, limited spatial sampling at long range and partial occlusion can leave road users represented by only a few LiDAR returns, making them difficult to distinguish from surrounding clutter. We propose Sensor-Relative Context Encoding (SRCE), which organizes surrounding returns using the sensor origin and nearby observed surfaces as geometric references, encoding local support, inward-outward distributions, and relative height. A shared encoder and conditional residual fusion module integrate this context into detection features at distant, sparsely sampled locations, complementing the limited geometry of the target itself. In a matched-budget ten-class nuScenes experiment, SRCE increased correct car and pedestrian detections by 3.06% and 10.98%, respectively, over an advanced sparse baseline for targets at 40-50 m with one to five returns. Their false positives per frame decreased from 0.275 to 0.256 and from 0.565 to 0.518; ten-class sparse mean center-distance AP increased from 7.66% to 8.07%. Car and pedestrian detections also increase with fewer realized false positives across all five evaluated development-budget settings, showing that the improvement is not confined to a single operating point. Separate training and evaluation on Waymo road scenes and STF data containing adverse weather examined applicability across sensor configurations and environmental conditions, with improvements for some distant ultra-sparse targets. These findings show that explicitly representing the geometry of surrounding measurements can complement learned object features under sparse sampling, improving the use of available LiDAR observations for long-range perception.

## 笔记（人工维护，生成器不碰）

1. 
