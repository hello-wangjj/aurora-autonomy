# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 168 篇 ｜ 前沿分中位 30.2 ｜ 最高 81.1

## 近期条目（按前沿分，前 24）

- [OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching](https://arxiv.org/abs/2610.17688) — `arxiv:2610.17688` ｜ frontier 81.1 ｜ 2026-10-13
- [FutureLift: Lifting Trajectory Proposals into Bidirectional Future Graphs for Motion Forecasting](https://arxiv.org/abs/2610.22215) — `arxiv:2610.22215` ｜ frontier 76.4 ｜ 2026-10-15
- [SpaceCache: Intermediate Feature Reuse for Efficient Semantic Segmentation on Point Cloud Streams](https://arxiv.org/abs/2610.21207) — `arxiv:2610.21207` ｜ frontier 74.5 ｜ 2026-10-15
- [DR-VLA: Learning Human-Like Quadruped Navigation from Egocentric Web Videos via Domain-Invariant Scene Representations](https://arxiv.org/abs/2610.18373) — `arxiv:2610.18373` ｜ frontier 73.5 ｜ 2026-10-13
- [Investigating Behavior Cloning from Few Demonstrations for Autonomous Driving based on Bird's-Eye View in Simulated Cities](https://arxiv.org/abs/2610.20203) — `arxiv:2610.20203` ｜ frontier 72.4 ｜ 2026-10-14
- [FALCON: FPGA-Accelerated Latency-Certifiable Occupancy Networks for Camera-Based Autonomous Driving](https://arxiv.org/abs/2610.22143) — `arxiv:2610.22143` ｜ frontier 71.3 ｜ 2026-10-15
- [Resource-Efficient 3D Shape and Orientation Estimation of Road Users using Roadside RGB Camera and 3D Radar](https://arxiv.org/abs/2610.18417) — `arxiv:2610.18417` ｜ frontier 69.2 ｜ 2026-10-13
- [Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving](https://arxiv.org/abs/2610.18167) — `arxiv:2610.18167` ｜ frontier 68.8 ｜ 2026-10-13
- [SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving](https://arxiv.org/abs/2610.11583) — `arxiv:2610.11583` ｜ frontier 68.6 ｜ 2026-10-08
- [Mining Cross-Modal Perception Gaps in Autonomous Driving: When Camera and LiDAR Disagree](https://arxiv.org/abs/2610.16906) — `arxiv:2610.16906` ｜ frontier 66.3 ｜ 2026-10-12
- [RadarGSOcc: Doppler-Aware 3D Semantic Occupancy Prediction Using 4D Radar Tensor with Geometric-Semantic Feature Extraction](https://arxiv.org/abs/2610.18686) — `arxiv:2610.18686` ｜ frontier 64.6 ｜ 2026-10-13
- [GNFormer: Gaussian Neural Field Transformer for Efficient Camera-based Occupancy Prediction](https://arxiv.org/abs/2610.15522) — `arxiv:2610.15522` ｜ frontier 62.9 ｜ 2026-10-11
- [Beyond Waypoint Regression: Query-Based Cost Learning over Reachable Ego Futures for End-to-End Driving](https://arxiv.org/abs/2610.08123) — `arxiv:2610.08123` ｜ frontier 60.2 ｜ 2026-10-06
- [CRISP: Fixing Flying Pixels in Latent LiDAR Generation via Diffusion Decoding](https://arxiv.org/abs/2610.11376) — `arxiv:2610.11376` ｜ frontier 59.6 ｜ 2026-10-08
- [Adversarial Robustness of Camera-Radar Sensor Fusion for Autonomous Driving](https://arxiv.org/abs/2610.16012) — `arxiv:2610.16012` ｜ frontier 59.5 ｜ 2026-10-12
- [Occupancy Modeling via Drifting: One-Step Generation Enables Direct Policy Extraction](https://arxiv.org/abs/2610.19883) — `arxiv:2610.19883` ｜ frontier 58.8 ｜ 2026-10-14
- [Multimodal Sensor-Gated Mid-Air Launch and Vision-Based Recovery of a Child UAV on a Hovering Mothership Drone](https://arxiv.org/abs/2610.15740) — `arxiv:2610.15740` ｜ frontier 58.0 ｜ 2026-10-11
- [InfraWorld: Motion-Aware World Modeling for Roadside 4D Occupancy Forecasting](https://arxiv.org/abs/2610.14544) — `arxiv:2610.14544` ｜ frontier 56.1 ｜ 2026-10-10
- [Asynchronous Distributed Multi-Sensor Fusion Over Sensor Track Hypotheses](https://arxiv.org/abs/2610.20290) — `arxiv:2610.20290` ｜ frontier 55.3 ｜ 2026-10-14
- [The Operator Mismatch Problem: Deploying BEV Perception with Portable GPU Compute](https://arxiv.org/abs/2610.11504) — `arxiv:2610.11504` ｜ frontier 54.8 ｜ 2026-10-08
- [Topology-Preserving Multi-Usage Pipe Centerline Refinement under Permanent Tubular Occupancy](https://arxiv.org/abs/2610.19403) — `arxiv:2610.19403` ｜ frontier 53.6 ｜ 2026-10-14
- [SpikeOcc: Towards Resilient Multimodal 3D Occupancy Perception via Spiking Experts](https://arxiv.org/abs/2610.15745) — `arxiv:2610.15745` ｜ frontier 53.6 ｜ 2026-10-11
- [Safety-Oriented Trajectory Ranking from BEV Perception Outputs](https://arxiv.org/abs/2610.14066) — `arxiv:2610.14066` ｜ frontier 53.6 ｜ 2026-10-07
- [RTISSLAM: In-air Imaging Sonar SLAM using a Robust Pose Graph and Occupancy Grid Mapping](https://arxiv.org/abs/2610.18479) — `arxiv:2610.18479` ｜ frontier 52.2 ｜ 2026-10-13

<!-- aurora:end -->
