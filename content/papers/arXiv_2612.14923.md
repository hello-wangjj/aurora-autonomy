# CARLAcoustics: An Open-Source, Modular Approach to Dynamic Acoustic Generation for the CARLA Simulator

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14923`
- **前沿分**：60.8 ｜ **relevance**：78.2
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-09 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.14923) ｜ [PDF](https://arxiv.org/pdf/2612.14923)

## 摘要

Driving simulators model visual rendering and dynamics in detail, yet vehicle and traffic acoustics remain largely absent. Because Car Learning to Act (CARLA) lacks native audio, researchers must run silent simulations or maintain custom engine forks. We present CARLAcoustics, a modular client-side framework that adds dynamic vehicle and environmental audio to CARLA via its Python application programming interface (API) and Open Audio Library (OpenAL) without modifying simulator source code. CARLAcoustics maps telemetry to combustion and electric powertrains, tire-pavement contact, wind, Doppler shifts, and semantic ambient zones, and approximates cabin attenuation with a two-stage biquad filter. Evaluation covers three parts: (1) pitch-resampled engine harmonic verification and single-vehicle cabin calibration (3.52 dB root mean square error (RMSE) over 100 Hz-16 kHz, tied with a single high-shelf stage while the 45 Hz peaking stage lowers 40 Hz-16 kHz error from 4.65 to 4.08 dB, plus filter-before-resampling drift analysis); (2) co-hosted runtime benchmarks up to 50 spawned vehicles (10-vehicle render cap), giving 5.13 ms median and 6.91 ms p95 client main-loop execution time (not end-to-end audio latency) at 14.2 Hz traffic-state refresh, and 1.27 ms/6.85 ms perspective switches; and (3) an exploratory fixed-order online perception study (N = 52), where out-of-view hazard identification was higher for audio-enabled than preceding silent clips, pure-audio lateral localization exceeded chance, and highway speed estimates shifted upward from visual underestimation, with asymmetric front-back ambiguity under static generic head-related transfer functions (HRTFs). MIT-licensed code and open-licensed demonstration audio assets are available at https://git.ieem-ka.de/simulator-environments/carlaverse/carlacoustics.

## 笔记（人工维护，生成器不碰）

1. 
