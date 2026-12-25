# Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.38396`
- **前沿分**：74.8 ｜ **relevance**：82.4
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-23 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.38396) ｜ [PDF](https://arxiv.org/pdf/2612.38396)

## 摘要

Reinforcement learning (RL) is increasingly adopted for post-training of Vision-Language-Action (VLA) models in end-to-end autonomous driving. However, existing approaches mainly optimize a single policy, leaving the effect of different RL treatments on driving capabilities underexplored. Under structured driving rewards, we find that GRPO's variance-dependent scaling changes the relative optimization emphasis across rollout groups. Motivated by this, we introduce reward-variance-aware RL, which explores different treatments of variance-dependent scaling to induce complementary driving specializations. Specifically, Dr.GRPO removes standard-deviation normalization and yields a safety-oriented expert, while our Variance-Gated Scaling GRPO (VGS-GRPO) retains controlled variance-dependent scaling and produces a progress-oriented expert from the same base policy and RL data. Building on this finding, we propose Driving-OPD, a three-stage post training framework consisting of supervised fine-tuning (SFT), reward-variance-aware RL for complementary expert learning, and On-Policy Distillation (OPD) for expert integration. We use Win-Margin-Based Scenario Selection and Dual-Teacher Routing to improve multi-expert distillation by providing more effective expert-specific supervision. Without explicit Chain-of-Thought reasoning or additional planning modules, Driving-OPD directly generates trajectories autoregressively and achieves 92.8 PDMS on NAVSIM v1 and 91.4 EPDMS on NAVSIM v2, highlighting the strong post-training potential of autoregressive Driving VLAs.

## 笔记（人工维护，生成器不碰）

1. 
