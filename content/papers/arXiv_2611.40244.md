# QuadArm-VLA: Shaping Vision-Language-Action Systems for General Quadrupedal Whole-Body Loco-Manipulation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.40244`
- **前沿分**：62.3 ｜ **relevance**：48.7
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.40244) ｜ [PDF](https://arxiv.org/pdf/2611.40244)

## 摘要

Autonomous quadrupedal loco-manipulation systems remain underexplored. Extending humanoid vision-language-action (VLA) pipelines is not straightforward, as this composite embodiment has no direct kinematic counterpart from which motion references can be retargeted. This raises two open questions: how an arm-body-coordinated whole-body controller should be derived, and how it should be bridged with a VLA policy using an appropriate action representation. Our key insight is that coordination discovery and execution can be separated. We first train a whole-body controller that discovers arm-body coordination and serves as the teleoperation interface, then re-express this coordination in a decoupled controller whose structured interface enables precise execution. We subsequently adapt a pretrained VLA to predict this interface, and the resulting system, QuadArm-VLA, reaches 91% average task progress across five mobile, contact-rich, and constrained manipulation tasks. Real-world demonstrations are available at https://quadarm-vla.github.io/. Our results provide practical guidance for acquiring coordinated motion and constructing VLA action interfaces for embodiments without a natural kinematic counterpart, and we will open-source our code to aid future research on relevant systems.

## 笔记（人工维护，生成器不碰）

1. 
