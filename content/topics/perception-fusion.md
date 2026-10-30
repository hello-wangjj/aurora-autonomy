# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 216 篇 ｜ 前沿分中位 25.9 ｜ 最高 78.5

## 近期条目（按前沿分，前 24）

- [PriorMaskMap: Robust Online Vectorized Map Construction with Biased Priors](https://arxiv.org/abs/2610.39283) — `arxiv:2610.39283` ｜ frontier 78.5 ｜ 2026-10-29
- [DriveUniTok: A Unified Multimodal Tokenizer for Driving World-Action Models](https://arxiv.org/abs/2610.35044) — `arxiv:2610.35044` ｜ frontier 74.1 ｜ 2026-10-26
- [Model-Aware Generation of Safety-Critical Scenes for Robust End-to-End Driving via Distilled Planner Surrogates](https://arxiv.org/abs/2610.35448) — `arxiv:2610.35448` ｜ frontier 70.3 ｜ 2026-10-26
- [FastBEVFusion: Simple Multi-Modal Fusion for 3D Object Detection at 50 FPS](https://arxiv.org/abs/2610.37153) — `arxiv:2610.37153` ｜ frontier 68.2 ｜ 2026-10-27
- [Revisiting Direct Control: A Field Evaluation of Sensor Fusion Efficacy in Teleoperating Full-Scale Autonomous Vehicles via Bird's Eye View](https://arxiv.org/abs/2610.35630) — `arxiv:2610.35630` ｜ frontier 66.2 ｜ 2026-10-26
- [Adaptive Probe Design for Auditing AI Agents](https://arxiv.org/abs/2610.34751) — `arxiv:2610.34751` ｜ frontier 64.6 ｜ 2026-10-26
- [TRIM: Temporal Run-Time Monitoring of 3D Object Detection via Activation Statistics](https://arxiv.org/abs/2610.38613) — `arxiv:2610.38613` ｜ frontier 62.4 ｜ 2026-10-28
- [LiDAR-SHIELD: A Fully Dockerized Adversarial Robustness Assessment Framework for LiDAR-Based 3D Perception Models](https://arxiv.org/abs/2610.39848) — `arxiv:2610.39848` ｜ frontier 61.6 ｜ 2026-10-29
- [Sparse Recovery Bird's-Eye View Model Soup for Robust Camera-Based 3D Object Detection](https://arxiv.org/abs/2610.34976) — `arxiv:2610.34976` ｜ frontier 60.2 ｜ 2026-10-26
- [Foundation4D: Towards a unified perception and reconstruction model for autonomous vehicles](https://arxiv.org/abs/2610.30340) — `arxiv:2610.30340` ｜ frontier 58.4 ｜ 2026-10-21 ｜ ▲2
- [PhysInsert: Physically Plausible Object Insertion with Geometric Priors and Bidirectional Object-Scene Interactions](https://arxiv.org/abs/2610.40453) — `arxiv:2610.40453` ｜ frontier 56.6 ｜ 2026-10-30 ｜ ▲6
- [Road Infrastructure Perception for Autonomous Driving: Taxonomy, Representations, Tasks, and Challenges](https://arxiv.org/abs/2610.33758) — `arxiv:2610.33758` ｜ frontier 56.3 ｜ 2026-10-24
- [Uncertainty Evaluation to Support Safety of the Intended Functionality Analysis for Determining the Applicability of Performance Targets Across Triggering Conditions in ML-Based LiDAR Object Detection](https://arxiv.org/abs/2610.35092) — `arxiv:2610.35092` ｜ frontier 56.0 ｜ 2026-10-26
- [Geometric Time Score Estimators: Bridging Self-Predictive Representations and Generative Occupancy Models For Reinforcement Learning](https://arxiv.org/abs/2610.38901) — `arxiv:2610.38901` ｜ frontier 55.9 ｜ 2026-10-28
- [DriveOSS: Dataset and Benchmark for 3D Anomaly Segmentation and Open-set Semantic Segmentation in Autonomous Driving](https://arxiv.org/abs/2610.32612) — `arxiv:2610.32612` ｜ frontier 53.6 ｜ 2026-10-23
- [OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching](https://arxiv.org/abs/2610.17688) — `arxiv:2610.17688` ｜ frontier 53.5 ｜ 2026-10-13
- [3D Occupancy-Language Fields from mmWave Radar](https://arxiv.org/abs/2610.37929) — `arxiv:2610.37929` ｜ frontier 52.7 ｜ 2026-10-27
- [GeoV2V: Geometry-Grounded Video Diffusion Model for Driving Scene Generation](https://arxiv.org/abs/2610.25245) — `arxiv:2610.25245` ｜ frontier 52.3 ｜ 2026-10-18
- [DriveMind: Mind-Evolving Belief Tracking for Closed-Loop Autonomous Driving](https://arxiv.org/abs/2610.32069) — `arxiv:2610.32069` ｜ frontier 51.9 ｜ 2026-10-23
- [GCSR-OCC: Geometry Calibration and Semantic Routing for Open-Vocabulary Occupancy Prediction](https://arxiv.org/abs/2610.37149) — `arxiv:2610.37149` ｜ frontier 51.7 ｜ 2026-10-27
- [OVM-Occ: Open-Vocabulary Monocular Occupancy Prediction via Geometry-Aware Vision-Language Distillation](https://arxiv.org/abs/2610.35312) — `arxiv:2610.35312` ｜ frontier 48.8 ｜ 2026-10-26
- [SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving](https://arxiv.org/abs/2610.11583) — `arxiv:2610.11583` ｜ frontier 48.8 ｜ 2026-10-08
- [LegoOcc++: Towards Consistent Open-Vocabulary 3D Occupancy Prediction](https://arxiv.org/abs/2610.34093) — `arxiv:2610.34093` ｜ frontier 47.9 ｜ 2026-10-25
- [DriveWorld3D Evidence Constrained 3D World Modeling and Generative Simulation for Real-World Autonomous Driving](https://arxiv.org/abs/2610.22450) — `arxiv:2610.22450` ｜ frontier 47.9 ｜ 2026-10-15

<!-- aurora:end -->
