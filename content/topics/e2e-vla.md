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

共 1167 篇 ｜ 前沿分中位 22.1 ｜ 最高 83.9

## 近期条目（按前沿分，前 24）

- [PolarFlow: World-Guided Reinforcement Learning via Attraction and Repulsion for One-Step Driving Policies](https://arxiv.org/abs/2612.50734) — `arxiv:2612.50734` ｜ frontier 83.9 ｜ 2026-12-31
- [OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving](https://arxiv.org/abs/2612.46525) — `arxiv:2612.46525` ｜ frontier 81.8 ｜ 2026-12-29
- [SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving](https://arxiv.org/abs/2612.46121) — `arxiv:2612.46121` ｜ frontier 81.1 ｜ 2026-12-29
- [ESD: Beyond Data and Model Scaling for Embodied Self-Driving](https://arxiv.org/abs/2612.48132) — `arxiv:2612.48132` ｜ frontier 75.9 ｜ 2026-12-30
- [Rethinking 4D Occupancy Forecasting as Structured Scene Evolution](https://arxiv.org/abs/2612.47956) — `arxiv:2612.47956` ｜ frontier 75.6 ｜ 2026-12-30
- [LaGym: Optimizing Autonomous Driving through Closed-Loop Interaction with Latent World Models](https://arxiv.org/abs/2612.48061) — `arxiv:2612.48061` ｜ frontier 75.2 ｜ 2026-12-30
- [CodeDrive: An Agentic Code World Model for Autonomous Driving](https://arxiv.org/abs/2612.48247) — `arxiv:2612.48247` ｜ frontier 71.1 ｜ 2026-12-30
- [StreetWorld: A Photorealistic Closed-Loop Simulator for Benchmarking Autonomous Driving](https://arxiv.org/abs/2612.47804) — `arxiv:2612.47804` ｜ frontier 70.9 ｜ 2026-12-30
- [MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving](https://arxiv.org/abs/2612.43201) — `arxiv:2612.43201` ｜ frontier 69.7 ｜ 2026-12-23
- [Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving](https://arxiv.org/abs/2612.49912) — `arxiv:2612.49912` ｜ frontier 69.5 ｜ 2026-12-31
- [Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation](https://arxiv.org/abs/2612.46016) — `arxiv:2612.46016` ｜ frontier 68.0 ｜ 2026-12-29
- [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/abs/2612.43249) — `arxiv:2612.43249` ｜ frontier 66.4 ｜ 2026-12-27
- [CFG-DAgger: Learning from Corrections, Steering Away from Mistakes](https://arxiv.org/abs/2612.51021) — `arxiv:2612.51021` ｜ frontier 66.2 ｜ 2026-12-31
- [FlowTether: Online Policy Distillation for Flow-Matching Vision-Language-Action Models under Nested Drift](https://arxiv.org/abs/2612.50536) — `arxiv:2612.50536` ｜ frontier 65.6 ｜ 2026-12-31
- [ST-JEPA: JEPA-Enhanced Temporal Scene-Trajectory Representation Learning for End-to-End Autonomous Driving](https://arxiv.org/abs/2612.45081) — `arxiv:2612.45081` ｜ frontier 65.5 ｜ 2026-12-28
- [RePairDrive: Contrastive Supervision from Generator Failures for Safer Trajectory Proposals in End-to-End Driving](https://arxiv.org/abs/2612.44827) — `arxiv:2612.44827` ｜ frontier 65.1 ｜ 2026-12-28
- [DriveOPD: Multi-Teacher On-Policy Distillation for Closed-Loop Autonomous Driving](https://arxiv.org/abs/2612.49845) — `arxiv:2612.49845` ｜ frontier 65.0 ｜ 2026-12-31
- [Targeted Adversarial Attacks on Flow-Matching Vision-Language-Action Models](https://arxiv.org/abs/2612.49921) — `arxiv:2612.49921` ｜ frontier 64.5 ｜ 2026-12-31
- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 64.0 ｜ 2026-12-24
- [DriveSys$^2$: How General-Purpose Agents Share Control with Driving Models](https://arxiv.org/abs/2612.46665) — `arxiv:2612.46665` ｜ frontier 63.9 ｜ 2026-12-29
- [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](https://arxiv.org/abs/2612.40796) — `arxiv:2612.40796` ｜ frontier 63.5 ｜ 2026-12-24
- [AlterVLA: A Vision-Language-Action Model with Latent Temporal Change Prediction for Autonomous Driving](https://arxiv.org/abs/2612.46243) — `arxiv:2612.46243` ｜ frontier 63.2 ｜ 2026-12-29
- [Narua-0: An Agentic-Native Model for Embodied Navigation](https://arxiv.org/abs/2612.42510) — `arxiv:2612.42510` ｜ frontier 63.1 ｜ 2026-12-26
- [SnakeVLA: A Vision-Language-Action Model for Snake Robots](https://arxiv.org/abs/2612.50583) — `arxiv:2612.50583` ｜ frontier 62.3 ｜ 2026-12-31

<!-- aurora:end -->
