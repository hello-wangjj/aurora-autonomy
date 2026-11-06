# 端到端 / VLA 自动驾驶

> 端到端驾驶、视觉-语言-动作模型、世界模型与驾驶策略。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 526 篇 ｜ 前沿分中位 25.3 ｜ 最高 80.9

## 近期条目（按前沿分，前 24）

- [Scene-Adaptive Readout and Decoding in Diffusion Driving VLAs](https://arxiv.org/abs/2611.02076) — `arxiv:2611.02076` ｜ frontier 80.9 ｜ 2026-11-01
- [FreeOcc: Decoupling Ego-Motion for Efficient 4D Occupancy Forecasting via Continuous Flow Matching](https://arxiv.org/abs/2611.08128) — `arxiv:2611.08128` ｜ frontier 80.1 ｜ 2026-11-05
- [INTERACT: Learning Interaction-Aware World Dynamics from Driving Videos for Autonomous Driving](https://arxiv.org/abs/2611.02526) — `arxiv:2611.02526` ｜ frontier 77.9 ｜ 2026-11-02
- [Reinforcing End-to-End Autonomous Driving Safety via Negative-Aware Planning in a Unified World-Action Model](https://arxiv.org/abs/2611.08111) — `arxiv:2611.08111` ｜ frontier 75.1 ｜ 2026-11-05
- [Future Representation Distillation for Imagination-free World Action Models](https://arxiv.org/abs/2611.04527) — `arxiv:2611.04527` ｜ frontier 72.8 ｜ 2026-11-06 ｜ ▲4
- [WAM-Sim0.1: World Anchored Memory Meets Online RL for Consistent and Realistic Driving Simulation](https://arxiv.org/abs/2611.07939) — `arxiv:2611.07939` ｜ frontier 70.4 ｜ 2026-11-05
- [GuidedWAM: Training-Free Energy Guidance for World Action Models in Autonomous Driving](https://arxiv.org/abs/2611.07912) — `arxiv:2611.07912` ｜ frontier 70.4 ｜ 2026-11-05
- [Concertina: Embodying Manipulation and Cognition in One Diffusion Vision-Language Model](https://arxiv.org/abs/2611.07513) — `arxiv:2611.07513` ｜ frontier 69.6 ｜ 2026-11-05
- [UFMF: Radar-Guided Kinematic Priors for Real-Time 4D Occupancy Forecasting](https://arxiv.org/abs/2610.40947) — `arxiv:2610.40947` ｜ frontier 69.4 ｜ 2026-10-29
- [Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs](https://arxiv.org/abs/2611.05249) — `arxiv:2611.05249` ｜ frontier 68.7 ｜ 2026-11-03
- [Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving](https://arxiv.org/abs/2611.05072) — `arxiv:2611.05072` ｜ frontier 68.5 ｜ 2026-11-03
- [Aero-VPA: Few-Step Flow-Matching Control over Non-Reconstructive JEPA Latents for Agile Flight on Edge Hardware](https://arxiv.org/abs/2611.04392) — `arxiv:2611.04392` ｜ frontier 67.3 ｜ 2026-11-03
- [MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic](https://arxiv.org/abs/2611.06007) — `arxiv:2611.06007` ｜ frontier 66.6 ｜ 2026-11-04
- [Learning Robotic World Models with Semantic and Visual Feedback](https://arxiv.org/abs/2611.07850) — `arxiv:2611.07850` ｜ frontier 65.2 ｜ 2026-11-05
- [Let LiDAR Decide Where to Look: Geometry-Measured Token Selection for Efficient Sparse Latent World Models](https://arxiv.org/abs/2610.40935) — `arxiv:2610.40935` ｜ frontier 65.0 ｜ 2026-10-29
- [How Much Should a VLA Trust Its Reasoning? Step-Level Guidance as a Measured Action-Value Function](https://arxiv.org/abs/2610.40002) — `arxiv:2610.40002` ｜ frontier 64.4 ｜ 2026-10-29
- [Random Is Almost Enough? Stable and Low-Cost Benchmark Compression via BestRand](https://arxiv.org/abs/2611.00883) — `arxiv:2611.00883` ｜ frontier 64.3 ｜ 2026-11-06 ｜ ▲35
- [GatedVLA with Camera-Based Emergency Braking: AlpaSim E2E Closed Loop Challenge Technical Report](https://arxiv.org/abs/2611.01663) — `arxiv:2611.01663` ｜ frontier 61.7 ｜ 2026-11-01
- [PlanContext: Benchmarking In-Context Driving Decision-Making](https://arxiv.org/abs/2611.03067) — `arxiv:2611.03067` ｜ frontier 60.7 ｜ 2026-11-02
- [DriftingPlanner: Drifting Generative Models for One-Step Trajectory Planning in End-to-End Autonomous Driving](https://arxiv.org/abs/2611.01283) — `arxiv:2611.01283` ｜ frontier 60.6 ｜ 2026-10-31
- [HeLM: Hierarchical Explicit Language Memory for Non-Markovian Manipulation](https://arxiv.org/abs/2611.02660) — `arxiv:2611.02660` ｜ frontier 60.4 ｜ 2026-11-06 ｜ ▲6
- [SLA: Scaling Spatial-Language-Action Model via Continual Pre-training](https://arxiv.org/abs/2611.08373) — `arxiv:2611.08373` ｜ frontier 60.4 ｜ 2026-11-06 ｜ ▲22
- [Scaling Action-Free Video Latent Prediction for Transferable Representations in End-to-End Autonomous Driving](https://arxiv.org/abs/2611.02853) — `arxiv:2611.02853` ｜ frontier 60.4 ｜ 2026-11-02
- [From Pixels to Actions - Towards Native Vision-Language-Action Policies](https://arxiv.org/abs/2611.06918) — `arxiv:2611.06918` ｜ frontier 59.7 ｜ 2026-11-04

<!-- aurora:end -->
