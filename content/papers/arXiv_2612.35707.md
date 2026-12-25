# RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.35707`
- **前沿分**：61.0 ｜ **relevance**：78.3
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.35707) ｜ [PDF](https://arxiv.org/pdf/2612.35707)

## 摘要

Vision-language-action (VLA) models offer a promising paradigm for autonomous driving, but their high inference latency hinders real-time deployment on edge devices. A 10 Hz planner allows 100 ms per step, yet Alpamayo-R1 takes 172 ms on an H100 GPU even with FlashDrive, a state-of-the-art acceleration pipeline. Existing driving VLAs perform context-agnostic computation, processing all camera views at every step regardless of relevance. Our key insight is that the amount and spatial distribution of visual information needed for accurate planning vary across driving contexts, creating an opportunity for inference optimization. We present RT-Glance, a lightweight framework that adapts VLA reasoning computation to driving context. Unlike existing acceleration techniques, RT-Glance determines where computation is needed before processing new frames. It projects a corridor along the model's previous trajectory into each camera, encodes only cameras that see it, and refreshes tokens ranked highest by a learned scorer. Other tokens retain their previous representations, allowing the model to maintain a view of the whole scene. To prevent incorrect plans from persisting without correction, RT-Glance bounds every token's age and refreshes the whole scene at low speed. We evaluate RT-Glance on three Alpamayo models (2B to 10B parameters) across server and edge GPUs. On an H100, it runs Alpamayo-R1 and Alpamayo 1.5 in about 81 ms per step, meeting the 100 ms deadline in 99% of steps. This is a 2.1x speedup over FlashDrive without accuracy degradation on either model. On a Jetson AGX Thor, it accelerates Alpamayo 2 Edge by 2.7x with no accuracy loss. These results show that driving context provides a new, complementary dimension for VLA inference optimization, improving the latency-accuracy trade-off for real-time deployment on resource-constrained edge devices.

## 笔记（人工维护，生成器不碰）

1. 
