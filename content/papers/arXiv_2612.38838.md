# DG-BevGAN: Domain-Generalized BEV Image Synthesis via Multi-Task Adversarial Learning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.38838`
- **前沿分**：62.4 ｜ **relevance**：33.7
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-23 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.38838) ｜ [PDF](https://arxiv.org/pdf/2612.38838)

## 摘要

Bird Eye View (BEV) representations are widely used in autonomous driving for perception and driver assistance. While homography-based surround-view systems improve driving context awareness, they are limited by range and occlusions and suffer from geometric distortions. Learning-based BEV representations address these issues for perception tasks but typically do not generate a coherent visualization for the driver. In this work, we introduce a multi-task adversarial training framework for BEV image synthesis to bridge the gap between synthetic and real data. We propose two strategies: (1) Domain-Generalized-BevGAN (DG-BevGAN), which improves learned representations by incorporating an auxiliary task, and (2) Domain-Transfer-BevGAN (DT-BevGAN), a two-phase training scheme that first learns features from real data on auxiliary tasks from which the generative head is then trained to synthesize BEV images on synthetic data. Both approaches demonstrate the feasibility of GAN-based BEV image generation for real vehicles equipped with fisheye cameras, including unseen configurations. In particular, DT-BevGAN improves geometric layout consistency in certain real-world scenarios, while DG-BevGAN achieves the best overall perceptual and quantitative results on synthetic benchmarks, outperforming the baseline on four out of five metrics (improvement of 21% on LPIPS and on 15% on FID).

## 笔记（人工维护，生成器不碰）

1. 
