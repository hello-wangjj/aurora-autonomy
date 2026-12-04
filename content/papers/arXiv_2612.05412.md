# When Action History Overrides Vision: Understanding and Mitigating Late-Layer Copying in Multimodal Game Agents

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05412`
- **前沿分**：78.3 ｜ **relevance**：53.5
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.05412) ｜ [PDF](https://arxiv.org/pdf/2612.05412)

## 摘要

Vision-language-action (VLA) agents in 3D games condition each step on recent video frames and their own past actions to sustain motion across occlusions. When the scene changes abruptly, however, those past actions can override current vision: in Minecraft, an agent can note that a target vanished and still emit repeated attack commands. Studying three open VLA backbones from 2B to 9B parameters, we find that late hidden states still linearly encode visual target direction, yet a small set of late Softmax attention heads drives stale-action repetition. On identical camera-turn clips in fine-tuned OpenHA-7B, swapping those heads' outputs from a conflicting history induced 19 of 20 wrong-way turns, while the reverse swap restored all 20 turns. To suppress stale copying without freezing other action channels, we train LoRA adapters on paired histories with counterfactual loss masked to the changing channel. Under matched budgets, transition accuracy improves across all three backbones, and OpenHA-7B solves 21 of 27 closed-loop Minecraft worlds versus 12 for authentic-history training. In ViZDoom, a Minecraft-trained GameScaling-2B adapter cuts empty-air firing from 51.1% to 4.6% without Doom fine-tuning.

## 笔记（人工维护，生成器不碰）

1. 
