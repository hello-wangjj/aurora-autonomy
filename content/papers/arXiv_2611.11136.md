# From Game Generation to Game Playing: Fully Automated Ability Training for Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.11136`
- **前沿分**：62.0 ｜ **relevance**：63.6
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-08 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2611.11136) ｜ [PDF](https://arxiv.org/pdf/2611.11136)

## 摘要

Training vision-language-action (VLA) models to follow gameplay instructions across diverse games is limited by the cost of collecting demonstrations. We introduce a framework that automatically generates game environments and expert demonstrations. An LLM-powered agent uses game-building tools to construct executable environments and tasks targeting specified skills. Programmatic experts then use privileged simulator state to generate aligned instructions, rendered observations, and keyboard and mouse actions. We train our game policy, Script2Play, by post-training a 4B vision-language model with behavior cloning on 150.3 hours of synthetic Minecraft and Roblox gameplay, without human gameplay demonstrations or reinforcement learning. Evaluation on multiple public game benchmarks demonstrates that Script2Play follows gameplay instructions effectively and generalizes across game engines, highlighting the effectiveness of targeted synthetic supervision.

## 笔记（人工维护，生成器不碰）

1. 
