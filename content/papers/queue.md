# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

<!-- aurora:begin -->

## 待精读（127 篇）

### 端到端与世界模型（60 篇）

- [ ] **arxiv:2612.50734** — PolarFlow: World-Guided Reinforcement Learning via Attraction and Repulsion for One-Step Driving Policies（relevance 85.2）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory、reinforcement learning ｜ frontier 83.9 ｜ 2026-12-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.50734` → paper-analyzer 精读
- [ ] **arxiv:2612.46121** — SimpleAD: Exploring Temporal Modeling in Scene-Centric End-to-End Autonomous Driving（relevance 84.3）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory ｜ frontier 81.1 ｜ 2026-12-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.46121` → paper-analyzer 精读
- [ ] **arxiv:2612.34776** — AutoRSI: Recursive Self-Improvement for End-to-End Autonomous Driving（relevance 83.4）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 44.6 ｜ 2026-12-21 ｜ 代码 ✓ https://github.com/NoctYang/AutoRSI
  动作：`python -m src.pipeline fetch arxiv:2612.34776` → paper-analyzer 精读
- [ ] **arxiv:2612.43201** — MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving（relevance 80.9）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 69.7 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.43201` → paper-analyzer 精读
- [ ] **arxiv:2612.46016** — Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation（relevance 80.4）
  命中：vision-language-action、vla、trajectory、imitation learning ｜ frontier 68.0 ｜ 2026-12-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.46016` → paper-analyzer 精读
- [ ] **arxiv:2604.00813** — DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 33.4 ｜ 2026-04-01 ｜ 代码 ✓ https://github.com/wzzheng/LDM
  动作：`python -m src.pipeline fetch arxiv:2604.00813` → paper-analyzer 精读
- [ ] **arxiv:2604.09059** — Learning Vision-Language-Action World Models for Autonomous Driving（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、world model、planning、trajectory、reinforcement learning ｜ frontier 33.4 ｜ 2026-04-10 ｜ 代码 ✓ https://github.com/eliahuhorwitz/Academic-project-page-template
  动作：`python -m src.pipeline fetch arxiv:2604.09059` → paper-analyzer 精读
- [ ] **arxiv:2612.46243** — AlterVLA: A Vision-Language-Action Model with Latent Temporal Change Prediction for Autonomous Driving（relevance 79.0）
  命中：vision-language-action、planning、trajectory、reinforcement learning ｜ frontier 63.2 ｜ 2026-12-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.46243` → paper-analyzer 精读
- [ ] **arxiv:2512.16760** — Vision-Language-Action Models for Autonomous Driving: Past, Present, and Future（relevance 78.8）
  命中：vision-language-action、vla、driving policy、planning ｜ frontier 29.3 ｜ 2025-12-18 ｜ 代码 ✓ https://github.com/worldbench/awesome-vla-for-ad
  动作：`python -m src.pipeline fetch arxiv:2512.16760` → paper-analyzer 精读
- [ ] **arxiv:2603.25740** — Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving（relevance 78.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 29.3 ｜ 2026-03-26 ｜ 代码 ✓ https://github.com/tasl-lab/DMW
  动作：`python -m src.pipeline fetch arxiv:2603.25740` → paper-analyzer 精读
- [ ] **arxiv:2610.10390** — Explicit Geometric Chain-of-Thought for Vision-Language-Action in Autonomous Driving（relevance 78.3）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 27.6 ｜ 2026-10-07 ｜ 代码 ✓ https://github.com/TabGuigui/GeoCoTDrive
  动作：`python -m src.pipeline fetch arxiv:2610.10390` → paper-analyzer 精读
- [ ] **arxiv:2512.13636** — MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning（relevance 77.6）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2025-12-15 ｜ 代码 ✓ https://github.com/xiaomi-mlab/MindDrive
  动作：`python -m src.pipeline fetch arxiv:2512.13636` → paper-analyzer 精读
- [ ] **arxiv:2601.22032** — Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving（relevance 77.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-01-29 ｜ 代码 ✓ https://github.com/linhanwang/Drive-JEPA
  动作：`python -m src.pipeline fetch arxiv:2601.22032` → paper-analyzer 精读
- [ ] **pi:28qUA2bSe5** — AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning（relevance 77.6）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 42.0 ｜ 2026-03-02 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2612.15210** — GeoAuto: Output-Level Geometry Supervision for Driving VLAs（relevance 77.1）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 57.0 ｜ 2026-12-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.15210` → paper-analyzer 精读
- [ ] **arxiv:2612.29704** — SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving（relevance 77.1）
  命中：end-to-end driving、world model、planning、trajectory、reinforcement learning ｜ frontier 56.9 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29704` → paper-analyzer 精读
- [ ] **arxiv:2612.38396** — Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation（relevance 77.0）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 56.6 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.38396` → paper-analyzer 精读
- [ ] **arxiv:2612.44465** — CAPO: Real-World Reinforcement Learning for VLA via Corrective Adjoint Policy Optimization（relevance 76.6）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 55.2 ｜ 2026-12-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.44465` → paper-analyzer 精读
- [ ] **arxiv:2608.07468** — SimWAM: A Simple World Action Model for End-to-End Autonomous Driving（relevance 76.4）
  命中：end-to-end autonomous、planning、trajectory、reinforcement learning ｜ frontier 21.3 ｜ 2026-08-07 ｜ 代码 ✓ https://github.com/H-EmbodVis/SimWAM
  动作：`python -m src.pipeline fetch arxiv:2608.07468` → paper-analyzer 精读
- [ ] **arxiv:2612.38559** — ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving（relevance 75.7）
  命中：vision-language-action、driving policy、planning、trajectory ｜ frontier 52.4 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.38559` → paper-analyzer 精读
