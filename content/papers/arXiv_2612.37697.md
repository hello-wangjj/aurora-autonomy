# VoxWM: A Self-Evolving Voxel World Model

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.37697`
- **前沿分**：68.9 ｜ **relevance**：50.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-22 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.37697) ｜ [PDF](https://arxiv.org/pdf/2612.37697)

## 摘要

Interactive world models struggle to combine unbounded spatial persistence, faithful editing, autonomous dynamics, and drift-free observation because existing video and coupled 3D-state pipelines entangle memory, physics, and appearance inside bounded rollouts. We introduce VoxWM (Self-Evolving Voxel World Model), a decoupled paradigm centered on an unbounded, explicit Global Voxel Map as the sole cross-module and cross-frame state interface. Deterministic external storage handles spatial addressing and user interaction exactly, while independent neural operators--communicating strictly via discrete voxel reads and writes--perform neighbor-conditioned spatial expansion (VoxGen), autonomous off-screen physical evolution with static-preservation gating (VoxEvolve), and stateless single-frame rendering (Vox2Pix). On closed-loop end-to-end benchmarks, VoxWM cuts long-horizon revisit LPIPS by 76%-81%, retains 100% of live structural edits after extended excursions, and improves off-screen dynamic evolution IoU by 3.4x-4.4x, with component benchmarks confirming strong evolution stability, coherent 3D completion, and drift-free rendering. These results highlight explicit external 3D state paired with modular neural operators as an effective, promising design for persistent, self-evolving world models.

## 笔记（人工维护，生成器不碰）

1. 
