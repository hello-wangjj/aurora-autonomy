# Spike and Stop Early: Neuromorphic-Friendly End-to-End Driving with Risk-Aware Adaptive Ticks

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.00943`
- **前沿分**：67.2 ｜ **relevance**：50.2
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-01 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.00943) ｜ [PDF](https://arxiv.org/pdf/2612.00943)

## 摘要

Camera-LiDAR fusion transformers run at every control cycle in end-to-end autonomous driving, where onboard compute energy is limited. Spiking neural networks can reduce energy use on neuromorphic hardware by replacing multiply-accumulate operations with sparse accumulations. However, fixed-tick spiking transformers use the same number of synchronous updates for every frame, whether the road ahead is empty or a vehicle cuts in. We present SpikeFuser, a spiking camera-LiDAR fusion transformer for end-to-end driving, and evaluate it in closed loop. Its encoders, multi-scale fusion transformers, and perception decoders are spike-driven. Its attention mechanism replaces softmax with base-2 weights derived from integer spike scores and requires no exponential operations, divisions, or layer normalization. SpikeFuser also adapts the number of ticks per frame without retraining its backbone. An exit head reads the frozen backbone after two of four ticks. A geometric rule uses the planned path and the controller's brake decision to determine whether to run the remaining two ticks. On the CARLA Longest6 benchmark, the four-tick model achieves a driving score of 44.8 at an estimated 28.4 mJ per frame, using about 18% of the compute energy of its dense counterpart. Its driving score is comparable to that of the released TransFuser checkpoint evaluated in the same pipeline (42.0) and to the reported TransFuser scores (42.5 for a single model and 47.3 +/- 5.7 for an ensemble). Adaptive ticks reduce estimated compute energy by a further 27% while achieving a driving score of 44.1. Code is available at https://github.com/Aref7792/Spikefuser.

## 笔记（人工维护，生成器不碰）

1. 
