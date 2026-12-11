# DriveMoT: A Mixture of Transformers with Plug-in Visual Experts for Driving World Action Modeling

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.12541`
- **前沿分**：66.2 ｜ **relevance**：64.9
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-08 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.12541) ｜ [PDF](https://arxiv.org/pdf/2612.12541)

## 摘要

Despite the promising results of world action models (WAMs) for planning in autonomous driving, their training objectives mainly target the generated video and trajectories. The semantic and geometric content of their intermediate features, which is crucial for planning, typically receives no direct supervision. We introduce DriveMoT, a unified framework that efficiently incorporates additional visual supervision into planning-oriented WAMs. Its mixture-of-transformers (MoT) backbone jointly denoises future video latents and ego trajectories. A plug-in visual expert explicitly supervises the future representations used for planning with the outputs of a frozen teacher, either DINOv3 features or metric depth. Because the backbone never reads the visual expert, such an expert is needed only during training. It can be omitted at inference without introducing any planning latency. Under matched NAVSIM-only training conditions, both instantiations improve planning on NAVSIM and NAVSIM-v2. On navhard, DriveMoT-DINO reaches 41.0 EPDMS, 7.6% above the strongest compared driving WAM. Scaling to 1,000 additional hours of driving videos without human annotations or trajectory supervision further raises this score by 7.1% to 43.9. Further evaluations demonstrate zero-shot planning on nuScenes and in closed-loop HUGSIM driving, as well as robust planning under visual corruptions.

## 笔记（人工维护，生成器不碰）

1. 
