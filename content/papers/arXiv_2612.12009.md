# Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.12009`
- **前沿分**：69.3 ｜ **relevance**：80.8
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-07 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.12009) ｜ [PDF](https://arxiv.org/pdf/2612.12009)

## 摘要

Vision-language-action (VLA) models are emerging as a promising paradigm for autonomous driving, but their latency poses substantial challenges for real-time deployment. Two operations account for much of this cost: processing multi-camera visual histories and generating reasoning token by token. To overcome these limitations, we propose GlanceDrive, an acceleration framework for driving VLAs with three parts. First, Glance uses a small encoder to summarize changes since the last Look as compact delta tokens, which the VLA reads through gated attention alongside the Look's cached context. Second, a Gaze Policy dynamically selects Look (read all camera frames), Glance (read compact visual updates), or Hold (follow the current plan). Third, One-Pass Decide scores candidate decision phrases in a single forward pass and plans from the selected phrase's cached representation. We also introduce a real-time AlpaSim protocol that advances the vehicle on its previous plan during measured inference delays, revealing consequences hidden by standard evaluation that pauses for predictions. Across PhysicalAI-AV and nuReasoning, open-loop speedups in average computation per timestep reach 9.3-10.1$\times$ for Alpamayo 1.5, 2.0-2.2$\times$ for FlashDrive and 6.1-8.6$\times$ for Qwen-Drive-1.0, respectively, with comparable or lower minADE and improved nuReasoning planning scores. On standard (offline) closed-loop AlpaSim, GlanceDrive maintains comparable driving quality at 4.5$\times$ lower simulation-step latency; real-time evaluation preserves its standard-evaluation driving quality as slower baselines deteriorate.

## 笔记（人工维护，生成器不碰）

1. 
