# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 395 篇 ｜ 前沿分中位 22.6 ｜ 最高 81.5

## 近期条目（按前沿分，前 24）

- [Look or Wait: Dispersion-Gated Sensor Acquisition for Driving Vision-Language-Action Models](https://arxiv.org/abs/2612.04672) — `arxiv:2612.04672` ｜ frontier 81.5 ｜ 2026-12-02
- [PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving](https://arxiv.org/abs/2612.03194) — `arxiv:2612.03194` ｜ frontier 79.2 ｜ 2026-12-02
- [EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning](https://arxiv.org/abs/2612.00716) — `arxiv:2612.00716` ｜ frontier 75.7 ｜ 2026-12-01
- [StreamOcc: 4D Gaussian Splatting for Stream Occupancy Forecasting](https://arxiv.org/abs/2612.05243) — `arxiv:2612.05243` ｜ frontier 74.3 ｜ 2026-12-03
- [AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling](https://arxiv.org/abs/2612.01672) — `arxiv:2612.01672` ｜ frontier 72.6 ｜ 2026-12-01
- [RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine](https://arxiv.org/abs/2612.05501) — `arxiv:2612.05501` ｜ frontier 71.6 ｜ 2026-12-04 ｜ ▲9
- [PseudoWorld: 3D Pseudo-Supervision for Semantic Occupancy World Models](https://arxiv.org/abs/2611.37459) — `arxiv:2611.37459` ｜ frontier 70.7 ｜ 2026-11-27
- [Efficient Multi-View 3D Perception by Dynamic Layer Selection (DLS3D)](https://arxiv.org/abs/2612.03469) — `arxiv:2612.03469` ｜ frontier 70.4 ｜ 2026-12-02
- [A2O: Asset-to-Occupancy for Vision-Only Semantic 3D Occupancy Auto-Labeling](https://arxiv.org/abs/2612.05727) — `arxiv:2612.05727` ｜ frontier 70.1 ｜ 2026-12-03
- [UniCORN: Unified Vision-Centric 4D Occupancy Forecasting and ReasoNing for Autonomous Driving](https://arxiv.org/abs/2612.05416) — `arxiv:2612.05416` ｜ frontier 69.6 ｜ 2026-12-03
- [Bench2Drive-Plan: Bridging Privileged Planner and End-to-End Autonomous Driving under Shared Protocols](https://arxiv.org/abs/2611.38920) — `arxiv:2611.38920` ｜ frontier 69.0 ｜ 2026-11-28
- [OWA-LAD: Open-World Agentic Component Modeling for Training-Free Logical Anomaly Detection](https://arxiv.org/abs/2612.04956) — `arxiv:2612.04956` ｜ frontier 68.7 ｜ 2026-12-03
- [BoschDreams-7V: Controllable Surround-View Video World Model for Long-Horizon Autonomous Driving](https://arxiv.org/abs/2611.36334) — `arxiv:2611.36334` ｜ frontier 68.7 ｜ 2026-11-26
- [InterScenes: A Multimodal Interaction-Evolution Dataset for VLA Evaluation and Safety Validation in Automated Driving](https://arxiv.org/abs/2611.38619) — `arxiv:2611.38619` ｜ frontier 68.2 ｜ 2026-11-28
- [Spike and Stop Early: Neuromorphic-Friendly End-to-End Driving with Risk-Aware Adaptive Ticks](https://arxiv.org/abs/2612.00943) — `arxiv:2612.00943` ｜ frontier 67.2 ｜ 2026-12-01
- [WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors](https://arxiv.org/abs/2611.36881) — `arxiv:2611.36881` ｜ frontier 65.5 ｜ 2026-11-27
- [Forecasting ROI-Local Sparse 3D Geometry with Rigid Annotation Proxies](https://arxiv.org/abs/2612.03161) — `arxiv:2612.03161` ｜ frontier 65.4 ｜ 2026-12-02
- [IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction](https://arxiv.org/abs/2611.41178) — `arxiv:2611.41178` ｜ frontier 65.4 ｜ 2026-11-30
- [LandV: Multimodal World Modeling for Autonomous Driving via Modality-Aligned Asymmetric Dual-Stream Architecture](https://arxiv.org/abs/2611.38945) — `arxiv:2611.38945` ｜ frontier 64.7 ｜ 2026-11-28
- [Disentangling 3D Gestalt Completion and Dual-Uncertainty Blind-Spot Reasoning in Autonomous Driving](https://arxiv.org/abs/2612.05038) — `arxiv:2612.05038` ｜ frontier 64.5 ｜ 2026-12-03
- [Apollo World: Building Driveable Worlds at Scale](https://arxiv.org/abs/2611.36445) — `arxiv:2611.36445` ｜ frontier 64.4 ｜ 2026-11-26
- [ARC3D: Agentic Reconstruction of Complete and Decomposable 3D Environments](https://arxiv.org/abs/2612.02599) — `arxiv:2612.02599` ｜ frontier 64.1 ｜ 2026-12-01
- [STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification](https://arxiv.org/abs/2612.03675) — `arxiv:2612.03675` ｜ frontier 62.0 ｜ 2026-12-02
- [AI-Driven ADAS in Software-Defined Vehicles: Architectures, Safety Assurance, and Lifecycle Challenges](https://arxiv.org/abs/2612.04397) — `arxiv:2612.04397` ｜ frontier 61.9 ｜ 2026-12-01

<!-- aurora:end -->
