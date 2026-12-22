# LOGIC: LiDAR-Only Geometric-Intensity Channel-based Drivable Area Estimation in Urban Environments

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34945`
- **前沿分**：71.4 ｜ **relevance**：51.4
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产、感知与多传感器融合
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34945) ｜ [PDF](https://arxiv.org/pdf/2612.34945)

## 摘要

Autonomous vehicles today are highly dependent on high-definition maps of the area they navigate in. This creates economic barriers in the way of the massive deployment of this technology, which can be overcome by estimating the drivable area onboard the autonomous vehicle. This task has been exhaustively explored using RGB cameras while LiDAR-only approaches are less common. In this paper, we propose LOGIC: a LiDAR-Only Geometric-Intensity Channel-based method for drivable area estimation. Our approach first obtains proposals of the drivable area by leveraging different pointcloud analysis procedures, including geometrical features, intensity evaluation and relations between neighbouring points. Then, these proposals are modeled as probabilistic drivability estimations and fused over time on a grid. This way of proceeding allows for a comprehensive analysis of the LiDAR data while also producing robust estimations. In addition, grid-level fusion enables the potential accommodation of additional navigable area detection methods or sensor inputs. Our method is able to match the performance of state-of-the-art methods without training or case-by-case parameter tuning while being tested on over 37000 LiDAR frames in the Waymo Open Dataset.

## 笔记（人工维护，生成器不碰）

1. 
