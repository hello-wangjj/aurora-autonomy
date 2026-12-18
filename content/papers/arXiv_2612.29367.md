# DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.29367`
- **前沿分**：71.5 ｜ **relevance**：81.5
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-17 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.29367) ｜ [PDF](https://arxiv.org/pdf/2612.29367)

## 摘要

World models offer a scalable way to generate autonomous driving scenarios for policy training and evaluation. However, current world models are predominantly trained on safe driving clips and are therefore biased towards generating nominally safe future rollouts, even when the observed driving history indicates unsafe behavior in safety-critical scenarios. To address this, we present DangerWorld, a controllable safety-critical world model that can generate safe and unsafe driving futures conditioned on visual history, ego meta-action, and a desired safety label. Specifically, we first adapt a pretrained world model to a limited collection of real unsafe videos and use it to generate hazardous continuations from nominal driving histories, expanding the available safety-critical training data. We then combine the simulated unsafe videos with real safe videos to train the final model for controllable generation of safe and unsafe futures. Beyond simulating hazardous scenarios, DangerWorld provides a framework for evaluating and improving the safety of driving policies. Using our generated safety-critical driving videos, we curate an open-loop safety benchmark for evaluating the safety of driving policies, and derive a safety-critical training set with ego vehicle's recovery trajectories for policy fine-tuning. Comprehensive experiments demonstrate that fine-tuning on our curated safety-critical data substantially improves the safety of existing driving policies across both open-loop and closed-loop evaluation benchmarks, including a nearly 80% reduction in unsafe driving behaviors. Our project website is available at https://zsh2000.github.io/dangerworld/.

## 笔记（人工维护，生成器不碰）

1. 
