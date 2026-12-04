# DriveEL: Learning to Drive from Experience

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.01252`
- **前沿分**：62.7 ｜ **relevance**：63.8
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-01 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.01252) ｜ [PDF](https://arxiv.org/pdf/2612.01252)

## 摘要

Autonomous driving is commonly optimized with human-provided supervision, from expert demonstrations in behavior cloning to manually designed rewards in reinforcement learning. Experience learning offers a new paradigm in which agents extract reusable knowledge from their own behaviors and outcomes to improve their policies. Motivated by this paradigm, we introduce DriveEL, the first experience learning framework for autonomous driving. DriveEL extracts reusable driving principles from on-policy trajectories through an LLM-based experience extraction pipeline that analyzes driving scenes, behaviors, and evaluation feedback. To effectively leverage these experiences, we propose a two-stage training strategy that establishes experience utilization and progressively internalizes its advantages. In Stage 1, we use experience-guided SFT to establish the policy's ability to leverage extracted experiences for improved planning. In Stage 2, experience internalization employs on-policy context distillation to transfer the experience-guided advantage to the experience-free policy through distributional supervision on student-generated trajectories. We iteratively alternate experience-guided SFT and experience internalization within Stage 2 to establish and internalize new experience advantages. This iterative process enables progressive policy improvement through repeated experience utilization and internalization. Extensive experiments on Senna-2, NAVSIM v2, and HUGSIM demonstrate superior planning performance across diverse evaluation settings.

## 笔记（人工维护，生成器不碰）

1. 