- [ ] **arxiv:2612.28074** — UniPLM: Unified Physical Language Model for Autonomous Driving（relevance 75.3）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 51.1 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28074` → paper-analyzer 精读
- [ ] **pi:cvpr2026-yang-drivemoe-mixture-of-experts-for-vision-language-action-model-in-end-to-end-autonomous-8062a7e5** — DriveMoE: Mixture-of-Experts for Vision-Language-Action Model in End-to-End Autonomous Driving（relevance 75.0）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 33.4 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2612.30158** — Harnessing Frontier Models for Closed-Loop Driving（relevance 74.4）
  命中：vision-language-action、driving policy、trajectory、reinforcement learning ｜ frontier 48.1 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.30158` → paper-analyzer 精读
- [ ] **arxiv:2612.30211** — R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs（relevance 74.4）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 48.1 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.30211` → paper-analyzer 精读
- [ ] **arxiv:2612.35707** — RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs（relevance 73.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 44.4 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.35707` → paper-analyzer 精读
- [ ] **arxiv:2611.02076** — Scene-Adaptive Readout and Decoding in Diffusion Driving VLAs（relevance 72.6）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 42.1 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02076` → paper-analyzer 精读
- [ ] **pi:CAz7UGRdLs** — Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)（relevance 72.6）
  命中：end-to-end autonomous、world model、planning、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2026-03-05 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.26299** — ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model（relevance 72.4）
  命中：end-to-end autonomous、world model、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 41.3 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26299` → paper-analyzer 精读
- [ ] **arxiv:2612.17896** — MCL-VLA: Multiple Choice Driving with Vision-Language-Action Models（relevance 72.0）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 40.0 ｜ 2026-12-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17896` → paper-analyzer 精读
- [ ] **arxiv:2612.03194** — PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving（relevance 71.8）
  命中：end-to-end autonomous、planning、trajectory、imitation learning ｜ frontier 39.3 ｜ 2026-12-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.03194` → paper-analyzer 精读
- [ ] **arxiv:2612.22782** — KKT-Inspired Learning for Balancing Safety and Progress in Driving Planners（relevance 71.8）
  命中：end-to-end driving、planning、trajectory、imitation learning ｜ frontier 39.2 ｜ 2026-12-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.22782` → paper-analyzer 精读
- [ ] **arxiv:2612.24279** — Agent-Guided Ensemble Planning: nuReasoning Challenge 2026 1st Place Solution（relevance 71.8）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 39.5 ｜ 2026-12-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.24279` → paper-analyzer 精读
- [ ] **arxiv:2612.04922** — Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA（relevance 71.7）
  命中：vision-language-action、vla、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 39.1 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.04922` → paper-analyzer 精读
- [ ] **arxiv:2612.01806** — Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs（relevance 71.5）
  命中：vision-language-action、vla、driving policy、planning、trajectory ｜ frontier 38.3 ｜ 2026-12-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.01806` → paper-analyzer 精读
