# CoWM-Forecast: A Collaborative Occupancy World Model for Dynamic 4D Scene Forecasting

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.29959`
- **前沿分**：60.8 ｜ **relevance**：48.2
- **主题**：感知与多传感器融合、端到端 / VLA 自动驾驶
- **发布**：2026-12-18 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.29959) ｜ [PDF](https://arxiv.org/pdf/2612.29959)

## 摘要

Occupancy world models (OWMs) forecast future 3D semantic occupancy grids over time by propagating latent states from an ego vehicle's observation history. However, ego-only forecasting is fundamentally observation-bounded: occluded or out-of-range scene elements cannot be reliably predicted even when they are visible to neighboring connected automated vehicles (CAVs). To address this gap, we propose CoWM-Forecast, a collaborative occupancy world model for communication-constrained 4D occupancy forecasting. CoTokenizer compresses dense semantic occupancy grids into discrete bird's-eye-view (BEV) token maps using a codebook shared across CAVs, enabling neighboring CAVs to transmit only compact token indices. CoFormer then performs collaborative latent forecasting through a Cross-Agent Context (CAC) Encoder and a Spatio-Temporal Propagation (STP) Decoder. The CAC Encoder aggregates pose-aligned current token representations from neighboring CAVs, while the STP Decoder leverages current and historical collaborative evidence to forecast future ego-centric occupancy states. Experiments on Co3SOP and CoHFF show that CoWM-Forecast consistently outperforms both single-vehicle world models and the multi-vehicle forecasting baseline given ground-truth future ego trajectories. Compared with the state-of-the-art occupancy forecasting baseline, CoWM-Forecast achieves relative improvements of 9.17% and 12.52% in semantic mean intersection over union (mIoU) averaged across the 1-, 2-, and 3-second forecasting horizons on Co3SOP and CoHFF, respectively. At the 3-second horizon, the corresponding relative improvements are 9.86% and 13.72%, respectively.

## 笔记（人工维护，生成器不碰）

1. 
