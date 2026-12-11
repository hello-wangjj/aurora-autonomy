# Real-Time VLAs with World Model Foresight

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.17132`
- **前沿分**：75.0 ｜ **relevance**：67.5
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-11 ｜ **来源**：papers_cool（多源：papers_cool、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2612.17132) ｜ [PDF](https://arxiv.org/pdf/2612.17132)
- **信号**：▲ 18

## 摘要

The high inference latency of vision-language-action (VLA) policies remains a major obstacle to real-time robot control. Asynchronous action chunking overlaps VLA inference with robot execution, but each new chunk is still planned from a stale visual observation, causing observation-execution misalignment. We propose WM4VLA, a real-time VLA inference framework that mitigates this misalignment by forecasting the execution-time observation. WM4VLA follows an execution-aligned schedule that coordinates ongoing robot execution with sequential world-model forecasting and VLA inference. As the robot executes committed actions, the world model first forecasts the execution-time observation, and the VLA then plans the next chunk from that forecast. Because forecasting precedes VLA inference, every millisecond of world-model latency extends the required forecast horizon, tightly coupling forecasting accuracy and speed. WM4VLA addresses this coupling through two key designs, namely a horizon-conditioned world model that learns action-conditioned dynamics and directly forecasts the observation at the scheduled horizon without generating intermediate frames, and an end-to-end acceleration scheme that reduces latency from 4.18 s to 31.3 ms on a single consumer-grade NVIDIA RTX 4090 GPU. To evaluate WM4VLA, we conduct challenging experiments in simulation on Kinetix and Meta-World, and on a real-world dynamic conveyor-picking task. Our method outperforms real-time asynchronous VLA baselines both without and with policy retraining, demonstrating the feasibility of world-model foresight for high-fidelity real-time control.

## 笔记（人工维护，生成器不碰）

1. 