- [ ] **arxiv:2605.31271** — DriveMA: Driving Vision-Language-Action Models with verifiable Meta-Actions（relevance 71.4）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 38.0 ｜ 2026-05-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.31271` → paper-analyzer 精读
- [ ] **arxiv:2611.15360** — CARE-Drive: Coupled Alternating Refinement for Ego-trajectories（relevance 71.4）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory、imitation learning ｜ frontier 37.9 ｜ 2026-11-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.15360` → paper-analyzer 精读
- [ ] **arxiv:2612.39173** — DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models（relevance 71.4）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 38.0 ｜ 2026-12-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.39173` → paper-analyzer 精读
- [ ] **arxiv:2611.02526** — INTERACT: Learning Interaction-Aware World Dynamics from Driving Videos for Autonomous Driving（relevance 71.3）
  命中：end-to-end driving、world model、planning、trajectory ｜ frontier 37.7 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02526` → paper-analyzer 精读
- [ ] **arxiv:2611.38619** — InterScenes: A Multimodal Interaction-Evolution Dataset for VLA Evaluation and Safety Validation in Automated Driving（relevance 71.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 37.7 ｜ 2026-11-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.38619` → paper-analyzer 精读
- [ ] **arxiv:2609.32681** — RCVLA: 4D Radar-Grounded Semantic Reasoning and Trajectory Arbitration for Autonomous Driving（relevance 71.1）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 36.9 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32681` → paper-analyzer 精读
- [ ] **arxiv:2610.17688** — OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching（relevance 71.1）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 37.1 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17688` → paper-analyzer 精读
- [ ] **arxiv:2610.20609** — SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving（relevance 71.0）
  命中：end-to-end autonomous、vision-language-action、vla、world model ｜ frontier 36.5 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20609` → paper-analyzer 精读
- [ ] **arxiv:2611.30511** — AXE: AlpaSim E2E Closed Loop Challenge Technical Report（relevance 70.9）
  命中：planning、trajectory、imitation learning、reinforcement learning ｜ frontier 36.2 ｜ 2026-11-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.30511` → paper-analyzer 精读
- [ ] **arxiv:2612.17955** — Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving（relevance 70.7）
  命中：end-to-end driving、vla、driving policy、reinforcement learning ｜ frontier 35.7 ｜ 2026-12-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17955` → paper-analyzer 精读
- [ ] **arxiv:2612.28879** — Native-RUA: Learning to Use Robots Beyond Action Policies（relevance 70.4）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 34.8 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28879` → paper-analyzer 精读
- [ ] **arxiv:2611.22880** — Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving（relevance 70.3）
  命中：end-to-end autonomous、vision-language-action、vla、world model、planning、trajectory、reinforcement learning ｜ frontier 34.3 ｜ 2026-11-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.22880` → paper-analyzer 精读
- [ ] **arxiv:2612.06431** — $Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation（relevance 70.3）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 34.4 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.06431` → paper-analyzer 精读
- [ ] **arxiv:2611.13494** — Route-Time Conflict Maps for Cooperative End-to-End Autonomous Driving（relevance 70.2）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 34.0 ｜ 2026-11-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.13494` → paper-analyzer 精读
- [ ] **arxiv:2612.02720** — Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving（relevance 70.2）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 34.1 ｜ 2026-12-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.02720` → paper-analyzer 精读
- [ ] **arxiv:2611.40897** — GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models（relevance 70.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 33.5 ｜ 2026-11-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.40897` → paper-analyzer 精读
- [ ] **arxiv:2603.01928** — LaST-VLA: Thinking in Latent Spatio-Temporal Space for Vision-Language-Action in Autonomous Driving（经典）（relevance 69.6）
  命中：vision-language-action、vla、world model、planning、trajectory、reinforcement learning ｜ frontier 31.9 ｜ 2026-03-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2603.01928` → paper-analyzer 精读
- [ ] **arxiv:2206.08129** — Trajectory-guided Control Prediction for End-to-end Autonomous Driving: A Simple yet Strong Baseline（经典）（relevance 51.9）
  命中：end-to-end autonomous、planning、trajectory ｜ frontier 23.1 ｜ 2022-06-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2206.08129` → paper-analyzer 精读
