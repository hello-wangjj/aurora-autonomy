# Harnessing Frontier Models for Closed-Loop Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.30158`
- **前沿分**：68.8 ｜ **relevance**：80.6
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-18 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.30158) ｜ [PDF](https://arxiv.org/pdf/2612.30158)

## 摘要

Edge cases that induce driving policy failures in simulation can reveal what a policy needs to learn, but often do not provide the expert demonstrations needed to facilitate learning. Common approaches acquire these demonstrations either through reinforcement learning, which requires expensive per-scenario training, or human annotation, which is costly to scale. We instead propose to use the world knowledge and reasoning of frontier models to fill this gap: an agentic driving harness built on top of a multimodal foundation model which serves as a general-purpose solver for challenging scenarios that lack expert trajectories. Our framework, DriveTutor, equips a frontier model with generalized driving skills to reason about difficult situations and execute trajectories in closed-loop simulation. As frontier models are too costly to run onboard, we distill these trajectories and the agent's accompanying reasoning into a compact vision-language-action model that runs without the agent at inference. The DriveTutor harness enables Claude Opus 5.5 to improve from 15.8% to 65.3% completion rate on a held-out subset of HUGSIM, and from 27.9 to 69.0 in HD-Score, when compared against a naive baseline harness. Fine-tuning ReCogDrive on DriveTutor's expert trajectories and reasoning captions yields 51.2 HD-Score, versus 18.2 when fine-tuning on logged human driving. DriveTutor thus offers a scalable path from identifying rare failures to generating the demonstrations needed to learn from them. We will publicly release all code and models to support further research.

## 笔记（人工维护，生成器不碰）

1. 
