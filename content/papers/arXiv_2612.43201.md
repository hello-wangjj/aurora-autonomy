# MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.43201`
- **前沿分**：76.5 ｜ **relevance**：82.9
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-23 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.43201) ｜ [PDF](https://arxiv.org/pdf/2612.43201)

## 摘要

The computational and memory demands of billion-parameter vision-language-action (VLA) foundation models create a growing efficiency gap for real-time autonomous driving. We investigate how architectural specialization and shared computation can improve planning performance without scaling model size. We propose MoEAD, an efficient heterogeneous mixture-of-experts framework for end-to-end diffusion driving. With only 12.56M trainable parameters atop a frozen ResNet-34 backbone, MoEAD combines a shared diffusion base with four behavior-specific experts through per-trajectory Top-2 routing, generating diverse trajectory candidates in a single two-step denoising pass. To address gradient imbalance and directional conflicts during multi-branch training, we introduce AnchorGrad, an asymmetric gradient coordinator that imposes relative norm bounds and a primary-centered trust region. We establish a theoretical lower bound on primary-gradient alignment before optimizer preconditioning, with no additional inference cost. On 12,146 NAVSIM navtest scenes, MoEAD achieves a mean Predictive Driver Model Score of 89.98 across three inference-noise seeds, reaching a peak of 90.04 without online reinforcement learning. On an NVIDIA RTX PRO 6000 at batch size one, MoEAD achieves 39.2 FPS in eager FP32 with 322 MB of peak GPU memory and 110.4 FPS with FP32 CUDA Graph replay. Expanding the candidate pool from 20 to 100 adds only 1.0 ms for MoEAD versus 23.0 ms for repeated DiffusionDrive sampling with the same ranker in eager FP32. Compared with WAM-Diff at its default reduced precision on the same GPU, MoEAD in eager FP32 achieves a 167-fold inference speedup and uses 82 times less peak GPU memory. These results demonstrate the potential of architectural specialization and computation sharing for efficient autonomous driving. Code and model weights will be available at https://github.com/COOWAI/MoEAD.

## 笔记（人工维护，生成器不碰）

1. 
