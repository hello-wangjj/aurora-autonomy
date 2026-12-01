# The Spindle Lidar Codec: Point Cloud Compression for Spinning Lidars

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.37689`
- **前沿分**：60.6 ｜ **relevance**：48.2
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-11-27 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.37689) ｜ [PDF](https://arxiv.org/pdf/2611.37689)

## 摘要

Autonomous vehicles record vast amounts of lidar data, yet many public driving datasets store their point clouds with little or no compression. Most existing codecs reorder the points, drop some of them or give no bound on the error of a single point, which breaks downstream tasks that rely on the original structure. We therefore define requirements for a general-purpose lidar codec, which keeps every point with its auxiliary channels in its order within a fixed error and decodes in real time. Given these requirements, we find that coding agents identify the structure of the sensor and need less than half the bits of the best published codec that codes all channels, at a token cost of as little as 5 US dollars. Based on their codecs, we propose Spindle, a rule-based codec built on the working principle of a spinning lidar. Each beam fires at a fixed elevation while the sensor rotates, so a sweep can be unrolled into a range image whose rows are the beams and whose columns are the firing times. With a short description of the sensor, only the range and two small angle corrections remain to be coded per point. On nuScenes, Spindle compresses lidar data about 30 times and needs 20 percent fewer geometry bits than the most compact published codec. Against G-PCC, the fastest codec of similar size that keeps the bound, it needs 33 percent fewer bits and decodes over ten times faster, and a slower learned variant saves a further 11 percent. Segmentation and detection networks keep 99 percent of their accuracy without retraining. Code for ten datasets will be released.

## 笔记（人工维护，生成器不碰）

1. 
