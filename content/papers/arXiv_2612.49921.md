# Targeted Adversarial Attacks on Flow-Matching Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.49921`
- **前沿分**：64.5 ｜ **relevance**：64.3
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-31 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.49921) ｜ [PDF](https://arxiv.org/pdf/2612.49921)

## 摘要

Vision-language-action (VLA) models are increasingly deployed on physical robots, where attacks can affect real-world actions. Existing targeted attacks, however, rely on testing candidate inputs on the robot or poisoning the training data. We show that a static visual or language input, optimized without either requirement, can drive a flow-matching VLA to a target behavior while preserving the original instruction. Our attacks cover visual and language inputs, ranging from digital manipulation to physical stickers and printable text. To represent the target behavior, we use trajectory-level reference data collected from a few executions, reconstructed from videos, or concatenated from trajectory segments. From these data, we formulate a common velocity-matching objective for both modalities, avoiding back-propagation through multi-step action integration. We prove a theoretical bound relating this objective to the action-chunk prediction error. Visual inputs are optimized directly, with a differentiable print-to-camera model for stickers, while language inputs use a gradient-guided token search that rotates across reference trajectories and ranks candidates in two stages. Experiments on four flow-matching VLAs and 90 LIBERO-Goal task pairs (with over 300,000 rollouts) show that our attacks induce attacker-chosen behaviors, including under more challenging conditions. We further analyze attack mechanisms and validate our attacks on a physical robot.

## 笔记（人工维护，生成器不碰）

1. 
