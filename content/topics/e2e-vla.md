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

共 1133 篇 ｜ 前沿分中位 22.2 ｜ 最高 76.5

## 近期条目（按前沿分，前 24）

- [MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving](https://arxiv.org/abs/2612.43201) — `arxiv:2612.43201` ｜ frontier 76.5 ｜ 2026-12-23
- [ST-JEPA: JEPA-Enhanced Temporal Scene-Trajectory Representation Learning for End-to-End Autonomous Driving](https://arxiv.org/abs/2612.45081) — `arxiv:2612.45081` ｜ frontier 75.3 ｜ 2026-12-28
- [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/abs/2612.43249) — `arxiv:2612.43249` ｜ frontier 75.3 ｜ 2026-12-27
- [RePairDrive: Contrastive Supervision from Generator Failures for Safer Trajectory Proposals in End-to-End Driving](https://arxiv.org/abs/2612.44827) — `arxiv:2612.44827` ｜ frontier 74.9 ｜ 2026-12-28
- [Narua-0: An Agentic-Native Model for Embodied Navigation](https://arxiv.org/abs/2612.42510) — `arxiv:2612.42510` ｜ frontier 71.3 ｜ 2026-12-26
- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 71.3 ｜ 2026-12-24
- [ORIGIN-0: Embracing Action-Centric Physical AI Pretraining](https://arxiv.org/abs/2612.40796) — `arxiv:2612.40796` ｜ frontier 70.9 ｜ 2026-12-24
- [GeoAct: Queryable Geometric Representations for Autonomous Driving](https://arxiv.org/abs/2612.44652) — `arxiv:2612.44652` ｜ frontier 70.8 ｜ 2026-12-28
- [Learning to Drive from the Future, Planning Trajectories in One Forward Pass](https://arxiv.org/abs/2612.45006) — `arxiv:2612.45006` ｜ frontier 66.4 ｜ 2026-12-28
- [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](https://arxiv.org/abs/2612.40291) — `arxiv:2612.40291` ｜ frontier 66.3 ｜ 2026-12-24
- [Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving](https://arxiv.org/abs/2612.40282) — `arxiv:2612.40282` ｜ frontier 65.7 ｜ 2026-12-24
- [CAPO: Real-World Reinforcement Learning for VLA via Corrective Adjoint Policy Optimization](https://arxiv.org/abs/2612.44465) — `arxiv:2612.44465` ｜ frontier 64.8 ｜ 2026-12-28
- [XMan-VLA: Training and Execution Recipesfor Everyday Humanoid Manipulation](https://arxiv.org/abs/2612.44350) — `arxiv:2612.44350` ｜ frontier 64.5 ｜ 2026-12-28
- [Scenario-Driven Post-Training of End-to-End Autonomous Driving Models via Dual-Source Trajectory Distillation](https://arxiv.org/abs/2612.42813) — `arxiv:2612.42813` ｜ frontier 63.9 ｜ 2026-12-26
- [Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation](https://arxiv.org/abs/2612.38396) — `arxiv:2612.38396` ｜ frontier 63.3 ｜ 2026-12-23
- [The Laboratory as a World Model: An Agentic Physical AI Platform for Science](https://arxiv.org/abs/2612.43759) — `arxiv:2612.43759` ｜ frontier 63.0 ｜ 2026-12-24
- [Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections](https://arxiv.org/abs/2612.41273) — `arxiv:2612.41273` ｜ frontier 62.8 ｜ 2026-12-24
- [SeamPrune: One Visual-Token Pruner for Any Driving VLA](https://arxiv.org/abs/2612.25979) — `arxiv:2612.25979` ｜ frontier 62.7 ｜ 2026-12-16
- [Applications of world models in autonomous driving](https://arxiv.org/abs/2612.40879) — `arxiv:2612.40879` ｜ frontier 62.2 ｜ 2026-12-24
- [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](https://arxiv.org/abs/2612.29704) — `arxiv:2612.29704` ｜ frontier 61.6 ｜ 2026-12-17
- [Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation](https://arxiv.org/abs/2612.36909) — `arxiv:2612.36909` ｜ frontier 61.5 ｜ 2026-12-22
- [TRACER: Temporal Response-Aware Calibration for Error Reduction in Quantized Causal World Models](https://arxiv.org/abs/2612.35525) — `arxiv:2612.35525` ｜ frontier 61.1 ｜ 2026-12-28 ｜ ▲4
- [End-to-End Driving via Decoupled Camera-LiDAR World Modeling](https://arxiv.org/abs/2612.28093) — `arxiv:2612.28093` ｜ frontier 60.6 ｜ 2026-12-17
- [Paidex: Dense Interaction Caption is All You Need](https://arxiv.org/abs/2612.44304) — `arxiv:2612.44304` ｜ frontier 60.0 ｜ 2026-12-28

<!-- aurora:end -->
