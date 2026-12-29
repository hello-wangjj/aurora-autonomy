# 工业界产品与量产

> 特斯拉 FSD、Waymo、Robotaxi、量产落地与供应链动态。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

**技术脉络**：工业界这条线可以分成三段看——特斯拉 FSD / 端到端量产、Waymo / Robotaxi 运营与扩张、以及车企/供应商的供应链与组织动作；经典种子里的 CARLA、nuScenes、Waymo Open、DriveLM 等正是产业与学术共享的数据/评测底座。

**值得追的原因**：本周/本月高分条目里，世界模型与几何重建（GoForward、FORA、Inferring counterfactual traffic worlds）正在成为工业界竞逐的「自动驾驶底座」，而行业信号（Waymo 扩张与监管处罚、Tesla Cybercab 交付与事故、Uber/Pony.ai 等合作）直接反映端到端路线的落地边界。产业侧更看重成本、安全运营与监管，而不是论文里的单点指标。

**个人判断（2026-12-28）**：关注「技术能力 → 运营规模 → 监管合规」三者的时间差；读工业界条目时用站内「行业」页的 HN/RSS 信号与周报对照，别把技术 demo 等同于量产。

<!-- aurora:begin -->

## 主题脉象

共 397 篇 ｜ 前沿分中位 15.0 ｜ 最高 71.3

## 近期条目（按前沿分，前 24）

- [Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model](https://arxiv.org/abs/2612.40652) — `arxiv:2612.40652` ｜ frontier 71.3 ｜ 2026-12-24
- [CoMO4D: Temporally Consistent Multi-Object 4D Generation from a Single Monocular Video](https://arxiv.org/abs/2612.41988) — `arxiv:2612.41988` ｜ frontier 64.7 ｜ 2026-12-25
- [SHARC-Drive: Hardware-Aware Simulation for Real-Time Autonomous Driving](https://arxiv.org/abs/2612.41626) — `arxiv:2612.41626` ｜ frontier 63.7 ｜ 2026-12-25
- [DrivENVS: Generative Novel View Synthesis from Monocular Driving Videos](https://arxiv.org/abs/2612.41578) — `arxiv:2612.41578` ｜ frontier 63.5 ｜ 2026-12-24
- [GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving](https://arxiv.org/abs/2612.38685) — `arxiv:2612.38685` ｜ frontier 59.3 ｜ 2026-12-23
- [FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction](https://arxiv.org/abs/2612.41130) — `arxiv:2612.41130` ｜ frontier 58.2 ｜ 2026-12-24
- [Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF](https://arxiv.org/abs/2612.31971) — `arxiv:2612.31971` ｜ frontier 55.2 ｜ 2026-12-19
- [UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation](https://arxiv.org/abs/2612.20349) — `arxiv:2612.20349` ｜ frontier 54.6 ｜ 2026-12-13
- [CooperTrace: Cooperative Multi-Modal End-to-End Motion Prediction via V2X Communication](https://arxiv.org/abs/2612.37560) — `arxiv:2612.37560` ｜ frontier 53.9 ｜ 2026-12-22
- [PULSE: Real-Time Flagging of Patch-Induced Stop-Sign Misses in Autonomous Vehicles](https://arxiv.org/abs/2612.37756) — `arxiv:2612.37756` ｜ frontier 51.4 ｜ 2026-12-21
- [LOGIC: LiDAR-Only Geometric-Intensity Channel-based Drivable Area Estimation in Urban Environments](https://arxiv.org/abs/2612.34945) — `arxiv:2612.34945` ｜ frontier 51.4 ｜ 2026-12-21
- [Do World Models Help Vision Language Models Anticipate Driving Risks](https://arxiv.org/abs/2612.34715) — `arxiv:2612.34715` ｜ frontier 51.2 ｜ 2026-12-21
- [LidarCity: LiDAR Simulation in a Procedurally Generated World](https://arxiv.org/abs/2612.27206) — `arxiv:2612.27206` ｜ frontier 51.0 ｜ 2026-12-16
- [RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction](https://arxiv.org/abs/2612.26376) — `arxiv:2612.26376` ｜ frontier 50.5 ｜ 2026-12-16
- [Beyond Fixed Parking Depots in On-Demand Transportation: The Base Loop for Coordinated Fleet Deployment](https://arxiv.org/abs/2612.32988) — `arxiv:2612.32988` ｜ frontier 48.0 ｜ 2026-12-20
- [Mobility General Intelligence: A Conceptual Exploration](https://arxiv.org/abs/2612.40144) — `arxiv:2612.40144` ｜ frontier 47.9 ｜ 2026-12-24
- [MARCS: Multi-Agent Reasoning for CARLA Simulations of Autonomous Driving from the Waymo Open Motion Dataset](https://arxiv.org/abs/2612.22690) — `arxiv:2612.22690` ｜ frontier 47.3 ｜ 2026-12-14
- [MARVEL: Safe and Resilient Multi-Agent Reinforcement Learning under Actuator-Side Attacks](https://arxiv.org/abs/2612.35837) — `arxiv:2612.35837` ｜ frontier 46.9 ｜ 2026-12-21
- [CS-WAM: Conformal Safety-Shielded Latent World-Action Models for Real-Time Out-of-Distribution Autonomous Driving](https://arxiv.org/abs/2612.07204) — `arxiv:2612.07204` ｜ frontier 46.6 ｜ 2026-12-04
- [From Observed Trade-Offs to Learned Behavior in Autonomous Driving](https://arxiv.org/abs/2612.39539) — `arxiv:2612.39539` ｜ frontier 46.4 ｜ 2026-12-23
- [Urban State Representation for Autonomous Mobility: A Survey of Multimodal Perception, Architectures, Datasets, and Benchmarks](https://arxiv.org/abs/2611.28129) — `arxiv:2611.28129` ｜ frontier 46.4 ｜ 2026-11-18
- [ROS-EVS: Reliable Off-Trajectory Supervision for Extrapolative View Synthesis for Autonomous Driving](https://arxiv.org/abs/2612.20007) — `arxiv:2612.20007` ｜ frontier 45.3 ｜ 2026-12-12
- [Learning Occlusion-Aware Driving with Self-Play: Seeing Less Does Not Teach More](https://arxiv.org/abs/2612.30369) — `arxiv:2612.30369` ｜ frontier 44.9 ｜ 2026-12-18
- [LOGIC+: LiDAR-Only Geometric-Intensity Confidence Grids for Drivable Area Estimation](https://arxiv.org/abs/2612.24727) — `arxiv:2612.24727` ｜ frontier 44.9 ｜ 2026-12-15

<!-- aurora:end -->
