# PowerVLA: A Progress-Guided and Execution-Aware Vision-Language-Action Framework for Power Distribution Operations

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.09076`
- **前沿分**：63.3 ｜ **relevance**：79.0
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-05 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.09076) ｜ [PDF](https://arxiv.org/pdf/2612.09076)

## 摘要

Live working and switching operations in power distribution networks require precise manipulation and reliable execution under strict grid safety codes and procedural constraints. Existing Vision-Language-Action (VLA) models lack explicit modeling of arm-hand coordination and task progress in complex electrical maintenance scenarios. Moreover, conventional imitation learning underutilizes historical trajectories of varying quality, while high-voltage safety risks limit further policy improvement through online reinforcement learning (RL). To address these limitations, this work proposes PowerVLA, an execution-aware dexterous VLA framework for autonomous power distribution operations. PowerVLA employs Dexterous VLA to achieve coordinated control of the robotic arm and dexterous hand, uses a progress execution expert together with an execution state machine to monitor critical operation steps, and further exploits progress signals for offline trajectory relabeling and value-based policy optimization. Experiments on real wheeled humanoid robot and bipedal humanoid robot show that PowerVLA achieves an average success rate of 90% across typical distribution tasks (e.g., knob switching, plug insertion), long-horizon tasks, and tool-based inspection tasks, outperforming the strongest external baseline by 31 percentage points and the variant without offline RL by 12 percentage points. The results demonstrate that using task progress as a unified signal can effectively connect execution monitoring with offline policy optimization, thereby improving the operational reliability of intelligent inspection and maintenance robots in power distribution scenarios without requiring risky online RL interactions.

## 笔记（人工维护，生成器不碰）

1. 
