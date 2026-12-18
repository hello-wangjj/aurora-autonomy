# RoboForcing: Streaming Action-Conditioned World Models across Embodiments

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28590`
- **前沿分**：60.6 ｜ **relevance**：63.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-18 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.28590) ｜ [PDF](https://arxiv.org/pdf/2612.28590)
- **信号**：▲ 12

## 摘要

Action-conditioned video world models offer a promising approach to simulating physical interactions for embodied AI. To support applications such as policy learning, evaluation, and planning, these models need to learn from diverse sources of physical interactions, faithfully follow commanded actions, and efficiently generate future observations. However, learning from diverse sources is challenging due to differences in their action spaces and camera configurations. We propose RoboForcing, a streaming action-conditioned video world model trained jointly on human and robot interaction videos. We represent both human and robot actions as 2D trajectories by projecting hand and gripper keypoints onto the image plane using per-frame camera poses. We train a mixture-of-experts (MoE) diffusion transformer with 30B total parameters and 2.9B active parameters per token on 7,227 hours of videos. To enable efficient streaming generation, we combine block-causal training with consistency distillation, and further optimize the generator on its own rollouts using a higher-fidelity bidirectional model as the target distribution. We evaluate video prediction across human and robot interactions and measure action controllability on an egocentric human video benchmark. Across 99 held-out cases spanning human and robot interactions, our distilled 4-step generator outperforms its 40-step causal teacher by a median of 0.45 dB in PSNR. On our benchmark for egocentric human video generation, RoboForcing outperforms Cosmos3 Nano and Super, reducing the median hand keypoint error by 67.4% and 69.4%, respectively.

## 笔记（人工维护，生成器不碰）

1. 
