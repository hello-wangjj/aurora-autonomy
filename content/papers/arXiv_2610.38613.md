# TRIM: Temporal Run-Time Monitoring of 3D Object Detection via Activation Statistics

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.38613`
- **前沿分**：62.4 ｜ **relevance**：48.7
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-10-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2610.38613) ｜ [PDF](https://arxiv.org/pdf/2610.38613)

## 摘要

Reliable perception is essential to intelligent transportation systems, yet deep neural networks can silently miss safety-critical objects while continuing to produce apparently plausible outputs. Existing run-time monitors for 3D object detection generally assess each frame independently and therefore cannot exploit the temporal evolution of occlusion, point sparsity, and scene complexity. We present TRIM, a lightweight temporal monitor that detects missed-object failures without modifying or retraining the underlying detector. TRIM summarises intermediate activations using compact channel-wise statistics and processes short sequences of these summaries with a temporal convolutional network. Experiments on NuScenes show that temporal monitoring improves AUROC from 0.686 to 0.704 and reduces the false alarm rate at 95% recall from 0.818 to 0.759 compared with single-frame monitoring. Early and intermediate backbone features provide the strongest monitoring signal, while the temporal inference head requires only 0.159 ms on a CPU.

## 笔记（人工维护，生成器不碰）

1. 
