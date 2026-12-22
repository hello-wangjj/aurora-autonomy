# Learning Occlusion-Aware Driving with Self-Play: Seeing Less Does Not Teach More

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.30369`
- **前沿分**：61.0 ｜ **relevance**：63.3
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-12-18 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.30369) ｜ [PDF](https://arxiv.org/pdf/2612.30369)

## 摘要

Self-play reinforcement learning has emerged as a viable approach to train performant autonomous driving policies in object-level simulation. Many such policies are trained with full visibility, and even where occlusion is modeled, it remains unclear whether this prepares them for hidden traffic. We present a systematic study of geometric occlusion in self-play driving and analyze whether restricting visibility during training suffices for learning safe behavior under partial observability. Starting from the Waymo Open Motion Dataset scenes and the PufferDrive simulator, we train policies with and without occluded observations and phantom vehicles: scripted cars spawned outside the ego's view that approach it along lanes. On standard validation scenes, restricting visibility barely affects performance, yet the same policies collide in up to 40% of left-turn and parked-car scenarios with hidden conflicts. Occluding observations during training does not remove these failures, whereas training with artificially injected phantom vehicles reduce them consistently, even when surrounding traffic is not controlled by the same policy. The kinematic model also matters for handling occlusion, we evaluate two implementations. aggregate benchmarks can thus overstate robustness to occlusion, and safe driving under partial observability requires exposing policies to consequential hidden encounters, not merely limiting what they see.

## 笔记（人工维护，生成器不碰）

1. 
