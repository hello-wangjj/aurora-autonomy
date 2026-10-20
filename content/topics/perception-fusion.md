# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 180 篇 ｜ 前沿分中位 28.4 ｜ 最高 76.7

## 近期条目（按前沿分，前 24）

- [GeoV2V: Geometry-Grounded Video Diffusion Model for Driving Scene Generation](https://arxiv.org/abs/2610.25245) — `arxiv:2610.25245` ｜ frontier 76.7 ｜ 2026-10-18
- [OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching](https://arxiv.org/abs/2610.17688) — `arxiv:2610.17688` ｜ frontier 70.3 ｜ 2026-10-13
- [UBD-Bench: Benchmarking and Analyzing Unimodal Branch Degradation in Multimodal Perception for Autonomous Driving](https://arxiv.org/abs/2610.25448) — `arxiv:2610.25448` ｜ frontier 68.0 ｜ 2026-10-18
- [DriveWorld3D Evidence Constrained 3D World Modeling and Generative Simulation for Real-World Autonomous Driving](https://arxiv.org/abs/2610.22450) — `arxiv:2610.22450` ｜ frontier 67.9 ｜ 2026-10-15
- [Real-Time Radar Semantic and Panoptic Scene Understanding](https://arxiv.org/abs/2610.26816) — `arxiv:2610.26816` ｜ frontier 67.1 ｜ 2026-10-19
- [Diversity Without Labels: Task-Agnostic Coreset Selection Across Perception and Action](https://arxiv.org/abs/2610.23642) — `arxiv:2610.23642` ｜ frontier 65.7 ｜ 2026-10-16
- [FutureLift: Lifting Trajectory Proposals into Bidirectional Future Graphs for Motion Forecasting](https://arxiv.org/abs/2610.22215) — `arxiv:2610.22215` ｜ frontier 63.6 ｜ 2026-10-15
- [DR-VLA: Learning Human-Like Quadruped Navigation from Egocentric Web Videos via Domain-Invariant Scene Representations](https://arxiv.org/abs/2610.18373) — `arxiv:2610.18373` ｜ frontier 62.5 ｜ 2026-10-13
- [SpaceCache: Intermediate Feature Reuse for Efficient Semantic Segmentation on Point Cloud Streams](https://arxiv.org/abs/2610.21207) — `arxiv:2610.21207` ｜ frontier 62.2 ｜ 2026-10-15
- [PanoBench: A Panoptic Occupancy Prediction Benchmark for Autonomous Driving](https://arxiv.org/abs/2610.23537) — `arxiv:2610.23537` ｜ frontier 61.2 ｜ 2026-10-16
- [SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving](https://arxiv.org/abs/2610.11583) — `arxiv:2610.11583` ｜ frontier 60.9 ｜ 2026-10-08
- [Investigating Behavior Cloning from Few Demonstrations for Autonomous Driving based on Bird's-Eye View in Simulated Cities](https://arxiv.org/abs/2610.20203) — `arxiv:2610.20203` ｜ frontier 60.6 ｜ 2026-10-14
- [GOFusion: Real-Time Gaussian-Occupancy Submap Fusion for Fisher-Informed Autonomous Robot Navigation](https://arxiv.org/abs/2610.25261) — `arxiv:2610.25261` ｜ frontier 59.2 ｜ 2026-10-18
- [FALCON: FPGA-Accelerated Latency-Certifiable Occupancy Networks for Camera-Based Autonomous Driving](https://arxiv.org/abs/2610.22143) — `arxiv:2610.22143` ｜ frontier 58.5 ｜ 2026-10-15
- [Resource-Efficient 3D Shape and Orientation Estimation of Road Users using Roadside RGB Camera and 3D Radar](https://arxiv.org/abs/2610.18417) — `arxiv:2610.18417` ｜ frontier 58.2 ｜ 2026-10-13
- [Learning Lane-Structured Conditioning Fields for Online HD Mapping](https://arxiv.org/abs/2610.25284) — `arxiv:2610.25284` ｜ frontier 58.1 ｜ 2026-10-18
- [Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving](https://arxiv.org/abs/2610.18167) — `arxiv:2610.18167` ｜ frontier 57.9 ｜ 2026-10-13
- [Mining Cross-Modal Perception Gaps in Autonomous Driving: When Camera and LiDAR Disagree](https://arxiv.org/abs/2610.16906) — `arxiv:2610.16906` ｜ frontier 56.0 ｜ 2026-10-12
- [Ineffective Occupancy in Heterogeneous GPU Clusters: Prediction, Contribution Analysis, and Readiness-Aware Scheduling](https://arxiv.org/abs/2610.25066) — `arxiv:2610.25066` ｜ frontier 54.3 ｜ 2026-10-18
- [Beyond Waypoint Regression: Query-Based Cost Learning over Reachable Ego Futures for End-to-End Driving](https://arxiv.org/abs/2610.08123) — `arxiv:2610.08123` ｜ frontier 53.5 ｜ 2026-10-06
- [RadarGSOcc: Doppler-Aware 3D Semantic Occupancy Prediction Using 4D Radar Tensor with Geometric-Semantic Feature Extraction](https://arxiv.org/abs/2610.18686) — `arxiv:2610.18686` ｜ frontier 53.4 ｜ 2026-10-13
- [GNFormer: Gaussian Neural Field Transformer for Efficient Camera-based Occupancy Prediction](https://arxiv.org/abs/2610.15522) — `arxiv:2610.15522` ｜ frontier 53.4 ｜ 2026-10-11
- [Learning to Discriminate Scene Structures Makes Self-Supervised Depth Learning Scalable](https://arxiv.org/abs/2610.23600) — `arxiv:2610.23600` ｜ frontier 52.8 ｜ 2026-10-20 ｜ ▲4
- [CRISP: Fixing Flying Pixels in Latent LiDAR Generation via Diffusion Decoding](https://arxiv.org/abs/2610.11376) — `arxiv:2610.11376` ｜ frontier 52.0 ｜ 2026-10-08

<!-- aurora:end -->
