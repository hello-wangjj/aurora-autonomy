# Patronus: A Hybrid-Modular Neuro-Symbolic Architecture for Agentic Driving in Long-Tail Scenarios

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.38400`
- **前沿分**：61.0 ｜ **relevance**：63.3
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-11-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.38400) ｜ [PDF](https://arxiv.org/pdf/2611.38400)

## 摘要

Automated vehicles still fail in the long tail of rare and ambiguous situations, where a conservative planner either breaks a rule unsafely or freezes in place. Vision language action models (VLAs) can reason about such scenes, but they are slow, carry no safety guarantee, and lack training data for rare events. We present Patronus, a hybrid neuro-symbolic architecture with an online and an offline part. Online, IRONMAN pairs a deterministic planner and safety layer (TONY) with an asynchronous VLA, Alpamayo 1.5 (JARVIS). JARVIS chooses among trajectories that TONY has already verified, any request outside that set takes effect only if TONY's physics corroborates it, an attentiveness monitor schedules reasoning by scene risk, and an escalation controller resolves deadlocks onboard with short escape sequences executed at creep speed. Offline, Dr.~STRANGE, under development, recreates hard encounters and their counterfactual variations and keeps a reasoning correction for preference fine-tuning only if re-simulation confirms it. IRONMAN runs in closed loop in CARLA with the 10B-parameter VLA live on a single consumer GPU. An audit of 36 episodes (39,207 control ticks) shows where intent and behavior diverge: the veto never triggered, the vehicle executed the default lane-keeping option on 91\% of ticks, and 23\% of ticks were spent waiting for an escape plan. We describe the fixes these findings motivate and an evaluation protocol on Bench2Drive.

## 笔记（人工维护，生成器不碰）

1. 
