# 端到端 / VLA 自动驾驶

> 端到端驾驶、视觉-语言-动作模型、世界模型与驾驶策略。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 856 篇 ｜ 前沿分中位 24.9 ｜ 最高 81.7

## 近期条目（按前沿分，前 24）

- [Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA](https://arxiv.org/abs/2612.04922) — `arxiv:2612.04922` ｜ frontier 81.7 ｜ 2026-12-03
- [Look or Wait: Dispersion-Gated Sensor Acquisition for Driving Vision-Language-Action Models](https://arxiv.org/abs/2612.04672) — `arxiv:2612.04672` ｜ frontier 81.5 ｜ 2026-12-02
- [DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models](https://arxiv.org/abs/2612.06007) — `arxiv:2612.06007` ｜ frontier 79.2 ｜ 2026-12-03
- [PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving](https://arxiv.org/abs/2612.03194) — `arxiv:2612.03194` ｜ frontier 79.2 ｜ 2026-12-02
- [Thor2: Force-Aware Humanoid Whole-Body Control from Aligned Motion-Force Priors](https://arxiv.org/abs/2612.05666) — `arxiv:2612.05666` ｜ frontier 78.7 ｜ 2026-12-03
- [When Action History Overrides Vision: Understanding and Mitigating Late-Layer Copying in Multimodal Game Agents](https://arxiv.org/abs/2612.05412) — `arxiv:2612.05412` ｜ frontier 78.3 ｜ 2026-12-03
- [Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs](https://arxiv.org/abs/2612.01806) — `arxiv:2612.01806` ｜ frontier 76.5 ｜ 2026-12-01
- [EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning](https://arxiv.org/abs/2612.00716) — `arxiv:2612.00716` ｜ frontier 75.7 ｜ 2026-12-01
- [StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting](https://arxiv.org/abs/2612.05243) — `arxiv:2612.05243` ｜ frontier 74.3 ｜ 2026-12-03
- [GaussPilot: Querying Gaussian Futures for End-to-End Autonomous Driving](https://arxiv.org/abs/2612.05215) — `arxiv:2612.05215` ｜ frontier 73.6 ｜ 2026-12-03
- [Why Reconstruction Hurts Driving: Minimal Sufficient World-Action Models via Action-Sensitive Bisimulation Flow Matching](https://arxiv.org/abs/2612.05187) — `arxiv:2612.05187` ｜ frontier 73.6 ｜ 2026-12-03
- [Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation](https://arxiv.org/abs/2612.02878) — `arxiv:2612.02878` ｜ frontier 73.4 ｜ 2026-12-01
- [Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving](https://arxiv.org/abs/2612.02720) — `arxiv:2612.02720` ｜ frontier 73.0 ｜ 2026-12-01
- [AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling](https://arxiv.org/abs/2612.01672) — `arxiv:2612.01672` ｜ frontier 72.6 ｜ 2026-12-01
- [Don't Test Where You Trained: Geographic Overlap Inflates End-to-End Driving Scores](https://arxiv.org/abs/2611.28177) — `arxiv:2611.28177` ｜ frontier 72.2 ｜ 2026-12-04
- [S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models](https://arxiv.org/abs/2612.06133) — `arxiv:2612.06133` ｜ frontier 71.3 ｜ 2026-12-03
- [DriveForge: An Open Foundation for Multi-Camera Driving Video Synthesis and Real-Time Simulation](https://arxiv.org/abs/2612.03708) — `arxiv:2612.03708` ｜ frontier 70.8 ｜ 2026-12-02
- [PseudoWorld: 3D Pseudo-Supervision for Semantic Occupancy World Models](https://arxiv.org/abs/2611.37459) — `arxiv:2611.37459` ｜ frontier 70.7 ｜ 2026-11-27
- [CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models](https://arxiv.org/abs/2612.03058) — `arxiv:2612.03058` ｜ frontier 70.2 ｜ 2026-12-02
- [MedLean: A Modest Step Toward Reviving Formal Medical Verification as a Safety World Model in the Era of MLLMs](https://arxiv.org/abs/2612.06157) — `arxiv:2612.06157` ｜ frontier 70.0 ｜ 2026-12-03
- [Large Language and Vision-Language Models as World Models: A Survey](https://arxiv.org/abs/2612.00190) — `arxiv:2612.00190` ｜ frontier 69.8 ｜ 2026-11-30
- [Bench2Drive-Plan: Bridging Privileged Planner and End-to-End Autonomous Driving under Shared Protocols](https://arxiv.org/abs/2611.38920) — `arxiv:2611.38920` ｜ frontier 69.0 ｜ 2026-11-28
- [GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models](https://arxiv.org/abs/2611.40897) — `arxiv:2611.40897` ｜ frontier 68.8 ｜ 2026-11-30
- [System-Level Pipeline Architectures for Eliminating Inference and Data Redundancy in Autonomous Robots](https://arxiv.org/abs/2612.04953) — `arxiv:2612.04953` ｜ frontier 68.7 ｜ 2026-12-03

<!-- aurora:end -->
