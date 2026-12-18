# Rethinking Exploration in Online RL with Diffusion-Based Robot Policies

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.17766`
- **前沿分**：64.5 ｜ **relevance**：64.3
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-18 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.17766) ｜ [PDF](https://arxiv.org/pdf/2612.17766)
- **信号**：▲ 2

## 摘要

Reinforcement learning (RL) offers a promising approach to post-training diffusion-based generalist robot policies through interaction. However, exploration spans a high-dimensional space across denoising steps, action chunks, and task episodes, making useful behavioral variations difficult to discover. Guided by an inference-time study of pretrained policies, we propose PACE-GRPO (Persistent Action perturbations for Concentrated Exploration), a GRPO-based framework that structures exploration along three dimensions. Output-space perturbation injects noise into the final action output while keeping denoising deterministic. Temporally coherent perturbation applies one action offset to all the actions of a chunk and carries it over to the following chunks. Windowed exploration confines perturbations to a short interval within each episode. We evaluate PACE-GRPO with both a world action model and a vision-language-action model. It outperforms state-of-the-art methods across three simulation benchmarks (RoboCasa, LIBERO-Plus, and DexSuite) and on a real robot, with evaluations spanning grippers and dexterous hands. Ablations show contributions from each exploration component. Compared with prior RL methods, PACE-GRPO achieves larger gains over imitation learning baselines.

## 笔记（人工维护，生成器不碰）

1. 
