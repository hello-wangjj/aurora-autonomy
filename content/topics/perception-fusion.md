# 感知与多传感器融合

> BEV 表示、占据网络、4D 毫米波、多模态融合、检测与跟踪。
>
> 下方「导读」是人工区，生成器不碰； aurora 锚点内是条目索引生成区，每次 generate 整段重建。

## 导读（人工维护，生成器不碰）

（待写：这个主题的技术脉络、值得追的原因与个人判断。）

<!-- aurora:begin -->

## 主题脉象

共 321 篇 ｜ 前沿分中位 22.4 ｜ 最高 78.1

## 近期条目（按前沿分，前 24）

- [Urban State Representation for Autonomous Mobility: A Survey of Multimodal Perception, Architectures, Datasets, and Benchmarks](https://arxiv.org/abs/2611.28129) — `arxiv:2611.28129` ｜ frontier 78.1 ｜ 2026-11-18
- [Write, Evolve, Read: Streaming Cameras into a Persistent World State for 4D Occupancy Forecasting](https://arxiv.org/abs/2611.30573) — `arxiv:2611.30573` ｜ frontier 77.0 ｜ 2026-11-24 ｜ ▲3
- [AutoE2E: Don't speak - Language free end-to-end autonomy A Real-Time Driving Model for L2++ ADAS and L4 Robotaxis](https://arxiv.org/abs/2611.22374) — `arxiv:2611.22374` ｜ frontier 70.3 ｜ 2026-11-17
- [GridDriver: On-Board BEV-Based Language Planning and Reasoning](https://arxiv.org/abs/2611.21924) — `arxiv:2611.21924` ｜ frontier 64.9 ｜ 2026-11-16
- [3D Open-Vocabulary Detection via Visual Alignment and Generative Captions](https://arxiv.org/abs/2611.26842) — `arxiv:2611.26842` ｜ frontier 64.6 ｜ 2026-11-19
- [ShoWorld: Shape-Faithful Multi-Hypothesis Occupancy World Model](https://arxiv.org/abs/2611.24457) — `arxiv:2611.24457` ｜ frontier 64.5 ｜ 2026-11-18
- [GeoPillars: A Large-Kernel Pillar Detector for Single-Sweep LiDAR Under Point Sparsity, and a Decomposition of Its Gain](https://arxiv.org/abs/2611.25787) — `arxiv:2611.25787` ｜ frontier 61.6 ｜ 2026-11-19
- [Old-School Planners Drive (Sometimes) Better Than Learned Ones](https://arxiv.org/abs/2611.25138) — `arxiv:2611.25138` ｜ frontier 60.8 ｜ 2026-11-18
- [QSRadar: Query-Conditioned Sparse Radar-Camera Fusion for Efficient 3D Object Detection](https://arxiv.org/abs/2611.30023) — `arxiv:2611.30023` ｜ frontier 60.6 ｜ 2026-11-23
- [CoopOcc: Cooperative 3D Semantic Occupancy Perception via Multi-Agent and Cross-Modal Fusion](https://arxiv.org/abs/2611.28710) — `arxiv:2611.28710` ｜ frontier 59.9 ｜ 2026-11-21
- [Freeforward4d: Annotation-free feed-forward 4d reconstruction of driving scenes](https://arxiv.org/abs/2611.24007) — `arxiv:2611.24007` ｜ frontier 59.5 ｜ 2026-11-18
- [ViDiHand2: Unifying Video Diffusion Priors and Hand Geometry for 3D Hand Motion Reconstruction in the Wild](https://arxiv.org/abs/2611.30597) — `arxiv:2611.30597` ｜ frontier 56.1 ｜ 2026-11-24 ｜ ▲19
- [IGRecon4D: Dynamic-Object-Aware Feed-Forward Reconstruction of Driving Scenes](https://arxiv.org/abs/2611.21126) — `arxiv:2611.21126` ｜ frontier 55.4 ｜ 2026-11-16
- [GeoFusion: An Uncertain Machine Learning Framework for Sensor Fusion](https://arxiv.org/abs/2611.29510) — `arxiv:2611.29510` ｜ frontier 54.5 ｜ 2026-11-22
- [BirdDreams: Joint Perspective and BEV Video Generation for a Plausible, Reactive Driving World Model](https://arxiv.org/abs/2611.14815) — `arxiv:2611.14815` ｜ frontier 53.9 ｜ 2026-11-10 ｜ ▲39
- [Constraint-Preserving Quantum Circuit Compilation for Graph Independent Sets via Persistent Occupancy Encoding](https://arxiv.org/abs/2611.29313) — `arxiv:2611.29313` ｜ frontier 53.7 ｜ 2026-11-22
- [Route-Time Conflict Maps for Cooperative End-to-End Autonomous Driving](https://arxiv.org/abs/2611.13494) — `arxiv:2611.13494` ｜ frontier 52.7 ｜ 2026-11-10
- [GaussianMamba: Geometric and Relational State Space Scanning of 3D Gaussian Primitives](https://arxiv.org/abs/2611.22742) — `arxiv:2611.22742` ｜ frontier 52.6 ｜ 2026-11-17
- [QFT-Based Hybrid PointNet-Quantum Neural Networks for LiDAR Point-Cloud Classification](https://arxiv.org/abs/2611.25578) — `arxiv:2611.25578` ｜ frontier 52.5 ｜ 2026-11-19
- [Look Only Where You Plan for Real-Time End-to-End Urban Driving](https://arxiv.org/abs/2611.10264) — `arxiv:2611.10264` ｜ frontier 52.4 ｜ 2026-11-06
- [Multi-Sensor Fusion for False-Alarm Reduction by Timed Electromechanical Corroboration](https://arxiv.org/abs/2611.29025) — `arxiv:2611.29025` ｜ frontier 52.2 ｜ 2026-11-21
- [PepDeTech: Anonymous Occupancy Monitoring on a Battery-Powered 2.3k-Zone dToF LiDAR Node with On-Chip Processing and Bluetooth LE Reporting](https://arxiv.org/abs/2611.27304) — `arxiv:2611.27304` ｜ frontier 52.1 ｜ 2026-11-20
- [GHySSeg: Real-Time Geometric Ground and Road Segmentation for Hybrid Solid-State LiDAR](https://arxiv.org/abs/2611.21507) — `arxiv:2611.21507` ｜ frontier 51.4 ｜ 2026-11-16
- [Plan4D: Generative Plannable 4D Worlds](https://arxiv.org/abs/2611.26516) — `arxiv:2611.26516` ｜ frontier 51.1 ｜ 2026-11-19

<!-- aurora:end -->