- [ ] **arxiv:2312.14150** — DriveLM: Driving with Graph Visual Question Answering（经典）（relevance 51.9）
  命中：end-to-end driving、end-to-end autonomous、planning ｜ frontier 23.1 ｜ 2023-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2312.14150` → paper-analyzer 精读
- [ ] **arxiv:2307.15818** — RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control（经典）（relevance 50.4）
  命中：vision-language-action、vla、trajectory ｜ frontier 18.1 ｜ 2023-07-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2307.15818` → paper-analyzer 精读
- [ ] **arxiv:2303.12077** — VAD: Vectorized Scene Representation for Efficient Autonomous Driving（经典）（relevance 38.4）
  命中：planning、trajectory ｜ frontier 28.1 ｜ 2023-03-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2303.12077` → paper-analyzer 精读
- [ ] **arxiv:1711.03938** — CARLA: An Open Urban Driving Simulator（经典）（relevance 36.9）
  命中：imitation learning、reinforcement learning ｜ frontier 23.1 ｜ 2017-11-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:1711.03938` → paper-analyzer 精读
- [ ] **arxiv:2309.09777** — DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving（经典）（relevance 36.9）
  命中：world model、driving policy ｜ frontier 23.1 ｜ 2023-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2309.09777` → paper-analyzer 精读
- [ ] **arxiv:2402.12289** — DriveVLM: The Convergence of Autonomous Driving and Large Vision-Language Models（经典）（relevance 20.8）
  命中：planning ｜ frontier 19.4 ｜ 2024-02-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2402.12289` → paper-analyzer 精读
- [ ] **arxiv:2212.10156** — Planning-oriented Autonomous Driving（经典）（relevance 19.3）
  命中：planning ｜ frontier 14.4 ｜ 2022-12-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2212.10156` → paper-analyzer 精读
- [ ] **arxiv:2309.17080** — GAIA-1: A Generative World Model for Autonomous Driving（经典）（relevance 17.8）
  命中：world model ｜ frontier 9.4 ｜ 2023-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2309.17080` → paper-analyzer 精读

### 闭环评测 / 仿真 / 数据集（33 篇）

- [ ] **arxiv:2612.47804** — StreetWorld: A Photorealistic Closed-Loop Simulator for Benchmarking Autonomous Driving（relevance 81.3）
  命中：closed-loop、open-loop、benchmark、simulation、evaluation ｜ frontier 70.9 ｜ 2026-12-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.47804` → paper-analyzer 精读
- [ ] **arxiv:2612.49912** — Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving（relevance 80.8）
  命中：closed-loop、benchmark、simulation、dataset ｜ frontier 69.5 ｜ 2026-12-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.49912` → paper-analyzer 精读
- [ ] **arxiv:2604.17915** — OneDrive: Unified Multi-Paradigm Driving with Vision-Language-Action Models（relevance 80.0）
  命中：closed-loop、open-loop、navsim、benchmark、evaluation ｜ frontier 33.4 ｜ 2026-04-20 ｜ 代码 ✓ https://github.com/Z1zyw/OneDrive
  动作：`python -m src.pipeline fetch arxiv:2604.17915` → paper-analyzer 精读
- [ ] **arxiv:2606.19641** — Scaling Self-Play for End-to-End Driving（relevance 79.0）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real、dataset ｜ frontier 29.9 ｜ 2026-06-17 ｜ 代码 ✓ https://github.com/montrealrobotics/gigapixel
  动作：`python -m src.pipeline fetch arxiv:2606.19641` → paper-analyzer 精读
- [ ] **arxiv:2612.40879** — Applications of world models in autonomous driving（relevance 76.5）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 54.9 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40879` → paper-analyzer 精读
- [ ] **arxiv:2612.31680** — Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation（relevance 74.9）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 49.6 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.31680` → paper-analyzer 精读
- [ ] **arxiv:2612.29585** — Measuring the Model, Not the Drive: How Well Do Open-Loop Metrics Predict Closed-Loop Driving Robustness under Visual Degradations?（relevance 74.2）
  命中：closed-loop、open-loop、carla、evaluation ｜ frontier 47.5 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29585` → paper-analyzer 精读
- [ ] **arxiv:2611.28129** — Urban State Representation for Autonomous Mobility: A Survey of Multimodal Perception, Architectures, Datasets, and Benchmarks（relevance 73.8）
  命中：benchmark、sim-to-real、dataset、evaluation ｜ frontier 45.9 ｜ 2026-11-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.28129` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xu-wod-e2e-waymo-open-dataset-for-end-to-end-driving-in-challenging-long-tail-d8dec2e9** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 72.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-lu-activead-planning-oriented-active-learning-for-end-to-end-autonomous-driving-33fe58f1** — ActiveAD: Planning-Oriented Active Learning for End-to-End Autonomous Driving（relevance 72.6）
  命中：closed-loop、open-loop、carla、dataset、evaluation ｜ frontier 25.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2612.17071** — DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation（relevance 72.1）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 40.3 ｜ 2026-12-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17071` → paper-analyzer 精读
- [ ] **arxiv:2612.24126** — NavHumans: Safety-Critical Pedestrian Scenarios for Post-Training and Closed-Loop Evaluation（relevance 72.0）
  命中：closed-loop、navsim、benchmark、simulation、evaluation ｜ frontier 40.0 ｜ 2026-12-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.24126` → paper-analyzer 精读
