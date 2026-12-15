# Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.17955`
- **前沿分**：62.7 ｜ **relevance**：78.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-11 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.17955) ｜ [PDF](https://arxiv.org/pdf/2612.17955)

## 摘要

End-to-end driving policies trained on fixed demonstrations suffer from closed-loop distribution shift, where small errors can lead to unseen safety-critical states. Expert takeover data offer targeted corrections for these failures without unsafe trial and error. However, effectively exploiting these data remains challenging: methods based on preference learning lack active exploration, and pipelines that sequentially apply supervised fine-tuning (SFT) and reinforcement learning (RL) are costly and sensitive to SFT initialization. We therefore propose \textbf{Takeover-Driven Supervised-Reinforcement Fine-Tuning (TD-SRFT)}, an efficient single-stage post-training framework that leverages expert takeover data. A takeover-triggered collector captures diverse policy-conditioned failures, while expert-anchored SFT stabilizes learning and pseudo-simulation-based RL explores alternative actions. TD-SRFT further introduces \textbf{Competence-Aware Optimization and Data Adaptation (CODA)} to suppress uninformative RL updates and prioritize underperforming semantic scenarios during single-stage post-training. By coupling a sample-level RL gate with scenario-level adaptive sampling, CODA dynamically balances imitation and exploration as policy competence evolves. Repeated collection and post-training form an iterative curriculum over the policy's remaining failures. On Bench2Drive, TD-SRFT consistently improves both the VLA policy SimLingo and the vision-action (VA) policy TFv5, with the post-trained SimLingo achieving state-of-the-art performance among VLA driving methods. Additional evaluation on Longest6 v2 shows clear gains, while ablations and multi-round experiments validate the framework's efficiency and the benefits of iterative learning.

## 笔记（人工维护，生成器不碰）

1. 
