# Real-Time Radar Semantic and Panoptic Scene Understanding

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.26816`
- **前沿分**：67.1 ｜ **relevance**：50.1
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-10-19 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2610.26816) ｜ [PDF](https://arxiv.org/pdf/2610.26816)

## 摘要

Robust scene understanding under varying environmental conditions is essential for safe autonomous driving. While cameras and LiDAR degrade in adverse weather and poor lighting, Frequency-Modulated Continuous-Wave (FMCW) spinning radar provides dependable 360° perception at extended ranges with minimal compute cost. However, real-time FMCW radar scene understanding is challenging due to complex signal returns, limited temporal resolution, and scarce annotated datasets. We introduce StreamRPS, a novel framework for streaming FMCW radar panoptic segmentation, comprising an automated label-generation pipeline via LiDAR scene completion and a real-time streaming network for semantic and panoptic segmentation. Our encoder-decoder streaming architecture comprises a radar-specific hierarchical Transformer encoder and task-specific decoders for semantic or panoptic prediction. Our encoder introduces a stem to capture range-dependent signatures, anisotropic patch embeddings to preserve angular resolution, and axial polar attention to separately model the periodic azimuth and bounded range axes. We further introduce azimuth roll rotation augmentation to simulate ego-vehicle rotation during training. Comprehensive experiments on the SAX and BOREAS datasets validate both our auto-labeling methodology and streaming segmentation network against established baselines. We outperform the strongest baseline by at least 1.4pp while processing sectors at over 400 FPS in a 4-sector streaming setting. We additionally provide manual annotations for 100 SAX radar scans, enabling independent evaluation of the entire framework.

## 笔记（人工维护，生成器不碰）

1. 
