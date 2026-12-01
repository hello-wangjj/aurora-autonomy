# SkilledVLA: Integrating Classical Skills into Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41634`
- **前沿分**：65.5 ｜ **relevance**：49.6
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2611.41634) ｜ [PDF](https://arxiv.org/pdf/2611.41634)

## 摘要

Vision-language-action models (VLAs) are a powerful tool for robot control, presenting a unified architecture that can learn to solve a wide range of tasks and generalize to novel scenes and instructions without requiring human-engineered controllers. However, by embracing end-to-end learned control, VLAs discard decades of progress in classical robotics, along with the speed, reliability, and efficiency of classical solutions. In this work, we seek to combine the generalizability of VLAs with the performance of classical skills. We present SkilledVLA, a system that adds the ability to invoke classical skills directly into a VLA. SkilledVLA modifies a traditional VLA by adding two auxiliary outputs per arm: a \textit{classifier} head, which selects which skill (if any) to invoke, and a \textit{target} head to parameterize the classical skills. By directly incorporating skill use into the action-space of the VLA, we seamlessly integrate classical skills at the VLA's native inference rate. When evaluated on a real Unitree G1, SkilledVLA raises end-to-end success from 5\% to 60\% on a bimanual ballistic toss task and from 20\% to 50\% on a long-horizon toast-preparation task. Against a suite of six DexMimicGen simulation tasks across two embodiments, the same architecture outperforms a vanilla fine-tuned VLA, a hierarchical VLA, and a VLM orchestrator. Gains were most obvious in the tasks where tolerance was the tightest. For demonstration videos and more information see: https://rumilog.github.io/skilledvla/

## 笔记（人工维护，生成器不碰）

1. 
