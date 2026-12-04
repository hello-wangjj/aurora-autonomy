# Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.01806`
- **前沿分**：76.5 ｜ **relevance**：82.9
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-01 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.01806) ｜ [PDF](https://arxiv.org/pdf/2612.01806)

## 摘要

Autoregressive vision-language-action (VLA) models enable expressive trajectory planning for autonomous driving. However, sequential action-token generation introduces substantial inference latency. Our observations reveal opportunities for acceleration: near-term waypoints admit inexpensive motion-based approximation, while lightweight contextual prediction and conversion from action tokens to physical coordinates incur little overhead. Motivated by these findings, this paper proposes Trailblazer, a speculative decoding framework in which a lightweight draft acts as a trailblazer, charting a candidate trajectory for the frozen autoregressive driving VLA to verify and complete. A compact draft head reuses multimodal prefill features and ego-motion inputs, combining a kinematic prior with learned coordinate residuals to predict all waypoints jointly. The head is supervised by trajectories generated through the frozen target's per-step Top-1 token selection, encouraging agreement with its planning behavior. The target evaluates the proposal in a single parallel verification pass, and geometric comparison in metric waypoint space determines the longest acceptable prefix. The target then completes the remaining trajectory without further drafting. Experiments on nuScenes achieve 2.17x and 2.89x decoding speedups on OpenDriveVLA-0.5B and the Qwen3-VL-4B driving policy trained with R&B-EnCoRe (trajectory-only), respectively. End-to-end speedups are 1.65x and 2.73x, with small changes in waypoint L2 error and collision rate.

## 笔记（人工维护，生成器不碰）

1. 
