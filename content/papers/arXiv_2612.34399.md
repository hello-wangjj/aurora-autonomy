# Benchmarking Multimodal-Language Models for Autonomous Driving in Real-World Conditions

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34399`
- **前沿分**：65.7 ｜ **relevance**：49.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34399) ｜ [PDF](https://arxiv.org/pdf/2612.34399)

## 摘要

Cameras are a primary perception source in autonomous driving (AD), yet their physical limitations can produce degraded images that compromise the robustness of downstream decision-making and planning. This paper studies the robustness of Vision-Language Models (VLMs) to realistic camera degradations in AD. To this end, we propose a novel data collection methodology based on a synchronized double-rig camera system that records the same scene simultaneously with a clean and a degraded camera, the latter subject to controlled vibration and exposure changes. With this system, we gather 4481 pairs of clean and degraded driving clips, labelled by large-capacity VLMs through a pipeline aligned with human annotation, which constitute our \textbf{MEIGA} dataset, covering 10 driving tasks ranging from object existence to hazard detection. Using MEIGA, we benchmark 16 VLMs, from small models to large-capacity ones, and show that all of them degrade on corrupted inputs. Finally, we show that small VLMs finetuned on MEIGA match or surpass large VLMs, and that training on a mixture of clean, synthetic and real degraded data yields the best results on degraded clips. Code and dataset at https://cidautai.github.io/MEIGA.

## 笔记（人工维护，生成器不碰）

1. 
