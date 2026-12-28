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

共 1022 篇 ｜ 前沿分中位 23.9 ｜ 最高 74.3

## 近期条目（按前沿分，前 24）

- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 74.3 ｜ 2026-12-24
- [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](https://arxiv.org/abs/2612.40796) — `arxiv:2612.40796` ｜ frontier 73.9 ｜ 2026-12-24
- [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](https://arxiv.org/abs/2612.40291) — `arxiv:2612.40291` ｜ frontier 69.3 ｜ 2026-12-24
- [Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving](https://arxiv.org/abs/2612.40282) — `arxiv:2612.40282` ｜ frontier 68.6 ｜ 2026-12-24
- [Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation](https://arxiv.org/abs/2612.38396) — `arxiv:2612.38396` ｜ frontier 66.1 ｜ 2026-12-23
- [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](https://arxiv.org/abs/2612.41273) — `arxiv:2612.41273` ｜ frontier 65.8 ｜ 2026-12-24
- [Applications of world models in autonomous driving](https://arxiv.org/abs/2612.40879) — `arxiv:2612.40879` ｜ frontier 65.2 ｜ 2026-12-24
- [SeamPrune: One Visual-Token Pruner for Any Driving VLA](https://arxiv.org/abs/2612.25979) — `arxiv:2612.25979` ｜ frontier 64.4 ｜ 2026-12-16
- [Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation](https://arxiv.org/abs/2612.36909) — `arxiv:2612.36909` ｜ frontier 64.2 ｜ 2026-12-22
- [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](https://arxiv.org/abs/2612.29704) — `arxiv:2612.29704` ｜ frontier 63.5 ｜ 2026-12-17
- [End-to-End Driving via Decoupled Camera-LiDAR World Modeling](https://arxiv.org/abs/2612.28093) — `arxiv:2612.28093` ｜ frontier 62.4 ｜ 2026-12-17
- [GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving](https://arxiv.org/abs/2612.38685) — `arxiv:2612.38685` ｜ frontier 62.1 ｜ 2026-12-23
- [ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving](https://arxiv.org/abs/2612.38559) — `arxiv:2612.38559` ｜ frontier 62.0 ｜ 2026-12-23
- [FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction](https://arxiv.org/abs/2612.41130) — `arxiv:2612.41130` ｜ frontier 61.3 ｜ 2026-12-24
- [GeoAuto: Output-Level Geometry Supervision for Driving VLAs](https://arxiv.org/abs/2612.15210) — `arxiv:2612.15210` ｜ frontier 60.7 ｜ 2026-12-09
- [One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction](https://arxiv.org/abs/2612.41456) — `arxiv:2612.41456` ｜ frontier 60.6 ｜ 2026-12-28 ｜ ▲60
- [VoxWM: A Self-Evolving Voxel World Model](https://arxiv.org/abs/2612.37697) — `arxiv:2612.37697` ｜ frontier 60.5 ｜ 2026-12-22
- [Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models](https://arxiv.org/abs/2612.36025) — `arxiv:2612.36025` ｜ frontier 58.5 ｜ 2026-12-21
- [AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving](https://arxiv.org/abs/2612.38555) — `arxiv:2612.38555` ｜ frontier 57.6 ｜ 2026-12-23
- [RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception](https://arxiv.org/abs/2612.38470) — `arxiv:2612.38470` ｜ frontier 57.5 ｜ 2026-12-23
- [UniPLM: Unified Physical Language Model for Autonomous Driving](https://arxiv.org/abs/2612.28074) — `arxiv:2612.28074` ｜ frontier 57.4 ｜ 2026-12-17
- [Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF](https://arxiv.org/abs/2612.31971) — `arxiv:2612.31971` ｜ frontier 57.3 ｜ 2026-12-19
- [STaR: Learning Radar Semantic Occupancy with Spatially Grounded Temporal Aggregation](https://arxiv.org/abs/2612.27906) — `arxiv:2612.27906` ｜ frontier 57.3 ｜ 2026-12-17
- [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](https://arxiv.org/abs/2612.31680) — `arxiv:2612.31680` ｜ frontier 56.7 ｜ 2026-12-18

<!-- aurora:end -->
