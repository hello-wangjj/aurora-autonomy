# Turning Actions Against Policies: Adversarial 3D Objects for Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.21649`
- **前沿分**：68.6 ｜ **relevance**：50.6
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.21649) ｜ [PDF](https://arxiv.org/pdf/2612.21649)

## 摘要

Vision-language-action (VLA) models couple visual perception with robotic control, making their actions vulnerable to adversarial changes in workspace appearance. We study adversarial 3D textures on a fixed carrier placed in the robot's workspace, where only the surface texture is optimized to disrupt closed-loop manipulation. This setting presents two challenges: maximizing action deviations does not necessarily produce opposing control decisions, while surrogate-rendered observations can introduce discrepancies in policy evaluation and native rendering lacks texture gradients. To specify explicit counteractions, we propose control-aware action reversal, which derives opposing translation, inverse rotation, and opposite gripper targets from clean-policy predictions. To optimize the 3D texture toward these targets, we develop native-forward gradient transport, which evaluates policy losses on native simulator observations while approximating the rendering Jacobian through an aligned surrogate. Experiments across four LIBERO suites demonstrate substantial disruption of OpenVLA and OpenVLA-OFT, with mean task success dropping by up to 64.4 percentage points, alongside cross-model transfer without target-policy optimization. These findings reveal the vulnerability of closed-loop VLA control to persistent adversarial 3D appearance.

## 笔记（人工维护，生成器不碰）

1. 
