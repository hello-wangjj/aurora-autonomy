# Dual-Channel Human Intervention Learning and Variable Residual Authority for Frozen-VLA Residual RL

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05206`
- **前沿分**：64.2 ｜ **relevance**：64.3
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.05206) ｜ [PDF](https://arxiv.org/pdf/2612.05206)

## 摘要

Pretrained vision-language-action (VLA) models can be adapted to a target environment with online reinforcement learning, but updating the large model during training is costly. Where inference and learning share a single GPU, a practical alternative is to finetune the VLA once, freeze it, and leave the remaining adaptation to two small learned components: a residual policy that proposes bounded edits to the frozen model's actions, and a critic that ranks the resulting candidates. Human interventions collected during that adaptation can enter the update at three structurally different places: the residual actor that proposes corrections, the critic that ranks them, and the bound on how far a correction may depart from the proposal it edits. This paper presents a framework that uses interventions at all three. Dual-Channel Human Intervention Learning (DC-HIL) supervises the residual with the operator's correction, expressed relative to the base proposal it replaced and projected into the currently admissible range, and separately lowers the value of the autonomous actions that preceded a takeover. Variable Residual Authority (VRA) learns the bound itself from how often the operator's corrections exceed it, with the entropy target adjusted so that the temperature does not chase the bound as it moves. On three real manipulation tasks DC-HIL + VRA outperforms an otherwise identical baseline that also collects human interventions but replays them as ordinary training data. The advantage persists when that baseline is run at the same, larger correction bound the learned authority reaches, indicating that the gain comes from how the interventions are used rather than from a wider bound alone.

## 笔记（人工维护，生成器不碰）

1. 
