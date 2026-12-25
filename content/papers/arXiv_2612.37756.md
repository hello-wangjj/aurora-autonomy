# PULSE: Real-Time Flagging of Patch-Induced Stop-Sign Misses in Autonomous Vehicles

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.37756`
- **前沿分**：61.9 ｜ **relevance**：33.6
- **主题**：工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-21 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.37756) ｜ [PDF](https://arxiv.org/pdf/2612.37756)

## 摘要

Autonomous vehicles rely on camera-based object detectors to find stop signs, and a printed adversarial patch can hide a sign from the detector for long enough that the vehicle does not stop. Defenses that remove the patch are too slow to run on every frame of an embedded computer, so recent work runs them only when a low-cost trigger suspects an attack. We show that a fixed trigger does not transfer reliably across object detectors. It raises false alarms in 93% of clean runs with one detector and flags at most 5% of patched runs with four others. We therefore propose PULSE, a trigger calibrated using clean runs from the detector in use. PULSE uses these runs to model normal detector behavior. At runtime, it accumulates missed detections and frame-to-frame changes in confidence to flag abnormal missed detections of the sign. It needs no attack data and no additional neural network, and it costs 23 microseconds per frame. On five object detectors in the CARLA simulator, PULSE keeps the false alarms at or below 5%. After calibration at three new signs, the PULSE fallback reduces stop-line violations from 42% to 25%, while a simpler rule calibrated on the same clean runs leaves 40%. On a small-scale vehicle (QCar2), the vehicle stopped at all 20 black- and white-patched signs in 10 runs with the fallback on, while all three black-patch runs with the fallback off failed. Our patches cover part of the sign or were optimized for another detector, and the thresholds must be fitted again for each detector, site and session.

## 笔记（人工维护，生成器不碰）

1. 
