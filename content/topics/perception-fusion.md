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

共 553 篇 ｜ 前沿分中位 21.2 ｜ 最高 81.8

## 近期条目（按前沿分，前 24）

- [OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving](https://arxiv.org/abs/2612.46525) — `arxiv:2612.46525` ｜ frontier 81.8 ｜ 2026-12-29
- [Towards Generalizable and Explainable End-to-End Sensor Self-Calibration for Safer Vehicle Perception](https://arxiv.org/abs/2612.49116) — `arxiv:2612.49116` ｜ frontier 81.5 ｜ 2026-12-30
- [SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving](https://arxiv.org/abs/2612.46121) — `arxiv:2612.46121` ｜ frontier 81.1 ｜ 2026-12-29
- [PHAME: Polar Hierarchical Adaptive Multi-task Encoder for Joint 3D Detection and Occupancy Prediction](https://arxiv.org/abs/2612.50817) — `arxiv:2612.50817` ｜ frontier 79.7 ｜ 2026-12-31
- [ESD: Beyond Data and Model Scaling for Embodied Self-Driving](https://arxiv.org/abs/2612.48132) — `arxiv:2612.48132` ｜ frontier 75.9 ｜ 2026-12-30
- [Rethinking 4D Occupancy Forecasting as Structured Scene Evolution](https://arxiv.org/abs/2612.47956) — `arxiv:2612.47956` ｜ frontier 75.6 ｜ 2026-12-30
- [GraphWorld: Motion-Attributed Relational Graphs for 4D Occupancy Forecasting](https://arxiv.org/abs/2612.48192) — `arxiv:2612.48192` ｜ frontier 66.6 ｜ 2026-12-30
- [DAP-R2: Autoregressive Driving Policies via Reinforcement Learning and Test-Time Reflection](https://arxiv.org/abs/2612.43249) — `arxiv:2612.43249` ｜ frontier 66.4 ｜ 2026-12-27
- [RVWNet: Range-View Wavelet Networks for LiDAR Semantic Segmentation](https://arxiv.org/abs/2612.47798) — `arxiv:2612.47798` ｜ frontier 65.9 ｜ 2026-12-30
- [How Much Context Do 3D Object Detectors Need? An Oracle-Based Sensitivity Analysis](https://arxiv.org/abs/2612.45651) — `arxiv:2612.45651` ｜ frontier 62.0 ｜ 2026-12-28
- [Mamba4RIO: Learned 4D Radar-Inertial Odometry with Selective State Space Models](https://arxiv.org/abs/2612.50892) — `arxiv:2612.50892` ｜ frontier 61.6 ｜ 2026-12-31
- [AppiaDet: A Deployable Drivable Area Detection Network with Interpretable Geometric Feature Transformation and Infusion](https://arxiv.org/abs/2612.47790) — `arxiv:2612.47790` ｜ frontier 61.5 ｜ 2026-12-30
- [GeoAct: Queryable Geometric Representations for Autonomous Driving](https://arxiv.org/abs/2612.44652) — `arxiv:2612.44652` ｜ frontier 61.1 ｜ 2026-12-28
- [From Completions to Concurrency: Rethinking Host I/O for High-Bandwidth Flash](https://arxiv.org/abs/2612.44770) — `arxiv:2612.44770` ｜ frontier 60.7 ｜ 2026-12-28
- [SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving](https://arxiv.org/abs/2612.40291) — `arxiv:2612.40291` ｜ frontier 59.1 ｜ 2026-12-24
- [DriveWeave: Feed-Forward Dynamic Scene Geometry for Autonomous Driving](https://arxiv.org/abs/2612.48186) — `arxiv:2612.48186` ｜ frontier 57.9 ｜ 2026-12-30
- [How Collision-Aware Multi-UAV Coordination Influences Operational Performance](https://arxiv.org/abs/2612.48270) — `arxiv:2612.48270` ｜ frontier 57.4 ｜ 2026-12-30
- [ST-Planner: A Reliable and Efficient Spatiotemporal Local Planner for Unmanned Ground Vehicles in Dynamic Environments](https://arxiv.org/abs/2612.48026) — `arxiv:2612.48026` ｜ frontier 57.0 ｜ 2026-12-30
- [GeoAuto: Output-Level Geometry Supervision for Driving VLAs](https://arxiv.org/abs/2612.15210) — `arxiv:2612.15210` ｜ frontier 57.0 ｜ 2026-12-09
- [SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving](https://arxiv.org/abs/2612.29704) — `arxiv:2612.29704` ｜ frontier 56.9 ｜ 2026-12-17
- [VeroDepth: From Feature Fusion to Multi-Scale Belief Verification for Radar-Camera Depth Estimation](https://arxiv.org/abs/2612.45033) — `arxiv:2612.45033` ｜ frontier 56.7 ｜ 2026-12-28
- [End-to-End Driving via Decoupled Camera-LiDAR World Modeling](https://arxiv.org/abs/2612.28093) — `arxiv:2612.28093` ｜ frontier 56.1 ｜ 2026-12-17
- [Radar2Cam: 4D-Radar-to-Camera Image Generation with Detector Consistency and Camera-Plane Radar Tokens](https://arxiv.org/abs/2612.50074) — `arxiv:2612.50074` ｜ frontier 56.0 ｜ 2026-12-31
- [Anchor-TDF: Coupling Temporal-Difference Flows through Discrete Occupancy](https://arxiv.org/abs/2612.45045) — `arxiv:2612.45045` ｜ frontier 53.2 ｜ 2026-12-28

<!-- aurora:end -->
