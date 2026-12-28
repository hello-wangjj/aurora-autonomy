# 端到端 / VLA 自动驾驶

> 端到端驾驶、视觉-语言-动作模型、世界模型与驾驶策略。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

**技术脉络**：这个方向大致走了三步——① 模块化/矢量化规划（CARLA、nuScenes 把问题立起来，VAD、UniAD 把感知-预测-规划塞进一个可端到端训练的框架）；② VLA 范式（DriveVLM、DriveLM、TransFuser/TCP 等把语言与动作接上，但显式文本 CoT 带来延迟与符号化信息损失）；③ 潜世界状态与潜 CoT（LaST-VLA、VADv2、GAIA-1、DriveDreamer 等用隐 token/世界模型做推理，PAIR 这类工作则进一步把自车状态与动态-几何交互显式化）。

**值得追的原因**：前沿已经从「能不能端到端开」转向「推理表示是否物理接地、是否可解释、是否安全」：本周高分条目集中在潜世界模型、交互建模、蒸馏/验证（SpecDrive、Driving-OPD、Self-Evolving Agentic Verification、PAIR）；经典种子层已收齐 UniAD/VAD/VADv2/TransFuser/TCP/DriveVLM/DriveLM/GAIA-1/DriveDreamer/RT-2/LaST-VLA 等基线，先读经典再看新文能避免被术语绕晕。

**个人判断（2026-12-28）**：短期最值得盯的是「潜表示 + 显式交互/约束」与「评测从开环转向闭环」两条线；读新文时优先看它相对经典基线的净收益与负面结果（例如首篇精读的 PAIR 在 nuScenes 只有小幅场景依赖增益、NAVSIM V2 总分反而下降），别被开环 ADE/FDE 的微小差异带走。

<!-- aurora:begin -->

## 主题脉象

共 1112 篇 ｜ 前沿分中位 22.1 ｜ 最高 72.5

## 近期条目（按前沿分，前 24）

- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 72.5 ｜ 2026-12-24
- [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](https://arxiv.org/abs/2612.40796) — `arxiv:2612.40796` ｜ frontier 72.1 ｜ 2026-12-24
- [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](https://arxiv.org/abs/2612.40291) — `arxiv:2612.40291` ｜ frontier 67.5 ｜ 2026-12-24
- [Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving](https://arxiv.org/abs/2612.40282) — `arxiv:2612.40282` ｜ frontier 66.9 ｜ 2026-12-24
- [Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation](https://arxiv.org/abs/2612.38396) — `arxiv:2612.38396` ｜ frontier 64.4 ｜ 2026-12-23
- [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](https://arxiv.org/abs/2612.41273) — `arxiv:2612.41273` ｜ frontier 64.0 ｜ 2026-12-24
- [Applications of world models in autonomous driving](https://arxiv.org/abs/2612.40879) — `arxiv:2612.40879` ｜ frontier 63.4 ｜ 2026-12-24
- [SeamPrune: One Visual-Token Pruner for Any Driving VLA](https://arxiv.org/abs/2612.25979) — `arxiv:2612.25979` ｜ frontier 63.4 ｜ 2026-12-16
- [Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation](https://arxiv.org/abs/2612.36909) — `arxiv:2612.36909` ｜ frontier 62.6 ｜ 2026-12-22
- [TRACER: Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models](https://arxiv.org/abs/2612.35525) — `arxiv:2612.35525` ｜ frontier 62.5 ｜ 2026-12-28 ｜ ▲2
- [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](https://arxiv.org/abs/2612.29704) — `arxiv:2612.29704` ｜ frontier 62.4 ｜ 2026-12-17
- [End-to-End Driving via Decoupled Camera-LiDAR World Modeling](https://arxiv.org/abs/2612.28093) — `arxiv:2612.28093` ｜ frontier 61.3 ｜ 2026-12-17
- [ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving](https://arxiv.org/abs/2612.38559) — `arxiv:2612.38559` ｜ frontier 60.3 ｜ 2026-12-23
- [GeoAuto: Output-Level Geometry Supervision for Driving VLAs](https://arxiv.org/abs/2612.15210) — `arxiv:2612.15210` ｜ frontier 60.0 ｜ 2026-12-09
- [VoxWM: A Self-Evolving Voxel World Model](https://arxiv.org/abs/2612.37697) — `arxiv:2612.37697` ｜ frontier 58.9 ｜ 2026-12-22
- [Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent](https://arxiv.org/abs/2612.37610) — `arxiv:2612.37610` ｜ frontier 58.6 ｜ 2026-12-28 ｜ ▲21
- [Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models](https://arxiv.org/abs/2612.36025) — `arxiv:2612.36025` ｜ frontier 57.0 ｜ 2026-12-21
- [UniPLM: Unified Physical Language Model for Autonomous Driving](https://arxiv.org/abs/2612.28074) — `arxiv:2612.28074` ｜ frontier 56.3 ｜ 2026-12-17
- [Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF](https://arxiv.org/abs/2612.31971) — `arxiv:2612.31971` ｜ frontier 56.1 ｜ 2026-12-19
- [AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving](https://arxiv.org/abs/2612.38555) — `arxiv:2612.38555` ｜ frontier 55.9 ｜ 2026-12-23
- [World2Code: Rethinking the Role of Video Diffusion in Code World Models](https://arxiv.org/abs/2612.41084) — `arxiv:2612.41084` ｜ frontier 55.4 ｜ 2026-12-25 ｜ ▲3
- [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](https://arxiv.org/abs/2612.31680) — `arxiv:2612.31680` ｜ frontier 55.4 ｜ 2026-12-18
- [Exo-UMI: An In-the-Wild Robot Teaching System with Exoskeleton Tracking and the Action-Conditioned Tactile Expert](https://arxiv.org/abs/2612.38187) — `arxiv:2612.38187` ｜ frontier 55.3 ｜ 2026-12-23
- [UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation](https://arxiv.org/abs/2612.20349) — `arxiv:2612.20349` ｜ frontier 55.1 ｜ 2026-12-13

<!-- aurora:end -->
