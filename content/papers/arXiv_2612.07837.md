# Beyond Pixels: Grounding Video World Models with State-Centric Information

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.07837`
- **前沿分**：60.8 ｜ **relevance**：48.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-04 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.07837) ｜ [PDF](https://arxiv.org/pdf/2612.07837)

## 摘要

Video world models are trained to predict future video frames from a stream of input actions, with the hope of unlocking fast, interactive and physics-accurate simulation environments from video data only. Many state-of-the-art world models rely on off-the-shelf VAE encoders of text-to-video generative models, thus inheriting from their ad-hoc latent space, which is also hard to interpret or control, and is not built with the task of world modeling in mind. In contrast, in settings where hard-coded physics simulations are standard (e.g., autonomous driving or robotics), world models often rely on explicit 3D, sensor information or dedicated logic engines. In this work, we study how explicit state information can be used alongside video data to unlock new properties of video world models: We first show that a modular training recipe enables improved efficiency. We also exploit the structure of the state space to infuse LLM priors during training as a form of data augmentation to correct policy bias or introduce novel actions. Second, we propose a dual-stream model where states and frames are noised separately, such that the model can also train on unpaired data: With only 10% of the clips paired and the rest video-only, it comes within 0.4 gFID of the fully paired model with the same state error. We show that modeling both the states and video streams jointly also induces a natural measure of uncertainty of the full world state, which may only be partially observable in the video. Finally, we design state-based metrics for the Rocket Science dataset to evaluate the world model's in-game physics understanding, and confirm our main findings on a second game, ViZDoom.

## 笔记（人工维护，生成器不碰）

1. 
