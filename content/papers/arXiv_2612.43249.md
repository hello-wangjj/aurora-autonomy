# DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.43249`
- **前沿分**：75.3 ｜ **relevance**：67.6
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-27 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.43249) ｜ [PDF](https://arxiv.org/pdf/2612.43249)

## 摘要

Autoregressive modeling has emerged as a scalable paradigm for autonomous driving planning; however, supervised token prediction alone induces a misalignment between open-loop imitation and closed-loop objectives. Revisiting autoregression from a policy learning perspective, we propose DAP-R2, an autoregressive driving policy aligned with safety-critical closed-loop objectives via reinforcement learning and test-time reflection. DAP-R2 uses future BEV prediction for training-time dense supervision, while deploying an action-only rollout for high-throughput planning. We design a metric-aligned, critic-free reinforcement learning scheme for efficient policy optimization, along with a lightweight token-level risk reflection for action self-correction. DAP-R2 achieves a strong closed-loop performance of PDMS 94.0 on NAVSIM v1 and EPDMS 91.1 on NAVSIM v2, showing that discrete-token autoregression is not merely a scalable predictor but a natural policy substrate for reinforcement learning and reflection.

## 笔记（人工维护，生成器不碰）

1. 
