# DriveSurgeon: LLM Agents Repair Autonomous Driving Policies by Weight Space Editing

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.16385`
- **前沿分**：77.4 ｜ **relevance**：53.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-10 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.16385) ｜ [PDF](https://arxiv.org/pdf/2612.16385)

## 摘要

A driving policy that fails in a specific situation is usually repaired by fine-tuning on demonstrations, which needs expert actions where it fails and can erode behaviour that worked before. We present DriveSurgeon, to our knowledge the first application of weight-space programming (WSP) to end-to-end autonomous driving: a large language model (LLM) agent repairs a frozen driving policy by editing a few of its weights directly. The agent reads weights and recorded features, writes new values in closed form, tests them in budgeted closed-loop rollouts, and may submit only a candidate that passes retention checks on ordinary driving; it uses no backpropagation and no expert actions in the failing situation. In CARLA, the agent edits 265 of the 69 million parameters of a TransFuser v6 policy, turning a never-active neuron into a detector of a car cutting in and wiring it to the brake. On cut-in-and-brake routes in two towns the agent never drove, strict success rises from 25.0 % to 83.3 %, and to 75.0 % in a repeat pass, with no route broken, and on 141 ordinary routes it completes 93.6 % in a single pass with no reproducible regression and unchanged route times; an agent that practised only on the failing scenario instead stalled the car on 27.7 % of them. In MetaDrive, all 18 sessions significantly improve a policy under localization drift; with retention checks, drifted success doubles from 21.0 % to 42.9 % while clean success stays at 98.8 %.

## 笔记（人工维护，生成器不碰）

1. 
