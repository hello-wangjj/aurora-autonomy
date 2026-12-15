# DriveDistill: A Unified Distillation Framework for Real-Time Autonomous Driving with Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.21380`
- **前沿分**：76.0 ｜ **relevance**：67.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.21380) ｜ [PDF](https://arxiv.org/pdf/2612.21380)

## 摘要

Vision-Language-Action (VLA) models enable autonomous driving with interpretable language reasoning, yet their computational demands hinder real-time deployment. We introduce DriveDistill, a unified distillation framework that preserves driving and reasoning capabilities in lightweight student models while decoupling time-critical action prediction from optional post-hoc language generation. Validated across two structurally distinct VLAs, SimLingo and OmniDrive, DriveDistill achieves 4.5x and 8.1x faster vision-language inference, respectively, while accelerating vision-only driving by up to 60.4x and 12.3x relative to full teacher inference. On Bench2Drive benchmark, the distilled vision-only SimLingo retains a driving score of 87.08 versus 87.75 for the teacher, achieving real-time inference at 17.48 ms/frame while allowing post-hoc language explanation. Similarly, on nuScenes, the distilled OmniDrive maintains competitive planning performance while improving language commentary quality. These results establish DriveDistill as a generalizable framework for efficient autonomous driving across diverse VLA architectures while retaining comparable driving and language capabilities.

## 笔记（人工维护，生成器不碰）

1. 
