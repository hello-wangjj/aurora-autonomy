# Rig Attention: Training-Free Multi-Camera Video Generation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.14551`
- **前沿分**：60.2 ｜ **relevance**：33.1
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-09 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.14551) ｜ [PDF](https://arxiv.org/pdf/2612.14551)

## 摘要

Text-to-video diffusion models have no notion of a multi-camera rig: separate runs from one prompt yield unrelated scenes. Training-free methods trade cross-view consistency for per-view quality: panorama methods join the views at low per-view quality under one global condition, while overlap-editing methods align only the pixels that cameras share. Shared attention across cameras, the standard training-free alternative, fails on RoPE-based video transformers: every camera uses the same positions, so a neighbour lands on top of the attending camera's frame and the views copy one another. We introduce Rig Attention (RigAttn), a training-free mechanism that makes the camera calibration an input to generation. Each camera runs its own copy of the frozen model, and its self-attention also reads the tokens of neighbouring cameras, with their RoPE positions reassigned to where their rays fall in its own frame and continued past its borders. Each view thus remains a full-resolution video with its own prompt or condition, yet the views form one scene, even when the cameras share no pixels. On such a rig, RigAttn is the only method that joins the views while staying close to the backbone's per-view quality, and it ranks first overall, both on the metrics and in a user study. On nuScenes, it has the lowest cross-view error (MEt3R 0.306) of the tested automotive generators, all trained on that dataset, with competitive fidelity. Finally, we demonstrate that the mechanism also transfers to text-to-image and text-to-audio models. Code, videos and demos are on the project page.

## 笔记（人工维护，生成器不碰）

1. 
