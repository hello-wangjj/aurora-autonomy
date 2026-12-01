# InterScenes: A Multimodal Interaction-Evolution Dataset for VLA Evaluation and Safety Validation in Automated Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.38619`
- **前沿分**：75.6 ｜ **relevance**：82.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-11-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.38619) ｜ [PDF](https://arxiv.org/pdf/2611.38619)

## 摘要

Understanding and responding to dynamic interactions is fundamental to automated driving systems (ADSs), particularly end-to-end and vision-language-action (VLA) models. However, many existing interaction-oriented datasets primarily support short-horizon motion forecasting and rarely characterize the temporal evolution of traffic interactions, including conflict formation, risk escalation, and eventual resolution. Moreover, these datasets are often trajectory-centric and lack synchronized onboard multimodal observations and physically grounded descriptions of interaction evolution, limiting their utility for VLA evaluation and safety validation. We introduce InterScenes, a real-world multimodal interaction-evolution dataset for VLA evaluation and safety validation. InterScenes represents traffic interactions as temporal processes and provides synchronized multi-view images, LiDAR point clouds, ego and surrounding-agent trajectories, and physically grounded interaction-evolution descriptions. We develop a trajectory-enhanced vision-language model annotation pipeline integrating visual observations with trajectory-derived physical cues to automatically generate these descriptions. The dataset contains 1,190 interaction episodes spanning diverse road environments, traffic participants, and interaction types, including interactive takeovers, with 24.2% of episodes exhibiting a minimum time-to-conflict-point difference below 3 s. Cross-dataset evaluation shows that InterScenes poses greater challenges to VLA-based trajectory planning, while physically grounded interaction-evolution descriptions improve the physical fidelity of semantic-guided scenario generation in simulation and support proving-ground deployment for ADS safety validation. Project page: https://autonomous-dataset.github.io/InterScenes-project-page/.

## 笔记（人工维护，生成器不碰）

1. 