- [ ] **arxiv:2612.34004** — EmbodiGrade: Benchmarking Embodied Generalization from Lab Skills to Real-World Works（relevance 72.0）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 39.9 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.34004` → paper-analyzer 精读
- [ ] **arxiv:2611.23813** — SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving（relevance 71.8）
  命中：closed-loop、open-loop、navsim、benchmark ｜ frontier 39.4 ｜ 2026-11-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.23813` → paper-analyzer 精读
- [ ] **arxiv:2612.29367** — DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies（relevance 71.6）
  命中：closed-loop、open-loop、benchmark、evaluation ｜ frontier 38.6 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29367` → paper-analyzer 精读
- [ ] **arxiv:2612.29683** — When Signs Give the Orders: A Security Analysis of Tool Hijacking by Indirect Prompt Injection in Agentic Autonomous Driving（relevance 71.5）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 38.2 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29683` → paper-analyzer 精读
- [ ] **arxiv:2612.40954** — From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf（relevance 71.4）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 38.0 ｜ 2026-12-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40954` → paper-analyzer 精读
- [ ] **arxiv:2611.10264** — Look Only Where You Plan for Real-Time End-to-End Urban Driving（relevance 71.2）
  命中：closed-loop、open-loop、navsim、evaluation ｜ frontier 37.4 ｜ 2026-11-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.10264` → paper-analyzer 精读
- [ ] **arxiv:2611.36881** — WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors（relevance 71.2）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 37.3 ｜ 2026-11-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.36881` → paper-analyzer 精读
- [ ] **arxiv:2612.12009** — Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving（relevance 71.2）
  命中：closed-loop、open-loop、simulation、evaluation ｜ frontier 37.5 ｜ 2026-12-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.12009` → paper-analyzer 精读
- [ ] **arxiv:2610.11583** — SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving（relevance 71.1）
  命中：closed-loop、open-loop、navsim、benchmark、simulation、evaluation ｜ frontier 37.0 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11583` → paper-analyzer 精读
- [ ] **arxiv:2612.28604** — Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation（relevance 70.9）
  命中：closed-loop、benchmark、simulation、scenario generation ｜ frontier 36.4 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28604` → paper-analyzer 精读
- [ ] **arxiv:2611.22374** — AutoE2E: Don't speak - Language free end-to-end autonomy for L2++ ADAS and L4 Robotaxis（relevance 70.5）
  命中：closed-loop、open-loop、benchmark、evaluation ｜ frontier 34.9 ｜ 2026-11-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.22374` → paper-analyzer 精读
- [ ] **arxiv:2611.20107** — SAFER: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving（relevance 70.4）
  命中：closed-loop、carla、simulation、evaluation ｜ frontier 34.7 ｜ 2026-11-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.20107` → paper-analyzer 精读
- [ ] **arxiv:2611.21924** — GridDriver: On-Board BEV-Based Language Planning and Reasoning（relevance 70.4）
  命中：open-loop、navsim、benchmark、evaluation ｜ frontier 34.8 ｜ 2026-11-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.21924` → paper-analyzer 精读
- [ ] **arxiv:2606.12396** — VLGA: Vision-Language-Geometry-Action Models for Autonomous Driving（relevance 70.2）
  命中：closed-loop、open-loop、dataset、evaluation ｜ frontier 33.9 ｜ 2026-06-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2606.12396` → paper-analyzer 精读
