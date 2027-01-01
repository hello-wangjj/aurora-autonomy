# 数据集 / 仿真 / 评测

> 数据集、仿真引擎、闭环评测与基准榜单。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

**技术脉络**：数据集/仿真从 CARLA、nuScenes、Waymo Open、DriveLM 等公共底座出发，经历了「真实日志 → 开环/闭环评测 → 伪闭环基准（NAVSIM V2）→ 生成式神经仿真（GoForward/FORA、UniDriveDreamer2、LidarCity）→ 面向闭环训练的场景生成（SkipDreaming、AutoSandbox）」的演化。

**值得追的原因**：2026 年底这条线的焦点是「评测可信度 + 生成仿真能否改进策略」：本周高分条目集中在反事实交通世界、世界模型应用、自演化 agentic 验证与几何监督；经典种子已补齐 CARLA/nuScenes/Waymo Open/DriveLM 等基线，能帮助判断新 benchmark 到底新增了什么。

**个人判断（2026-12-28）**：先读经典数据集与评测协议，再看新生成式仿真；对任何开环指标保持警惕——首篇精读的 PAIR 在 nuScenes 有场景依赖增益，但在 NAVSIM V2 总分反而下降，说明跨域与伪闭环协议差异足以改变结论。

<!-- aurora:begin -->

## 主题脉象

共 1083 篇 ｜ 前沿分中位 23.7 ｜ 最高 83.9

## 近期条目（按前沿分，前 24）

- [PolarFlow: World-Guided Reinforcement Learning via Attraction and Repulsion for One-Step Driving Policies](https://arxiv.org/abs/2612.50734) — `arxiv:2612.50734` ｜ frontier 83.9 ｜ 2026-12-31
- [OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving](https://arxiv.org/abs/2612.46525) — `arxiv:2612.46525` ｜ frontier 81.8 ｜ 2026-12-29
- [Towards Generalizable and Explainable End-to-End Sensor Self-Calibration for Safer Vehicle Perception](https://arxiv.org/abs/2612.49116) — `arxiv:2612.49116` ｜ frontier 81.5 ｜ 2026-12-30
- [SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving](https://arxiv.org/abs/2612.46121) — `arxiv:2612.46121` ｜ frontier 81.1 ｜ 2026-12-29
- [PHAME: Polar Hierarchical Adaptive Multi-task Encoder for Joint 3D Detection and Occupancy Prediction](https://arxiv.org/abs/2612.50817) — `arxiv:2612.50817` ｜ frontier 79.7 ｜ 2026-12-31
- [ESD: Beyond Data and Model Scaling for Embodied Self-Driving](https://arxiv.org/abs/2612.48132) — `arxiv:2612.48132` ｜ frontier 75.9 ｜ 2026-12-30
- [Rethinking 4D Occupancy Forecasting as Structured Scene Evolution](https://arxiv.org/abs/2612.47956) — `arxiv:2612.47956` ｜ frontier 75.6 ｜ 2026-12-30
- [LaGym: Optimizing Autonomous Driving through Closed-Loop Interaction with Latent World Models](https://arxiv.org/abs/2612.48061) — `arxiv:2612.48061` ｜ frontier 75.2 ｜ 2026-12-30
- [CodeDrive: An Agentic Code World Model for Autonomous Driving](https://arxiv.org/abs/2612.48247) — `arxiv:2612.48247` ｜ frontier 71.1 ｜ 2026-12-30
- [StreetWorld: A Photorealistic Closed-Loop Simulator for Benchmarking Autonomous Driving](https://arxiv.org/abs/2612.47804) — `arxiv:2612.47804` ｜ frontier 70.9 ｜ 2026-12-30
- [STGSD: Street Gaussians with DIFIX for High-Quality Novel View Synthesis](https://arxiv.org/abs/2612.50024) — `arxiv:2612.50024` ｜ frontier 69.7 ｜ 2026-12-31
- [MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving](https://arxiv.org/abs/2612.43201) — `arxiv:2612.43201` ｜ frontier 69.7 ｜ 2026-12-23
- [Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving](https://arxiv.org/abs/2612.49912) — `arxiv:2612.49912` ｜ frontier 69.5 ｜ 2026-12-31
- [Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.46016) — `arxiv:2612.46016` ｜ frontier 68.0 ｜ 2026-12-29
- [GraphWorld: Motion-Attributed Relational Graphs for 4D Occupancy Forecasting](https://arxiv.org/abs/2612.48192) — `arxiv:2612.48192` ｜ frontier 66.6 ｜ 2026-12-30
- [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/abs/2612.43249) — `arxiv:2612.43249` ｜ frontier 66.4 ｜ 2026-12-27
- [RVWNet: Range-View Wavelet Networks for LiDAR Semantic Segmentation](https://arxiv.org/abs/2612.47798) — `arxiv:2612.47798` ｜ frontier 65.9 ｜ 2026-12-30
- [ST-JEPA: JEPA-Enhanced Temporal Scene-Trajectory Representation Learning for End-to-End Autonomous Driving](https://arxiv.org/abs/2612.45081) — `arxiv:2612.45081` ｜ frontier 65.5 ｜ 2026-12-28
- [RePairDrive: Contrastive Supervision from Generator Failures for Safer Trajectory Proposals in End-to-End Driving](https://arxiv.org/abs/2612.44827) — `arxiv:2612.44827` ｜ frontier 65.1 ｜ 2026-12-28
- [DriveOPD: Multi-Teacher On-Policy Distillation for Closed-Loop Autonomous Driving](https://arxiv.org/abs/2612.49845) — `arxiv:2612.49845` ｜ frontier 65.0 ｜ 2026-12-31
- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 64.0 ｜ 2026-12-24
- [DriveSys$^2$: How General-Purpose Agents Share Control with Driving Models](https://arxiv.org/abs/2612.46665) — `arxiv:2612.46665` ｜ frontier 63.9 ｜ 2026-12-29
- [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](https://arxiv.org/abs/2612.40796) — `arxiv:2612.40796` ｜ frontier 63.5 ｜ 2026-12-24
- [AlterVLA: A Vision-Language-Action Model with Latent Temporal Change Prediction for Autonomous Driving](https://arxiv.org/abs/2612.46243) — `arxiv:2612.46243` ｜ frontier 63.2 ｜ 2026-12-29

<!-- aurora:end -->
