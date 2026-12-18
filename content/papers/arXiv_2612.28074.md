# UniPLM: Unified Physical Language Model for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28074`
- **前沿分**：82.9 ｜ **relevance**：84.9
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-17 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.28074) ｜ [PDF](https://arxiv.org/pdf/2612.28074)

## 摘要

Recent advancements in Vision-Language Models (VLMs) and Generative World Models have catalyzed a paradigm shift in end-to-end autonomous driving. However, integrating these technologies is hindered by two limitations: the inherent lack of physical grounding in generalist VLMs, and the severe inference latency of sequential architectures. To bridge these gaps, we propose UniPLM, a unified framework that jointly integrates future scene generation, trajectory planning, and scene reasoning within a lightweight VLM backbone. To guarantee feasible planning and consistent high-fidelity generation, we introduce a Dual-Phase Spatiotemporal Fidelity Refinement strategy to enhance future frame generation quality. Concurrently, a World Prior Injection mechanism aggregates scene dynamics and injects them as direct priors into the Action Model, and a Physical Quantity Encoder projects ego-status and trajectory constraints into the VLM, grounding both generation and planning in physical realities. Extensive experiments demonstrate that, among reinforcement-learning-free methods, our compact 1B-parameter model establishes state-of-the-art performance, achieving an 89.7 PDM Score for closed-loop planning on the challenging NAVSIM benchmark, and an FID of 6.1 for future frame generation on the NVIDIA PhysicalAI dataset. Additionally, task-specific modules design avoids catastrophic forgetting, preserving the robust scene reasoning capabilities of the foundation model.

## 笔记（人工维护，生成器不碰）

1. 