- [ ] **arxiv:2612.02878** — Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation（relevance 70.2）
  命中：closed-loop、carla、benchmark、simulation、scenario generation ｜ frontier 34.1 ｜ 2026-12-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.02878` → paper-analyzer 精读
- [ ] **pi:0MXUkBmm09** — Embodied Cognition Augmented End2End Autonomous Driving（relevance 70.2）
  命中：closed-loop、open-loop、dataset、evaluation ｜ frontier 17.3 ｜ 2026-03-03 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-feng-an-instance-centric-panoptic-occupancy-prediction-benchmark-for-autonomous-driving-eba3a0e0** — An Instance-Centric Panoptic Occupancy Prediction Benchmark for Autonomous Driving（relevance 70.2）
  命中：carla、benchmark、dataset、evaluation ｜ frontier 17.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-guo-drivevln-towards-mapless-vision-and-language-navigation-in-autonomous-driving-d3f70d66** — DriveVLN: Towards Mapless Vision-and-Language Navigation in Autonomous Driving（relevance 70.2）
  命中：closed-loop、carla、simulation、evaluation ｜ frontier 17.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:yDmb7xAfeb** — World-In-World: World Models in a Closed-Loop World（relevance 70.2）
  命中：closed-loop、open-loop、benchmark、evaluation ｜ frontier 17.3 ｜ 2026-03-05 ｜ venue ICLR 2026 Oral
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2402.13243** — VADv2: End-to-End Vectorized Autonomous Driving via Probabilistic Planning（经典）（relevance 68.2）
  命中：closed-loop、navsim、carla、benchmark、evaluation ｜ frontier 27.5 ｜ 2024-02-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2402.13243` → paper-analyzer 精读
- [ ] **arxiv:2207.14024** — Safety-Enhanced Autonomous Driving Using Interpretable Sensor Fusion Transformer（经典）（relevance 37.1）
  命中：carla、benchmark ｜ frontier 23.8 ｜ 2022-07-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2207.14024` → paper-analyzer 精读

### 4D 毫米波与多传感融合（23 篇）

- [ ] **arxiv:2612.42403** — RaTrack2: Revisiting Moving Object Detection and Tracking with 4D Radar Point Cloud（relevance 73.3）
  命中：radar、4d radar、data association、point cloud、radar point cloud ｜ frontier 44.4 ｜ 2026-12-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.42403` → paper-analyzer 精读
- [ ] **arxiv:2612.29900** — ViRaD: Learning 4D Radar Semantics from Vision Foundation Model with Geometric Consistency（relevance 70.2）
  命中：radar、4d radar、point cloud、radar point cloud ｜ frontier 34.1 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29900` → paper-analyzer 精读
- [ ] **pi:cvpr2026-qiu-rpgfusion-4d-radar-prior-guided-multi-modal-fusion-for-3d-detection-23388b63** — RPGFusion: 4D Radar Prior-Guided Multi-Modal Fusion for 3D Detection（relevance 70.0）
  命中：radar、4d radar、sensor fusion、radar-camera、point cloud ｜ frontier 16.7 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-xia-r4det-4d-radar-camera-fusion-for-high-performance-3d-object-detection-6a644bcd** — R4Det: 4D Radar-Camera Fusion for High-Performance 3D Object Detection（relevance 69.0）
  命中：radar、4d radar、radar-camera、point cloud、radar point cloud ｜ frontier 13.2 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2604.04797** — Multi-Modal Sensor Fusion using Hybrid Attention for Autonomous Driving（relevance 66.4）
  命中：radar、4d radar、sensor fusion、radar-camera ｜ frontier 21.3 ｜ 2026-04-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2604.04797` → paper-analyzer 精读
- [ ] **arxiv:2610.16012** — Adversarial Robustness of Camera-Radar Sensor Fusion for Autonomous Driving（relevance 65.7）
  命中：radar、radar fusion、sensor fusion、camera-radar、multi-sensor ｜ frontier 18.9 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16012` → paper-analyzer 精读
- [ ] **arxiv:2611.30023** — QSRadar: Query-Conditioned Sparse Radar-Camera Fusion for Efficient 3D Object Detection（relevance 65.0）
  命中：radar、4d radar、radar fusion、radar-camera ｜ frontier 16.5 ｜ 2026-11-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.30023` → paper-analyzer 精读
- [ ] **arxiv:2612.15153** — RFspkSSM: Spiking State Space Models for Efficient Radar Target Recognition（relevance 64.6）
  命中：radar、mmwave、fmcw、point cloud ｜ frontier 15.5 ｜ 2026-12-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.15153` → paper-analyzer 精读
- [ ] **arxiv:2611.02992** — MS-DOTT: A Multi-Modal Dataset for Off-Road Traversability Estimation（relevance 64.4）
  命中：radar、4d radar、sensor fusion、multi-sensor ｜ frontier 14.6 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02992` → paper-analyzer 精读
