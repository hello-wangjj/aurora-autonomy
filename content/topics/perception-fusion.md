# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

**技术脉络**：感知层从「点云/图像检测」走到「BEV 统一表示」再走向「多模态融合 + 占用/世界模型」——PointPillars、CenterPoint 与 BEVFormer 奠定检测与 BEV 基础，nuScenes / Waymo Open 提供公共评测底座；近一年主流转向相机-激光雷达-4D 雷达的深度融合、占用网络与世界模型重建（如 Decoupled Camera-LiDAR World Modeling、STaR 的雷达语义占据、GoForward / FORA 的 4D 重建）。

**值得追的原因**：前沿问题已经不是「单模态检测 mAP 还能涨多少」，而是几何监督是否真正接地（GeoAuto）、多相机 BEV 的鲁棒性（RoboGeo 基准）、以及感知表示能否被规划和世界模型复用；同时经典种子已收齐 PointPillars/CenterPoint/BEVFormer/nuScenes/Waymo Open 等基线，先补经典再看新文能看清哪些是真改进。看板可用「雷达」快速筛出 76+ 篇雷达相关论文。

**个人判断（2026-12-28）**：短期最值得跟的是「几何/传感器融合表示 + 下游规划」的闭环验证，而不是继续堆检测指标；读新文时重点看它相对经典 BEV/点云基线的净收益与失败场景（夜间、恶劣天气、遮挡、4D 雷达稀疏性）。

<!-- aurora:begin -->

## 主题脉象

共 525 篇 ｜ 前沿分中位 20.5 ｜ 最高 67.5

## 近期条目（按前沿分，前 24）

- [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](https://arxiv.org/abs/2612.40291) — `arxiv:2612.40291` ｜ frontier 67.5 ｜ 2026-12-24
- [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](https://arxiv.org/abs/2612.29704) — `arxiv:2612.29704` ｜ frontier 62.4 ｜ 2026-12-17
- [End-to-End Driving via Decoupled Camera-LiDAR World Modeling](https://arxiv.org/abs/2612.28093) — `arxiv:2612.28093` ｜ frontier 61.3 ｜ 2026-12-17
- [GeoAuto: Output-Level Geometry Supervision for Driving VLAs](https://arxiv.org/abs/2612.15210) — `arxiv:2612.15210` ｜ frontier 60.0 ｜ 2026-12-09
- [STaR: Learning Radar Semantic Occupancy with Spatially Grounded Temporal Aggregation](https://arxiv.org/abs/2612.27906) — `arxiv:2612.27906` ｜ frontier 56.2 ｜ 2026-12-17
- [RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception](https://arxiv.org/abs/2612.38470) — `arxiv:2612.38470` ｜ frontier 55.8 ｜ 2026-12-23
- [Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation](https://arxiv.org/abs/2612.31680) — `arxiv:2612.31680` ｜ frontier 55.4 ｜ 2026-12-18
- [Exo-UMI: An In-the-Wild Robot Teaching System with Exoskeleton Tracking and the Action-Conditioned Tactile Expert](https://arxiv.org/abs/2612.38187) — `arxiv:2612.38187` ｜ frontier 55.3 ｜ 2026-12-23
- [UniDriveDreamer2: Geometry-Guided Dual-Stream Diffusion for Joint Driving Video and LiDAR Generation](https://arxiv.org/abs/2612.20349) — `arxiv:2612.20349` ｜ frontier 55.1 ｜ 2026-12-13
- [VoxWAM: 4D Semantic Occupancy Fields for World-Action Manipulation from Multi-View RGB](https://arxiv.org/abs/2612.40194) — `arxiv:2612.40194` ｜ frontier 55.0 ｜ 2026-12-24
- [CooperTrace: Cooperative Multi-Modal End-to-End Motion Prediction via V2X Communication](https://arxiv.org/abs/2612.37560) — `arxiv:2612.37560` ｜ frontier 55.0 ｜ 2026-12-22
- [Multimodal Unstructured Drive (MUDrive)](https://arxiv.org/abs/2612.37446) — `arxiv:2612.37446` ｜ frontier 54.9 ｜ 2026-12-22
- [HOI-World: Joint Video and 4D Geometry Generation for Hand-Object Interaction](https://arxiv.org/abs/2612.40471) — `arxiv:2612.40471` ｜ frontier 54.6 ｜ 2026-12-28
- [StateVLA: Persistent 3D State Learning for Geometry-Grounded Vision-Language-Action Models](https://arxiv.org/abs/2612.34336) — `arxiv:2612.34336` ｜ frontier 52.8 ｜ 2026-12-21
- [Driving-LRM: 4D Large Reconstruction Model for Driving Scenes](https://arxiv.org/abs/2612.35513) — `arxiv:2612.35513` ｜ frontier 52.7 ｜ 2026-12-21
- [LOGIC: LiDAR-Only Geometric-Intensity Channel-based Drivable Area Estimation in Urban Environments](https://arxiv.org/abs/2612.34945) — `arxiv:2612.34945` ｜ frontier 52.4 ｜ 2026-12-21
- [FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving](https://arxiv.org/abs/2612.27577) — `arxiv:2612.27577` ｜ frontier 51.9 ｜ 2026-12-16
- [DG-BevGAN: Domain-Generalized BEV Image Synthesis via Multi-Task Adversarial Learning](https://arxiv.org/abs/2612.38838) — `arxiv:2612.38838` ｜ frontier 51.8 ｜ 2026-12-23
- [LidarCity: LiDAR Simulation in a Procedurally Generated World](https://arxiv.org/abs/2612.27206) — `arxiv:2612.27206` ｜ frontier 51.7 ｜ 2026-12-16
- [RayLift: Beyond Rank-One Lifting for 3D Occupancy Prediction](https://arxiv.org/abs/2612.26376) — `arxiv:2612.26376` ｜ frontier 51.2 ｜ 2026-12-16
- [IntelX: Autonomous Indoor Exploration via Local Coverage Gain Prediction and Structure-Aware Planning](https://arxiv.org/abs/2612.40651) — `arxiv:2612.40651` ｜ frontier 49.3 ｜ 2026-12-24
- [MapMT: Boosting Label Efficiency of Vectorized HD Map Construction via Semi-Supervised Learning](https://arxiv.org/abs/2612.33195) — `arxiv:2612.33195` ｜ frontier 49.3 ｜ 2026-12-20
- [RoaDSaVe: A Robust Lane Detection Method Based on Validity Borrowing From Reliable Lines](https://arxiv.org/abs/2612.35290) — `arxiv:2612.35290` ｜ frontier 47.6 ｜ 2026-12-21
- [CS-WAM: Conformal Safety-Shielded Latent World-Action Models for Real-Time Out-of-Distribution Autonomous Driving](https://arxiv.org/abs/2612.07204) — `arxiv:2612.07204` ｜ frontier 46.9 ｜ 2026-12-04

<!-- aurora:end -->
