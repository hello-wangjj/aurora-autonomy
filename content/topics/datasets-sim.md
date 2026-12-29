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

共 1047 篇 ｜ 前沿分中位 23.9 ｜ 最高 76.5

## 近期条目（按前沿分，前 24）

- [MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving](https://arxiv.org/abs/2612.43201) — `arxiv:2612.43201` ｜ frontier 76.5 ｜ 2026-12-23
- [ST-JEPA: JEPA-Enhanced Temporal Scene-Trajectory Representation Learning for End-to-End Autonomous Driving](https://arxiv.org/abs/2612.45081) — `arxiv:2612.45081` ｜ frontier 75.3 ｜ 2026-12-28
- [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/abs/2612.43249) — `arxiv:2612.43249` ｜ frontier 75.3 ｜ 2026-12-27
- [RePairDrive: Contrastive Supervision from Generator Failures for Safer Trajectory Proposals in End-to-End Driving](https://arxiv.org/abs/2612.44827) — `arxiv:2612.44827` ｜ frontier 74.9 ｜ 2026-12-28
- [Narua-0: An Agentic-Native Model for Embodied Navigation](https://arxiv.org/abs/2612.42510) — `arxiv:2612.42510` ｜ frontier 71.3 ｜ 2026-12-26
- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 71.3 ｜ 2026-12-24
- [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](https://arxiv.org/abs/2612.40796) — `arxiv:2612.40796` ｜ frontier 70.9 ｜ 2026-12-24
- [GeoAct: Queryable Geometric Representations for Autonomous Driving](https://arxiv.org/abs/2612.44652) — `arxiv:2612.44652` ｜ frontier 70.8 ｜ 2026-12-28
- [From Completions to Concurrency: Rethinking Host I/O for High-Bandwidth Flash](https://arxiv.org/abs/2612.44770) — `arxiv:2612.44770` ｜ frontier 70.4 ｜ 2026-12-28
- [VeroDepth: From Feature Fusion to Multi-Scale Belief Verification for Radar-Camera Depth Estimation](https://arxiv.org/abs/2612.45033) — `arxiv:2612.45033` ｜ frontier 66.5 ｜ 2026-12-28
- [Learning to Drive from the Future, Planning Trajectories in One Forward Pass](https://arxiv.org/abs/2612.45006) — `arxiv:2612.45006` ｜ frontier 66.4 ｜ 2026-12-28
- [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](https://arxiv.org/abs/2612.40291) — `arxiv:2612.40291` ｜ frontier 66.3 ｜ 2026-12-24
- [Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving](https://arxiv.org/abs/2612.40282) — `arxiv:2612.40282` ｜ frontier 65.7 ｜ 2026-12-24
- [CoMO4D: Temporally Consistent Multi-Object 4D Generation from a Single Monocular Video](https://arxiv.org/abs/2612.41988) — `arxiv:2612.41988` ｜ frontier 64.7 ｜ 2026-12-25
- [Chronicle: A Unified Data, Post-Training, and Evaluation Framework for Real-Time Dual-Brain Voice Agents](https://arxiv.org/abs/2612.41890) — `arxiv:2612.41890` ｜ frontier 64.3 ｜ 2026-12-29 ｜ ▲7
- [Scenario-Driven Post-Training of End-to-End Autonomous Driving Models via Dual-Source Trajectory Distillation](https://arxiv.org/abs/2612.42813) — `arxiv:2612.42813` ｜ frontier 63.9 ｜ 2026-12-26
- [SHARC-Drive: Hardware-Aware Simulation for Real-Time Autonomous Driving](https://arxiv.org/abs/2612.41626) — `arxiv:2612.41626` ｜ frontier 63.7 ｜ 2026-12-25
- [DrivENVS: Generative Novel View Synthesis from Monocular Driving Videos](https://arxiv.org/abs/2612.41578) — `arxiv:2612.41578` ｜ frontier 63.5 ｜ 2026-12-24
- [Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation](https://arxiv.org/abs/2612.38396) — `arxiv:2612.38396` ｜ frontier 63.3 ｜ 2026-12-23
- [The Laboratory as a World Model: An Agentic Physical AI Platform for Science](https://arxiv.org/abs/2612.43759) — `arxiv:2612.43759` ｜ frontier 63.0 ｜ 2026-12-24
- [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](https://arxiv.org/abs/2612.41273) — `arxiv:2612.41273` ｜ frontier 62.8 ｜ 2026-12-24
- [SeamPrune: One Visual-Token Pruner for Any Driving VLA](https://arxiv.org/abs/2612.25979) — `arxiv:2612.25979` ｜ frontier 62.7 ｜ 2026-12-16
- [Applications of world models in autonomous driving](https://arxiv.org/abs/2612.40879) — `arxiv:2612.40879` ｜ frontier 62.2 ｜ 2026-12-24
- [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](https://arxiv.org/abs/2612.29704) — `arxiv:2612.29704` ｜ frontier 61.6 ｜ 2026-12-17

<!-- aurora:end -->
