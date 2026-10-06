# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 112 篇 ｜ 前沿分中位 33.9 ｜ 最高 75.4

## 近期条目（按前沿分，前 24）

- [Controllable and Photorealistic Pedestrian Risky Motion Generation for End-to-End Driving Safety Evaluation](https://arxiv.org/abs/2610.06171) — `arxiv:2610.06171` ｜ frontier 75.4 ｜ 2026-10-05
- [Radar2Plan: Benchmarking 4D Radar for End-to-End Open-Loop Ego-Trajectory Planning](https://arxiv.org/abs/2610.06121) — `arxiv:2610.06121` ｜ frontier 75.2 ｜ 2026-10-05
- [MapLightning: Online Vectorized HD Map Construction with 1D Map Tokens](https://arxiv.org/abs/2610.01905) — `arxiv:2610.01905` ｜ frontier 67.7 ｜ 2026-10-01
- [Building A Multi-Sensor Platform For Autonomous Driving Research: Challenges and Lessons Learned](https://arxiv.org/abs/2610.05604) — `arxiv:2610.05604` ｜ frontier 64.8 ｜ 2026-10-04
- [RCVLA: 4D Radar-Grounded Semantic Reasoning and Trajectory Arbitration for Autonomous Driving](https://arxiv.org/abs/2609.32681) — `arxiv:2609.32681` ｜ frontier 64.8 ｜ 2026-09-26
- [SelectOccFlow: Selective Spatiotemporal Aggregation for 3D Occupancy and Scene Flow Prediction](https://arxiv.org/abs/2610.04356) — `arxiv:2610.04356` ｜ frontier 63.2 ｜ 2026-10-03
- [Autoware in Construction: Gap Analysis and LiDAR Perception Toward Off-Road Autonomous Driving](https://arxiv.org/abs/2610.04187) — `arxiv:2610.04187` ｜ frontier 62.9 ｜ 2026-10-03
- [ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model](https://arxiv.org/abs/2609.26299) — `arxiv:2609.26299` ｜ frontier 62.2 ｜ 2026-09-22
- [V2X-WAM: A Cooperative World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2609.37098) — `arxiv:2609.37098` ｜ frontier 61.9 ｜ 2026-09-29
- [Difference Feature Map Distillation: Transferring Inter-Sample Relational Knowledge Towards Efficient Transformer-Based Tracking](https://arxiv.org/abs/2610.05707) — `arxiv:2610.05707` ｜ frontier 59.7 ｜ 2026-10-05
- [From Fragments to Global Maps: Learning Vectorized Map Aggregation with Large Language Models](https://arxiv.org/abs/2610.02513) — `arxiv:2610.02513` ｜ frontier 59.6 ｜ 2026-10-01
- [Autonomous Receptor Tuning via Integral Feedback for Adaptive Molecular Communication Receivers](https://arxiv.org/abs/2610.05628) — `arxiv:2610.05628` ｜ frontier 59.2 ｜ 2026-10-04
- [PhysWAM: Physically Consistent World Action Model for Autonomous Driving](https://arxiv.org/abs/2609.37970) — `arxiv:2609.37970` ｜ frontier 58.3 ｜ 2026-09-29
- [PointWAM: 3D World Action Modeling for Dexterous Robotic Manipulation](https://arxiv.org/abs/2610.02840) — `arxiv:2610.02840` ｜ frontier 57.8 ｜ 2026-10-05 ｜ ▲29
- [NIDAR: NIR-Guided Intrinsic Decomposition for Scalable Scene-Agnostic LiDAR Intensity Reconstruction](https://arxiv.org/abs/2609.36878) — `arxiv:2609.36878` ｜ frontier 57.4 ｜ 2026-09-29
- [Reflection-Robust 6DoF Object Tracking with Light Fields](https://arxiv.org/abs/2610.04883) — `arxiv:2610.04883` ｜ frontier 56.9 ｜ 2026-10-04
- [A Survey on End-to-End Autonomous Driving Training from the Perspectives of Data, Strategy, and Platform](https://arxiv.org/abs/2610.00926) — `arxiv:2610.00926` ｜ frontier 56.8 ｜ 2026-10-01
- [Lang3DSeg: Annotation-Free Open-Vocabulary 3D Segmentation with Point Transformers](https://arxiv.org/abs/2610.00855) — `arxiv:2610.00855` ｜ frontier 56.6 ｜ 2026-10-01
- [Probability-Based Collision Risk Evaluation of Trajectories for Optimal Control Problems with Moving Obstacles](https://arxiv.org/abs/2609.38534) — `arxiv:2609.38534` ｜ frontier 54.3 ｜ 2026-09-29
- [CamAgent: An LLM-Agent Framework for Multi-Species Camera-Trap Workflows](https://arxiv.org/abs/2609.39112) — `arxiv:2609.39112` ｜ frontier 54.1 ｜ 2026-09-30
- [GA-EIRFS: A Geometry-Augmented Repeat-Factor Sampling Method for Long-Tailed LiDAR 3D Object Detection](https://arxiv.org/abs/2609.38116) — `arxiv:2609.38116` ｜ frontier 53.4 ｜ 2026-09-29
- [DyRAD: Radar Novel View Synthesis for Dynamic Driving Scenes](https://arxiv.org/abs/2609.39841) — `arxiv:2609.39841` ｜ frontier 51.2 ｜ 2026-09-30 ｜ ▲12
- [Planning-Aligned Pretraining of BEV Representations with Sparse Action-Conditioned Targets for End-to-End Autonomous Driving](https://arxiv.org/abs/2609.22868) — `arxiv:2609.22868` ｜ frontier 49.4 ｜ 2026-09-19
- [Driving on Registers, Reasoning on Risk: Risk-Aware Occupancy for Register-Based End-to-End Autonomous Driving](https://arxiv.org/abs/2609.21486) — `arxiv:2609.21486` ｜ frontier 48.2 ｜ 2026-09-18

<!-- aurora:end -->