- [ ] **arxiv:2612.10279** — Temporally Enhanced Global 3D Human Pose Estimation from Radar Point Clouds（relevance 64.3）
  命中：radar、mmwave、point cloud、radar point cloud ｜ frontier 14.5 ｜ 2026-12-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.10279` → paper-analyzer 精读
- [ ] **arxiv:2511.12117** — RadarMP: Motion Perception for 4D mmWave Radar in Autonomous Driving（relevance 64.1）
  命中：radar、mmwave、point cloud、radar point cloud ｜ frontier 13.8 ｜ 2025-11-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.12117` → paper-analyzer 精读
- [ ] **arxiv:2609.24151** — STAR: Scene- and Task-Aware 4D Radar Preprocessing Towards End-to-End Cognitive Radar（relevance 64.1）
  命中：radar、4d radar、cfar、point cloud ｜ frontier 13.8 ｜ 2026-09-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.24151` → paper-analyzer 精读
- [ ] **arxiv:2601.21454** — 4D-CAAL: 4D Radar-Camera Calibration and Auto-Labeling for Autonomous Driving（relevance 64.0）
  命中：radar、4d radar、radar-camera、point cloud、extrinsic calibration、radar point cloud ｜ frontier 13.2 ｜ 2026-01-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2601.21454` → paper-analyzer 精读
- [ ] **arxiv:2512.14235** — 4D-RaDiff: Latent Point Diffusion for 4D Radar Point Cloud Generation（relevance 63.8）
  命中：radar、4d radar、point cloud、radar point cloud ｜ frontier 12.7 ｜ 2025-12-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2512.14235` → paper-analyzer 精读
- [ ] **arxiv:2609.18542** — Accuracy- and Real-Time-Aware 4D Radar Preprocessing for Autonomous Driving Perception Systems（relevance 63.8）
  命中：radar、4d radar、point cloud、radar point cloud ｜ frontier 12.7 ｜ 2026-09-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.18542` → paper-analyzer 精读
- [ ] **arxiv:2612.50892** — Mamba4RIO: Learned 4D Radar-Inertial Odometry with Selective State Space Models（relevance 63.5）
  命中：radar、4d radar、point cloud ｜ frontier 61.6 ｜ 2026-12-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.50892` → paper-analyzer 精读
- [ ] **arxiv:2612.03962** — Occam's Radar: Relaxed Spectral Point Clouds for Unified Radar Perception（relevance 63.4）
  命中：radar、cfar、range-doppler、point cloud、radar point cloud ｜ frontier 11.4 ｜ 2026-12-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.03962` → paper-analyzer 精读
- [ ] **arxiv:2611.02147** — Refining Roadside 4D Radar Vehicle Classification Using Point-Cloud Dispersion（relevance 63.1）
  命中：radar、4d radar、radar fusion、camera-radar、multi-sensor、point cloud、radar point cloud ｜ frontier 10.2 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02147` → paper-analyzer 精读
- [ ] **arxiv:2609.39098** — DiFF: Doppler-informed Flow Matching for Human Motion Flow（relevance 62.8）
  命中：radar、4d radar、mmwave、point cloud、radar point cloud ｜ frontier 9.5 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39098` → paper-analyzer 精读
- [ ] **arxiv:2611.21162** — DRaGAN: Dynamic Graph Attention Network for Multi-Radar Point Cloud Encoding in Automotive Radar Perception（relevance 62.1）
  命中：radar、multi-radar、point cloud、radar point cloud ｜ frontier 6.9 ｜ 2026-11-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.21162` → paper-analyzer 精读
- [ ] **arxiv:2611.08342** — 4D Point Splatting for mmWave Radar Micro-Doppler Differentiable Rendering（relevance 61.7）
  命中：radar、mmwave、range-doppler、micro-doppler ｜ frontier 5.8 ｜ 2026-11-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.08342` → paper-analyzer 精读
