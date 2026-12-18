# COOK-E: Beyond Solo Tasks, Towards Human-Robot Collaboration in Long-Horizon Kitchen Tasks

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.27404`
- **前沿分**：60.6 ｜ **relevance**：63.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-18 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.27404) ｜ [PDF](https://arxiv.org/pdf/2612.27404)
- **信号**：▲ 42

## 摘要

Are current embodied policies ready to collaborate with real humans? While reliable human-robot collaboration (HRC) requires the joint evaluation of robot manipulation, planning, communication, and latency, existing benchmarks typically evaluate these capabilities in human-free environments, with scripted partners, or in simplified setups, and they neglect inference latency. Consequently, the ability of current embodied policies to collaborate with humans in practice remains unclear. We introduce COOK-E (COllaborative Open Kitchen-Evaluation), an HRC benchmark comprising five long-horizon kitchen tasks designed to capture the diverse challenges of real-world collaboration, including sequential and parallel collaboration, fine-grained manipulation, time-dependent constraints, and shared-resource constraints. We develop an adaptive human partner that integrates a vision-language model (VLM) with a custom-built state engine to facilitate dynamic collaboration. Evaluations of frontier generalist embodied agents, including GPT-6 Astra, Gemini 4 Argon, Claude Opus 5.5, and Claude Fable 5.2, as well as vision-language-action (VLA) models, show that, on average, human-robot teams perform worse than humans working alone in both simulation and the real world. These robot failures do not arise from a single capability bottleneck but rather from the compounding effects of imprecise manipulation, insufficient planning, and high inference latency, which collectively obstruct shared workspaces and require human recovery. Our metrics capture episode completion, team efficiency, human burden, human delayed time, robot contribution, and robot response, providing a comprehensive assessment of collaborative performance.

## 笔记（人工维护，生成器不碰）

1. 
