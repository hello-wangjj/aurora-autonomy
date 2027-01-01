# Mamba4RIO: Learned 4D Radar-Inertial Odometry with Selective State Space Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.50892`
- **前沿分**：61.6 ｜ **relevance**：63.5
- **主题**：感知与多传感器融合
- **发布**：2026-12-31 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.50892) ｜ [PDF](https://arxiv.org/pdf/2612.50892)

## 摘要

4D imaging radar is robust to fog, rain, snow and darkness, but its point clouds are sparse and noisy, so that odometry must draw on a long temporal context; an inertial measurement unit (IMU) complements it at a high rate, but drifts. We present Mamba4RIO, a learned radar-inertial odometry in which selective state space models (Mamba) form the common temporal backbone of an inertial and a radar branch, each running at its own rate, at a cost linear in the sequence length and entirely causal. The two branches are fused per frame according to their learned uncertainty, while the rotation is obtained from the gyroscope and corrected by learned Kalman filters. The radar branch adapts its accumulation window to the point density and encodes the intensity by rank, which makes it independent of the sensor. On HeRCULES, Mamba4RIO lowers the mean absolute trajectory error by 86% with respect to the strongest baseline. On MSC-RAD4R, with a different vehicle and radar, it reaches the lowest mean error zero-shot, and fine-tuning the inertial branch alone lowers it by a third. It runs at 60 fps on a desktop GPU. Code and pre-trained models will be released upon acceptance.

## 笔记（人工维护，生成器不碰）

1. 
