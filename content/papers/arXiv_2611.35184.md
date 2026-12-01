# DhakaSense: A Multimodal Driving Dataset and Benchmark for Dense, Heterogeneous Traffic in Dhaka

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.35184`
- **前沿分**：60.0 ｜ **relevance**：63.0
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-11-25 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.35184) ｜ [PDF](https://arxiv.org/pdf/2611.35184)

## 摘要

Most autonomous driving systems are developed and evaluated on data from structured roads where traffic keeps to marked lanes. South Asia holds around 25.4% of the world's population, and its urban traffic often mixes cars, buses, CNG auto-rickshaws, cycle rickshaws, motorcycles and pedestrians on dense, heterogeneous and frequently unmarked roads. Perception and planning for such traffic can only be trained and tested on 3D data that records where every road user is and how it moves. There are comparatively few 3D driving datasets that capture this type of traffic and the interactions that occur within it. We present DhakaSense, a multimodal driving dataset and benchmark collected in Dhaka, Bangladesh, covering 14 h 35 min of driving across 175 scenes from afternoon into dusk. A low-cost sensor rig combines a Livox Mid-360 LiDAR, stereo depth cameras, six RGB cameras and post-processed GNSS/INS ego pose. The released sequences include 3D bounding boxes, per-point labels and instance identities across an 8-class taxonomy, with CNG auto-rickshaws and cycle rickshaws represented as distinct categories. The data are annotated by a semiautomatic pipeline that combines a COCO detector, a regionally fine-tuned detector and foundation-model segmentation lifted into the LiDAR point cloud. The benchmark covers 3D detection, point segmentation, odometry, localization, depth and occupancy, with every result reported per traffic-density level. In the initial baselines, detection accuracy varies with the distribution of keyframes across traffic conditions, while LiDAR odometry maintains metre-level error over kilometre-scale sequences. The dataset, collection rig, annotation pipeline and evaluation protocol are released to support further study of autonomous driving in South Asian urban environments.

## 笔记（人工维护，生成器不碰）

1. 