- [ ] **arxiv:2610.33504** — FreqPKC: Frequency-Aware PeakConv for Radar Semantic Segmentation（relevance 61.6）
  命中：radar、mmwave、cfar、range-doppler ｜ frontier 5.5 ｜ 2026-10-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.33504` → paper-analyzer 精读
- [ ] **arxiv:2609.27346** — Reflection-Aware Reasoning for Non-Line-of-Sight Pedestrian Localization（relevance 61.5）
  命中：radar、point cloud、multipath、radar point cloud ｜ frontier 5.1 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27346` → paper-analyzer 精读

### BEV / 占据网络与检测（11 篇）

- [ ] **arxiv:2612.50817** — PHAME: Polar Hierarchical Adaptive Multi-task Encoder for Joint 3D Detection and Occupancy Prediction（relevance 83.9）
  命中：occupancy、bev、lidar、detection ｜ frontier 79.7 ｜ 2026-12-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.50817` → paper-analyzer 精读
- [ ] **arxiv:2609.00111** — Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving（relevance 79.0）
  命中：occupancy、bev、3d object detection、detection ｜ frontier 29.9 ｜ 2026-08-31 ｜ 代码 ✓ https://github.com/QwenLM/Qwen-Drive-1.0
  动作：`python -m src.pipeline fetch arxiv:2609.00111` → paper-analyzer 精读
- [ ] **arxiv:2612.28093** — End-to-End Driving via Decoupled Camera-LiDAR World Modeling（relevance 76.8）
  命中：occupancy、bev、lidar、detection ｜ frontier 56.1 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28093` → paper-analyzer 精读
- [ ] **arxiv:2006.11275** — Center-based 3D Object Detection and Tracking（经典）（relevance 67.1）
  命中：3d object detection、lidar、detection、tracking ｜ frontier 23.8 ｜ 2020-06-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2006.11275` → paper-analyzer 精读
- [ ] **arxiv:2611.04300** — CLOCs-R: Radar-Assisted Camera-LiDAR Fusion for Long-Range Object Detection（relevance 66.1）
  命中：bev、3d object detection、lidar、detection ｜ frontier 20.3 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04300` → paper-analyzer 精读
- [ ] **arxiv:2609.21000** — Do Spinning Radar Doppler Velocity Measurements Improve Vehicle Detection and Tracking?（relevance 64.3）
  命中：lidar、detection、tracking、multi-object tracking ｜ frontier 14.3 ｜ 2026-09-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21000` → paper-analyzer 精读
- [ ] **arxiv:2205.15997** — TransFuser: Imitation with Transformer-Based Sensor Fusion for Autonomous Driving（经典）（relevance 54.8）
  命中：bird's eye view、lidar、detection ｜ frontier 32.5 ｜ 2022-05-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2205.15997` → paper-analyzer 精读
- [ ] **arxiv:1903.11027** — nuScenes: A multimodal dataset for autonomous driving（经典）（relevance 52.1）
  命中：lidar、detection、tracking ｜ frontier 23.8 ｜ 2019-03-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:1903.11027` → paper-analyzer 精读
- [ ] **arxiv:1912.04838** — Scalability in Perception for Autonomous Driving: Waymo Open Dataset（经典）（relevance 50.8）
  命中：lidar、detection、tracking ｜ frontier 19.4 ｜ 2019-12-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:1912.04838` → paper-analyzer 精读
- [ ] **arxiv:2203.17270** — BEVFormer: Learning Bird's-Eye-View Representation from Multi-Camera Images via Spatiotemporal Transformers（经典）（relevance 50.6）
  命中：bev、lidar、detection ｜ frontier 18.8 ｜ 2022-03-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2203.17270` → paper-analyzer 精读
- [ ] **arxiv:1812.05784** — PointPillars: Fast Encoders for Object Detection from Point Clouds（经典）（relevance 48.0）
  命中：bird's eye view、lidar、detection ｜ frontier 10.0 ｜ 2018-12-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:1812.05784` → paper-analyzer 精读

## 已下载 PDF，待精读（1 篇）

- [ ] **arxiv:2609.39601** — GroundingPI: A Grounding Foundation Model towards Physical Intelligence with Visual Primitives（relevance 71.0）
  命中：closed-loop、open-loop、benchmark、dataset ｜ frontier 36.5 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39601` → paper-analyzer 精读

## 已完成精读（1 篇）

- [x] **arxiv:2612.40282** — Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving（产物：content/papers/arXiv_2612.40282/）

<!-- aurora:end -->

## 我的精读顺序（人工维护，生成器不碰）

1. 

9. 爸爸手工加的条目
