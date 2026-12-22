# PARIS: A Physical Agent-in-the-Loop Recursive Improvement System for High-Precision Robotic Manipulation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34830`
- **前沿分**：70.1 ｜ **relevance**：51.0
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34830) ｜ [PDF](https://arxiv.org/pdf/2612.34830)

## 摘要

Pretrained vision-language-action (VLA) policies handle routine manipulation, while precision-critical stages often require corrective experience. We introduce PARIS, a physical agent-in-the-loop recursive improvement system that connects on-demand teaching to teacher-free deployment. A phase classifier trained on human warmup annotations switches between the VLA and a lightweight RL Token (RLT) policy during online training and deployment. A separate request head asks for help at difficult RLT states only during the critical stages of online training. A multimodal teacher agent observes the scene, examines policy proposals, and executes short corrections with physical feedback. An execution-aligned interface records the actions that actually ran across takeovers and handbacks. These interactions update the RLT policy and the experience stored in task memory, while VLA and teacher weights remain frozen. To handle corrections of varying quality, we reuse the existing critic to estimate teacher-agent advantage and adjust strictly positive teacher-action behavioral cloning weights, while retaining VLA support regularization on autonomous actions. Deployment retains VLA, RLT and the phase classifier, with no teacher calls or teacher-token costs. Full PARIS achieves 247/250 teacher-disabled successes from full-task initial states across four physical task families and simulated peg insertion, averaging 98.8% versus 76.8% for geometric support behavior regularization (GSBR) without corrections and 73.2% for the task-finetuned base policy.

## 笔记（人工维护，生成器不碰）

1. 
