# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

<!-- aurora:begin -->

## 待精读（254 篇）

### 端到端与世界模型（140 篇）

- [ ] **arxiv:2612.40282** — Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving（relevance 83.4）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 78.0 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40282` → paper-analyzer 精读
- [ ] **arxiv:2612.38396** — Driving-OPD: Learning Complementary Driving Experts with Reward Variance-Aware RL and On-Policy Distillation（relevance 82.4）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 74.8 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.38396` → paper-analyzer 精读
- [ ] **arxiv:2612.38559** — ReTranDrive: A Reinforced Transition-Aware Framework for Vision-Language-Action Autonomous Driving（relevance 81.2）
  命中：vision-language-action、driving policy、planning、trajectory ｜ frontier 70.8 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.38559` → paper-analyzer 精读
- [ ] **arxiv:2612.29704** — SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving（relevance 80.9）
  命中：end-to-end driving、world model、planning、trajectory、reinforcement learning ｜ frontier 69.6 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29704` → paper-analyzer 精读
- [ ] **arxiv:2604.00813** — DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 33.4 ｜ 2026-04-01 ｜ 代码 ✓ https://github.com/wzzheng/LDM
  动作：`python -m src.pipeline fetch arxiv:2604.00813` → paper-analyzer 精读
- [ ] **arxiv:2604.09059** — Learning Vision-Language-Action World Models for Autonomous Driving（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、world model、planning、trajectory、reinforcement learning ｜ frontier 33.4 ｜ 2026-04-10 ｜ 代码 ✓ https://github.com/eliahuhorwitz/Academic-project-page-template
  动作：`python -m src.pipeline fetch arxiv:2604.09059` → paper-analyzer 精读
- [ ] **arxiv:2612.15210** — GeoAuto: Output-Level Geometry Supervision for Driving VLAs（relevance 79.2）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 64.1 ｜ 2026-12-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.15210` → paper-analyzer 精读
- [ ] **arxiv:2612.28074** — UniPLM: Unified Physical Language Model for Autonomous Driving（relevance 79.0）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 63.2 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28074` → paper-analyzer 精读
- [ ] **arxiv:2512.16760** — Vision-Language-Action Models for Autonomous Driving: Past, Present, and Future（relevance 78.8）
  命中：vision-language-action、vla、driving policy、planning ｜ frontier 29.3 ｜ 2025-12-18 ｜ 代码 ✓ https://github.com/worldbench/awesome-vla-for-ad
  动作：`python -m src.pipeline fetch arxiv:2512.16760` → paper-analyzer 精读
- [ ] **arxiv:2603.25740** — Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving（relevance 78.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 29.3 ｜ 2026-03-26 ｜ 代码 ✓ https://github.com/tasl-lab/DMW
  动作：`python -m src.pipeline fetch arxiv:2603.25740` → paper-analyzer 精读
- [ ] **arxiv:2610.10390** — Explicit Geometric Chain-of-Thought for Vision-Language-Action in Autonomous Driving（relevance 78.3）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 27.7 ｜ 2026-10-07 ｜ 代码 ✓ https://github.com/TabGuigui/GeoCoTDrive
  动作：`python -m src.pipeline fetch arxiv:2610.10390` → paper-analyzer 精读
- [ ] **arxiv:2612.30158** — Harnessing Frontier Models for Closed-Loop Driving（relevance 78.3）
  命中：vision-language-action、driving policy、trajectory、reinforcement learning ｜ frontier 61.0 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.30158` → paper-analyzer 精读
- [ ] **arxiv:2612.30211** — R$^2$-VLA: From Post-training to Representation Repair for Driving VLAs（relevance 78.3）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 61.1 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.30211` → paper-analyzer 精读
- [ ] **arxiv:2612.34776** — AutoRSI: Recursive Self-Improvement for End-to-End Autonomous Driving（relevance 78.3）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 60.9 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.34776` → paper-analyzer 精读
- [ ] **arxiv:2612.35707** — RT-Glance: Context-Aware Adaptive Reasoning for Driving VLAs（relevance 78.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 61.0 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.35707` → paper-analyzer 精读
- [ ] **arxiv:2512.13636** — MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning（relevance 77.6）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2025-12-15 ｜ 代码 ✓ https://github.com/xiaomi-mlab/MindDrive
  动作：`python -m src.pipeline fetch arxiv:2512.13636` → paper-analyzer 精读
- [ ] **arxiv:2601.22032** — Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving（relevance 77.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-01-29 ｜ 代码 ✓ https://github.com/linhanwang/Drive-JEPA
  动作：`python -m src.pipeline fetch arxiv:2601.22032` → paper-analyzer 精读
- [ ] **pi:28qUA2bSe5** — AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning（relevance 77.6）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 42.0 ｜ 2026-03-02 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2612.39173** — DreamTamer: From Lucky Samples to Reliable Futures in Action Conditioned World Models（relevance 77.0）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 56.5 ｜ 2026-12-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.39173` → paper-analyzer 精读
- [ ] **arxiv:2608.07468** — SimWAM: A Simple World Action Model for End-to-End Autonomous Driving（relevance 76.4）
  命中：end-to-end autonomous、planning、trajectory、reinforcement learning ｜ frontier 21.3 ｜ 2026-08-07 ｜ 代码 ✓ https://github.com/H-EmbodVis/SimWAM
  动作：`python -m src.pipeline fetch arxiv:2608.07468` → paper-analyzer 精读
- [ ] **arxiv:2612.24279** — Agent-Guided Ensemble Planning: nuReasoning Challenge 2026 1st Place Solution（relevance 75.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 50.1 ｜ 2026-12-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.24279` → paper-analyzer 精读
- [ ] **pi:cvpr2026-yang-drivemoe-mixture-of-experts-for-vision-language-action-model-in-end-to-end-autonomous-8062a7e5** — DriveMoE: Mixture-of-Experts for Vision-Language-Action Model in End-to-End Autonomous Driving（relevance 75.0）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 33.4 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2612.22782** — KKT-Inspired Learning for Balancing Safety and Progress in Driving Planners（relevance 74.8）
  命中：end-to-end driving、planning、trajectory、imitation learning ｜ frontier 49.4 ｜ 2026-12-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.22782` → paper-analyzer 精读
- [ ] **arxiv:2612.28879** — Native-RUA: Learning to Use Robots Beyond Action Policies（relevance 74.6）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 48.8 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28879` → paper-analyzer 精读
- [ ] **arxiv:2612.17896** — MCL-VLA: Multiple Choice Driving with Vision-Language-Action Models（relevance 74.4）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 47.9 ｜ 2026-12-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17896` → paper-analyzer 精读
- [ ] **arxiv:2612.04922** — Coarse-to-Refine: Trajectory Self-Refinement in Single Autoregressive Pass for Driving VLA（relevance 73.1）
  命中：vision-language-action、vla、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 43.6 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.04922` → paper-analyzer 精读
- [ ] **arxiv:2612.17955** — Learning from Expert Takeovers: Adaptive Single-Stage Post-Training for Closed-Loop Autonomous Driving（relevance 73.1）
  命中：end-to-end driving、vla、driving policy、reinforcement learning ｜ frontier 43.6 ｜ 2026-12-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17955` → paper-analyzer 精读
- [ ] **arxiv:2612.26675** — Leaping Beyond the Teacher via Reinforced On-Policy Distillation for Robotic Manipulation（relevance 73.1）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 43.6 ｜ 2026-12-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.26675` → paper-analyzer 精读
- [ ] **arxiv:2612.03194** — PACR: Physics-Aware Constraint Regularization for Bridging the Planning-to-Execution Gap in End-to-End Autonomous Driving（relevance 73.0）
  命中：end-to-end autonomous、planning、trajectory、imitation learning ｜ frontier 43.5 ｜ 2026-12-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.03194` → paper-analyzer 精读
- [ ] **arxiv:2611.02076** — Scene-Adaptive Readout and Decoding in Diffusion Driving VLAs（relevance 72.8）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 42.6 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02076` → paper-analyzer 精读
- [ ] **arxiv:2612.01806** — Trailblazer: Speculative Trajectory Decoding for Faster Autoregressive Driving VLAs（relevance 72.7）
  命中：vision-language-action、vla、driving policy、planning、trajectory ｜ frontier 42.4 ｜ 2026-12-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.01806` → paper-analyzer 精读
- [ ] **pi:CAz7UGRdLs** — Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)（relevance 72.6）
  命中：end-to-end autonomous、world model、planning、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2026-03-05 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.26299** — ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model（relevance 72.4）
  命中：end-to-end autonomous、world model、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 41.3 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26299` → paper-analyzer 精读
- [ ] **arxiv:2611.38619** — InterScenes: A Multimodal Interaction-Evolution Dataset for VLA Evaluation and Safety Validation in Automated Driving（relevance 72.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 40.9 ｜ 2026-11-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.38619` → paper-analyzer 精读
- [ ] **arxiv:2612.06431** — $Ψ_{0.1}$: A Steerable Humanoid VLA Model for Long-Horizon Loco-Manipulation（relevance 71.8）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 39.2 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.06431` → paper-analyzer 精读
- [ ] **arxiv:2611.15360** — CARE-Drive: Coupled Alternating Refinement for Ego-trajectories（relevance 71.7）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory、imitation learning ｜ frontier 38.9 ｜ 2026-11-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.15360` → paper-analyzer 精读
- [ ] **arxiv:2611.02526** — INTERACT: Learning Interaction-Aware World Dynamics from Driving Videos for Autonomous Driving（relevance 71.5）
  命中：end-to-end driving、world model、planning、trajectory ｜ frontier 38.3 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02526` → paper-analyzer 精读
- [ ] **arxiv:2611.30511** — AXE: AlpaSim E2E Closed Loop Challenge Technical Report（relevance 71.5）
  命中：planning、trajectory、imitation learning、reinforcement learning ｜ frontier 38.5 ｜ 2026-11-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.30511` → paper-analyzer 精读
- [ ] **arxiv:2612.02720** — Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving（relevance 71.5）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 38.2 ｜ 2026-12-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.02720` → paper-analyzer 精读
- [ ] **arxiv:2612.13611** — VAGA: Towards Scalable Subtask Supervision for Robot Foundation Models（relevance 71.5）
  命中：vision-language-action、vla、world model、planning ｜ frontier 38.5 ｜ 2026-12-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.13611` → paper-analyzer 精读
- [ ] **arxiv:2605.31271** — DriveMA: Driving Vision-Language-Action Models with verifiable Meta-Actions（relevance 71.4）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 38.0 ｜ 2026-05-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.31271` → paper-analyzer 精读
- [ ] **arxiv:2610.17688** — OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching（relevance 71.2）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 37.2 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17688` → paper-analyzer 精读
- [ ] **arxiv:2611.40897** — GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models（relevance 71.2）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 37.2 ｜ 2026-11-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.40897` → paper-analyzer 精读
- [ ] **arxiv:2609.32681** — RCVLA: 4D Radar-Grounded Semantic Reasoning and Trajectory Arbitration for Autonomous Driving（relevance 71.1）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 37.0 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32681` → paper-analyzer 精读
- [ ] **arxiv:2610.20609** — SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving（relevance 71.0）
  命中：end-to-end autonomous、vision-language-action、vla、world model ｜ frontier 36.6 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20609` → paper-analyzer 精读
- [ ] **arxiv:2611.22880** — Learning Agent-Centric Vision-Language-Action World Models for Autonomous Driving（relevance 70.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、planning、trajectory、reinforcement learning ｜ frontier 35.9 ｜ 2026-11-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.22880` → paper-analyzer 精读
- [ ] **arxiv:2612.13296** — Knowing Where It Matters: Branching Off Demonstrations for On-Policy and Corrective Preferences in VLA Post-Training（relevance 70.6）
  命中：vision-language-action、vla、trajectory、imitation learning ｜ frontier 35.3 ｜ 2026-12-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.13296` → paper-analyzer 精读
- [ ] **arxiv:2611.13494** — Route-Time Conflict Maps for Cooperative End-to-End Autonomous Driving（relevance 70.5）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 34.9 ｜ 2026-11-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.13494` → paper-analyzer 精读
- [ ] **arxiv:2611.33878** — Off the Driven Path: Transferable Road Understanding in Driving VLAs（relevance 70.5）
  命中：end-to-end driving、vla、driving policy、trajectory ｜ frontier 34.9 ｜ 2026-11-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.33878` → paper-analyzer 精读
- [ ] **arxiv:2611.34614** — Commit2Drive: Perception-Grounded Language Decisions as Commitments for Trajectory Planning in Vision-Language-Action Driving Models（relevance 70.3）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 34.5 ｜ 2026-11-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.34614` → paper-analyzer 精读
- [ ] **arxiv:2611.32510** — GeoVLDrive: Geometry-Grounded Vision-Language Reasoning for Autonomous Driving（relevance 70.2）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 34.0 ｜ 2026-11-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.32510` → paper-analyzer 精读
- [ ] **arxiv:2610.35044** — DriveUniTok: A Unified Multimodal Tokenizer for Driving World-Action Models（relevance 70.0）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 33.4 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.35044` → paper-analyzer 精读
- [ ] **arxiv:2612.20272** — Hierarchical Reinforcement Learning with Temporally-extended Latent Action World Models（relevance 69.8）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 32.5 ｜ 2026-12-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.20272` → paper-analyzer 精读
- [ ] **arxiv:2610.16985** — AUGUstus: Autonomous Driving VLA Model with Unified Generation and Understanding（relevance 69.7）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 32.2 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16985` → paper-analyzer 精读
- [ ] **arxiv:2610.17903** — DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving（relevance 69.7）
  命中：world model、trajectory、imitation learning、reinforcement learning ｜ frontier 32.2 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17903` → paper-analyzer 精读
- [ ] **arxiv:2612.09076** — PowerVLA: A Progress-Guided and Execution-Aware Vision-Language-Action Framework for Power Distribution Operations（relevance 69.7）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 32.2 ｜ 2026-12-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.09076` → paper-analyzer 精读
- [ ] **arxiv:2609.22582** — Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift（relevance 69.6）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 31.9 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22582` → paper-analyzer 精读
- [ ] **arxiv:2609.36851** — RoXDrive: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts（relevance 69.6）
  命中：end-to-end autonomous、world model、driving policy、trajectory、imitation learning、reinforcement learning ｜ frontier 32.0 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.36851` → paper-analyzer 精读
- [ ] **arxiv:2610.06469** — Odyssey: A Closed-Loop Benchmark for Long-Horizon Real-World Driving with Explicit Navigation Routes（relevance 69.6）
  命中：end-to-end driving、vision-language-action、vla、planning、trajectory ｜ frontier 32.1 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06469` → paper-analyzer 精读
- [ ] **arxiv:2611.25251** — WEVO: World Model-Enabled VLA Optimization for Whole-Body Loco-Manipulation（relevance 69.6）
  命中：vision-language-action、vla、world model、reinforcement learning ｜ frontier 31.9 ｜ 2026-11-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.25251` → paper-analyzer 精读
- [ ] **arxiv:2611.37909** — Pisco Sour: Blending Distillation and Demonstrations for End-to-End Driving（relevance 69.4）
  命中：end-to-end driving、vision-language-action、driving policy、reinforcement learning ｜ frontier 31.2 ｜ 2026-11-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.37909` → paper-analyzer 精读
- [ ] **arxiv:2611.28509** — AlpaSafe: Risk-Aware Trajectory Selection for Vision-Language-Action Models in Autonomous Driving（relevance 69.3）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 31.0 ｜ 2026-11-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.28509` → paper-analyzer 精读
- [ ] **arxiv:2609.21712** — ZYT-World: A Real-Time Controllable World Model for Closed-Loop Autonomous-Driving Simulation（relevance 69.1）
  命中：vision-language-action、world model、driving policy、trajectory ｜ frontier 30.3 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21712` → paper-analyzer 精读
- [ ] **arxiv:2611.16579** — ActWorld-JEPA: Action-Conditioned JEPA World Models Meet Latent Planning for End-to-End Autonomous Driving（relevance 69.1）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 30.3 ｜ 2026-11-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.16579` → paper-analyzer 精读
- [ ] **arxiv:2612.11964** — PhysQuant: A Study of Quantitative Physical Understanding, Control, and Planning in Vision-Language-Action Models（relevance 69.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 30.0 ｜ 2026-12-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.11964` → paper-analyzer 精读
- [ ] **arxiv:2511.22532** — CoT4AD: A Vision-Language-Action Model with Explicit Chain-of-Thought Reasoning for Autonomous Driving（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 29.3 ｜ 2025-11-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.22532` → paper-analyzer 精读
- [ ] **arxiv:2605.22089** — LVDrive: Latent Visual Representation Enhanced Vision-Language-Action Autonomous Driving Model（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.3 ｜ 2026-05-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.22089` → paper-analyzer 精读
- [ ] **arxiv:2607.20988** — HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.3 ｜ 2026-07-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.20988` → paper-analyzer 精读
- [ ] **arxiv:2612.40291** — SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving（relevance 68.6）
  命中：end-to-end driving、planning、trajectory ｜ frontier 78.6 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40291` → paper-analyzer 精读
- [ ] **arxiv:2610.36079** — Closed-Loop Aware Planning via Imitation-Free Speed Scoring for End-to-End Autonomous Driving（relevance 68.5）
  命中：end-to-end driving、end-to-end autonomous、planning、imitation learning ｜ frontier 28.4 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.36079` → paper-analyzer 精读
- [ ] **arxiv:2610.30319** — TerraTransfer++: Demonstration-Free End-to-End Planner（relevance 68.4）
  命中：end-to-end autonomous、trajectory、imitation learning、reinforcement learning ｜ frontier 28.1 ｜ 2026-10-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.30319` → paper-analyzer 精读
- [ ] **arxiv:2609.38641** — Vision-Language-Action Autonomous Driving Agent with Language-based Memory（relevance 68.3）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 27.6 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38641` → paper-analyzer 精读
- [ ] **arxiv:2610.11382** — PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving（relevance 68.3）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 27.7 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11382` → paper-analyzer 精读
- [ ] **arxiv:2610.13409** — ManeuverFlow: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving（relevance 68.3）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 27.8 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13409` → paper-analyzer 精读
- [ ] **arxiv:2611.26242** — FastRoverVLA: Fast Vision-Language-Action Execution for Off-Road Autonomous Driving（relevance 68.3）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 27.7 ｜ 2026-11-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.26242` → paper-analyzer 精读
- [ ] **arxiv:2611.26565** — PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity（relevance 68.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 27.8 ｜ 2026-11-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.26565` → paper-analyzer 精读
- [ ] **arxiv:2609.35003** — Learning to Act under Visual Interruptions with Vision-Language-Action Models（relevance 67.9）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 26.2 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35003` → paper-analyzer 精读
- [ ] **arxiv:2611.19138** — SuperGlance: Driving at a Glance with a Vision-Language Model（relevance 67.9）
  命中：vision-language-action、vla、driving policy、trajectory、reinforcement learning ｜ frontier 26.3 ｜ 2026-11-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.19138` → paper-analyzer 精读
- [ ] **arxiv:2607.08072** — Post-Training in End-to-End Autonomous Driving（relevance 67.8）
  命中：end-to-end autonomous、vision-language-action、driving policy、trajectory ｜ frontier 25.9 ｜ 2026-07-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.08072` → paper-analyzer 精读
- [ ] **arxiv:2605.29114** — ReasonBreak: Probing Vulnerabilities in Reasoning-Enabled Vision-Language-Action Models for Autonomous Driving（relevance 67.6）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 25.3 ｜ 2026-05-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.29114` → paper-analyzer 精读
- [ ] **arxiv:2606.30421** — OWMDrive: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model（relevance 67.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-06-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2606.30421` → paper-analyzer 精读
- [ ] **arxiv:2609.12371** — READ: Learning Risk-Informed Fields for End-to-End Autonomous Driving（relevance 67.6）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 25.3 ｜ 2026-09-11 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.12371` → paper-analyzer 精读
- [ ] **arxiv:2611.05072** — Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving（relevance 67.4）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 24.6 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.05072` → paper-analyzer 精读
- [ ] **arxiv:2610.18167** — Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving（relevance 67.2）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 24.1 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18167` → paper-analyzer 精读
- [ ] **arxiv:2610.25734** — Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving（relevance 67.1）
  命中：vision-language-action、vla、world model、planning、trajectory ｜ frontier 23.6 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25734` → paper-analyzer 精读
- [ ] **arxiv:2609.23488** — FeasibleFlow: One-Step Joint Transport of Configuration Feasibility and Trajectories for End-to-End Driving（relevance 67.0）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 23.2 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23488` → paper-analyzer 精读
- [ ] **arxiv:2609.33854** — ReDrive: Shaping Representations with World Modeling for End-to-End Driving（relevance 67.0）
  命中：end-to-end driving、world model、driving policy、planning ｜ frontier 23.2 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33854` → paper-analyzer 精读
- [ ] **arxiv:2609.34085** — AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving（relevance 67.0）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory、imitation learning ｜ frontier 23.2 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34085` → paper-analyzer 精读
- [ ] **arxiv:2609.34387** — CAR-VLA: Complexity-Aware and Risk-Adaptive Reasoning for Autonomous Driving（relevance 67.0）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 23.2 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34387` → paper-analyzer 精读
- [ ] **arxiv:2609.35078** — RefineDrive: Reliable Failure-Guided Learning for Vision-Language-Action Driving（relevance 67.0）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 23.2 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35078` → paper-analyzer 精读
- [ ] **arxiv:2610.09943** — Many Ways to Succeed: Diversity-Driven RL Fine-Tuning for VLA Generalization（relevance 67.0）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 23.4 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09943` → paper-analyzer 精读
- [ ] **arxiv:2610.13453** — Reflect-VLA: Internalizing Reflective Guidance via Dual-Path On-Policy Self-Distillation for Autonomous Driving（relevance 67.0）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 23.4 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13453` → paper-analyzer 精读
- [ ] **arxiv:2610.14802** — YOUDrive: Driving Style as a Composable Direction for End-to-End Autonomous Driving（relevance 67.0）
  命中：end-to-end driving、end-to-end autonomous、driving policy、trajectory ｜ frontier 23.4 ｜ 2026-10-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.14802` → paper-analyzer 精读
- [ ] **arxiv:2610.14871** — MORE: Learning Motion-Oriented Registers for Driving World Models and Planning（relevance 67.0）
  命中：end-to-end driving、world model、planning、trajectory ｜ frontier 23.4 ｜ 2026-10-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.14871` → paper-analyzer 精读
- [ ] **arxiv:2610.16908** — ConDenseDrive: Knowledge-Dense, Token-Sparse Visual Encoder for End-to-End Autonomous Driving（relevance 67.0）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 23.5 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16908` → paper-analyzer 精读
- [ ] **arxiv:2612.36909** — Knowing Is Not Doing: Reducing the Knowing-Doing Gap of Driving VLAs with Attention-Guided Distillation（relevance 66.8）
  命中：vision-language-action、vla、trajectory ｜ frontier 72.5 ｜ 2026-12-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.36909` → paper-analyzer 精读
- [ ] **arxiv:2511.19912** — Reasoning-VLA: A Fast and General Vision-Language-Action Reasoning Model for Autonomous Driving（relevance 66.6）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 21.9 ｜ 2025-11-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.19912` → paper-analyzer 精读
- [ ] **arxiv:2610.32093** — DiscoDemo: Discovering Efficient and Diverse Robot Demonstrations for Imitation Learning（relevance 66.5）
  命中：vla、trajectory、imitation learning、reinforcement learning ｜ frontier 21.6 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.32093` → paper-analyzer 精读
- [ ] **arxiv:2610.23886** — EvoAD: Self-Evolving Autonomous Driving via Latent World-Model Guided Post-hoc Reflection（relevance 66.4）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory ｜ frontier 21.4 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.23886` → paper-analyzer 精读
- [ ] **arxiv:2611.20460** — Stochastic Self-Distillation for Flow-Based Vision-Language-Action Models（relevance 66.2）
  命中：vision-language-action、vla、imitation learning、reinforcement learning ｜ frontier 20.7 ｜ 2026-11-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.20460` → paper-analyzer 精读
- [ ] **arxiv:2611.11697** — SurgTAP-3D: A Large-Scale Cross-Surgery Video Dataset with Contact-Aware 3D Motion Tracking（relevance 66.1）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 20.3 ｜ 2026-11-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.11697` → paper-analyzer 精读
- [ ] **arxiv:2611.02853** — Scaling Action-Free Video Latent Prediction for Transferable Representations in End-to-End Autonomous Driving（relevance 66.0）
  命中：end-to-end driving、end-to-end autonomous、driving policy、planning ｜ frontier 20.1 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02853` → paper-analyzer 精读
- [ ] **arxiv:2610.29676** — DriveMLP: When Training Strategy Outperforms Model Complexity in Autonomous Driving（relevance 65.8）
  命中：planning、trajectory、imitation learning、reinforcement learning ｜ frontier 19.4 ｜ 2026-10-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.29676` → paper-analyzer 精读
- [ ] **arxiv:2610.18866** — AutoAgent0: An Agentic Runtime for Safe Closed-Loop Driving（relevance 65.7）
  命中：end-to-end driving、driving policy、planning、trajectory ｜ frontier 19.1 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18866` → paper-analyzer 精读
- [ ] **arxiv:2609.28314** — TANDEM: Task and Motion Planning with As-Needed Demonstrations for Efficient Vision-Language-Action Model Fine-tuning（relevance 65.5）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 18.2 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.28314` → paper-analyzer 精读
- [ ] **arxiv:2611.01729** — ODE Policy: Robot Learning via Action Dynamics, Not Actions（relevance 65.5）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 18.3 ｜ 2026-11-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.01729` → paper-analyzer 精读
- [ ] **arxiv:2611.27011** — FoRe: A Force-Guided Framework for Autonomous Grasp Recovery in Vision-Language-Action Models（relevance 65.5）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 18.5 ｜ 2026-11-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.27011` → paper-analyzer 精读
- [ ] **arxiv:2611.30989** — WorldLeague: Benchmarking Physical Agency（relevance 65.4）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 17.9 ｜ 2026-11-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.30989` → paper-analyzer 精读
- [ ] **arxiv:2610.18650** — ForkCast: Predictive Recovery for Vision-Language-Action Policies via Counterfactual Futures（relevance 65.3）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 17.6 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18650` → paper-analyzer 精读
- [ ] **arxiv:2609.22879** — Prioritized Rollouts for Efficient World Model-based Vision-Language-Action Policy Optimization（relevance 65.2）
  命中：vision-language-action、vla、world model、reinforcement learning ｜ frontier 17.3 ｜ 2026-09-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22879` → paper-analyzer 精读
- [ ] **arxiv:2609.39178** — Exploiting Vulnerabilities: Universal Adversarial Attacks on Vision-Language-Action Models in Robotics（relevance 65.2）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 17.4 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39178` → paper-analyzer 精读
- [ ] **arxiv:2610.09940** — Juno: Taming Predictive Latents for Vision-Language-Action Models（relevance 65.2）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 17.4 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09940` → paper-analyzer 精读
- [ ] **arxiv:2612.38555** — AutoSandbox: Driving Logs as Sandboxes for Efficient Reinforcement Learning of End-to-End Driving（relevance 64.9）
  命中：end-to-end driving、end-to-end autonomous、reinforcement learning ｜ frontier 66.4 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.38555` → paper-analyzer 精读
- [ ] **arxiv:2610.23262** — Expand-and-Prune: Test-Time Candidate-Space Adaptation for End-to-End Autonomous Driving（relevance 64.4）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 14.8 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.23262` → paper-analyzer 精读
- [ ] **arxiv:2612.31971** — Does Reasoning Autonomously Drive? Enforcing Reasoning In VLAs with REnF（relevance 64.2）
  命中：vision-language-action、vla、trajectory ｜ frontier 64.0 ｜ 2026-12-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.31971` → paper-analyzer 精读
- [ ] **arxiv:2604.02190** — UniDriveVLA: Unifying Understanding, Perception, and Action Planning for Autonomous Driving（relevance 64.0）
  命中：vision-language-action、vla、planning ｜ frontier 29.9 ｜ 2026-04-02 ｜ 代码 ✓ https://github.com/xiaomi-research/unidrivevla
  动作：`python -m src.pipeline fetch arxiv:2604.02190` → paper-analyzer 精读
- [ ] **arxiv:2610.06926** — SWAP: Stepwise Action Policy Routing for Vision-Language-Action Models（relevance 64.0）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 13.2 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06926` → paper-analyzer 精读
- [ ] **arxiv:2609.23944** — Topology-Informed Visual Prompting For Vision Language Action Policies（relevance 63.9）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 13.1 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23944` → paper-analyzer 精读
- [ ] **arxiv:2609.24118** — CARE: Experience-Guided Atomic Corrective Execution for Vision-Language-Action Policies（relevance 63.9）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 13.1 ｜ 2026-09-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.24118` → paper-analyzer 精读
- [ ] **arxiv:2611.02922** — An intelligent satellite must do nothing well（relevance 63.2）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 10.8 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02922` → paper-analyzer 精读
- [ ] **arxiv:2610.37299** — Structured Representation Probing for Risk Anticipation in End-to-End Autonomous Driving（relevance 63.1）
  命中：end-to-end driving、end-to-end autonomous、driving policy、trajectory ｜ frontier 10.3 ｜ 2026-10-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.37299` → paper-analyzer 精读
- [ ] **arxiv:2610.26757** — Simulation Priors for Rapid Adaptation in Model-Based RL for Autonomous Racing（relevance 63.0）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 9.9 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.26757` → paper-analyzer 精读
- [ ] **arxiv:2607.23511** — MOJITO: Modal Joint Learning for Unified End-to-End Autonomous Driving（relevance 62.8）
  命中：end-to-end autonomous、planning、trajectory ｜ frontier 25.9 ｜ 2026-07-26 ｜ 代码 ✓ https://github.com/mumucc01/MOJITO
  动作：`python -m src.pipeline fetch arxiv:2607.23511` → paper-analyzer 精读
- [ ] **arxiv:2612.06316** — LoopDrive: Compact End-to-End Autonomous Driving with Selectively Looped Transformers（relevance 62.8）
  命中：end-to-end driving、end-to-end autonomous、trajectory ｜ frontier 26.0 ｜ 2026-12-03 ｜ 代码 ✓ https://github.com/AFARI-Research/LoopDrive
  动作：`python -m src.pipeline fetch arxiv:2612.06316` → paper-analyzer 精读
- [ ] **arxiv:2612.32028** — PhiDrive: Learning to Drive with Physics-Inspired Risk Potentials（relevance 62.7）
  命中：end-to-end autonomous、vision-language-action、trajectory ｜ frontier 59.1 ｜ 2026-12-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.32028` → paper-analyzer 精读
- [ ] **arxiv:2612.27577** — FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving（relevance 62.6）
  命中：end-to-end driving、end-to-end autonomous、driving policy ｜ frontier 58.6 ｜ 2026-12-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.27577` → paper-analyzer 精读
- [ ] **arxiv:2612.27334** — ToyBlocks: A Simulation Framework for Scalable, Controlled Experiments in Robot Manipulation（relevance 62.1）
  命中：vision-language-action、vla、world model ｜ frontier 57.1 ｜ 2026-12-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.27334` → paper-analyzer 精读
- [ ] **arxiv:2612.29249** — Closed-Loop Post-Training of Flow-Matching Policies for Autonomous Driving（relevance 61.6）
  命中：end-to-end driving、vla、driving policy ｜ frontier 55.4 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29249` → paper-analyzer 精读
- [ ] **arxiv:2612.36440** — PIVOT: Reference-Calibrated Progress from Vision-Language-Action Representations（relevance 61.6）
  命中：vision-language-action、vla、trajectory ｜ frontier 55.2 ｜ 2026-12-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.36440` → paper-analyzer 精读
- [ ] **arxiv:2612.34118** — HATSUNE: Human-Reset-Aware Temporally Local Residual Policy for Online VLA Adaptation（relevance 61.5）
  命中：vision-language-action、vla、reinforcement learning ｜ frontier 55.0 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.34118` → paper-analyzer 精读
- [ ] **arxiv:2609.06055** — DriveZero: End-to-End Driving Beyond Human Demonstrations（relevance 61.4）
  命中：end-to-end driving、end-to-end autonomous、trajectory ｜ frontier 21.3 ｜ 2026-09-05 ｜ 代码 ✓ https://github.com/XiaomiAutoL3/DriveZero
  动作：`python -m src.pipeline fetch arxiv:2609.06055` → paper-analyzer 精读
- [ ] **arxiv:2612.36206** — PlanSpan: Learning Adaptive Execution Horizons for Vision-Language-Action Models（relevance 61.4）
  命中：vision-language-action、vla、reinforcement learning ｜ frontier 54.7 ｜ 2026-12-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.36206` → paper-analyzer 精读
- [ ] **arxiv:2605.12090** — World Action Models: The Next Frontier in Embodied AI（relevance 61.2）
  命中：vision-language-action、vla、world model ｜ frontier 20.7 ｜ 2026-05-12 ｜ 代码 ✓ https://github.com/OpenMOSS/Awesome-WAM
  动作：`python -m src.pipeline fetch arxiv:2605.12090` → paper-analyzer 精读
- [ ] **arxiv:2612.21380** — DriveDistill: A Unified Distillation Framework for Real-Time Autonomous Driving with Vision-Language-Action Models（relevance 60.8）
  命中：vision-language-action、vla、planning ｜ frontier 52.6 ｜ 2026-12-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.21380` → paper-analyzer 精读
- [ ] **arxiv:2609.20756** — OPTED: On-Policy Fine-Tuning for End-to-End Driving using a Render-Free Teacher（relevance 60.6）
  命中：end-to-end driving、driving policy、reinforcement learning ｜ frontier 18.8 ｜ 2026-09-17 ｜ 代码 ✓ https://github.com/01Dami23/opted
  动作：`python -m src.pipeline fetch arxiv:2609.20756` → paper-analyzer 精读
- [ ] **arxiv:2612.25437** — LaDrive: End-to-End Driving Can Be Simpler Than You Think with World-Action Models（relevance 60.4）
  命中：end-to-end driving、planning、trajectory ｜ frontier 51.5 ｜ 2026-12-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.25437` → paper-analyzer 精读
- [ ] **arxiv:2601.03309** — VLM4VLA: Revisiting Vision-Language-Models in Vision-Language-Action Models（relevance 60.2）
  命中：vision-language-action、vla、planning ｜ frontier 17.3 ｜ 2026-01-06 ｜ 代码 ✓ https://github.com/CladernyJorn/VLM4VLA
  动作：`python -m src.pipeline fetch arxiv:2601.03309` → paper-analyzer 精读
- [ ] **pi:cvpr2026-liu-drivepi-spatial-aware-4d-mllm-for-unified-autonomous-driving-understanding-perception-ae46d50e** — DrivePI: Spatial-aware 4D MLLM for Unified Autonomous Driving Understanding, Perception, Prediction and Planning（relevance 60.2）
  命中：vision-language-action、vla、planning ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2612.33332** — WeavePace: Multiscale Wavelet Flow for Adaptive Action Pacing in Vision-Language-Action Models（relevance 60.1）
  命中：vision-language-action、vla、trajectory ｜ frontier 50.5 ｜ 2026-12-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.33332` → paper-analyzer 精读
- [ ] **arxiv:2602.10098** — VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model（relevance 60.0）
  命中：vision-language-action、vla、world model ｜ frontier 16.7 ｜ 2026-02-10 ｜ 代码 ✓ https://github.com/ginwind/VLA-JEPA
  动作：`python -m src.pipeline fetch arxiv:2602.10098` → paper-analyzer 精读

### 闭环评测 / 仿真 / 数据集（97 篇）

- [ ] **arxiv:2612.40879** — Applications of world models in autonomous driving（relevance 82.4）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 74.8 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40879` → paper-analyzer 精读
- [ ] **arxiv:2604.17915** — OneDrive: Unified Multi-Paradigm Driving with Vision-Language-Action Models（relevance 80.0）
  命中：closed-loop、open-loop、navsim、benchmark、evaluation ｜ frontier 33.4 ｜ 2026-04-20 ｜ 代码 ✓ https://github.com/Z1zyw/OneDrive
  动作：`python -m src.pipeline fetch arxiv:2604.17915` → paper-analyzer 精读
- [ ] **arxiv:2606.19641** — Scaling Self-Play for End-to-End Driving（relevance 79.0）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real、dataset ｜ frontier 29.9 ｜ 2026-06-17 ｜ 代码 ✓ https://github.com/montrealrobotics/gigapixel
  动作：`python -m src.pipeline fetch arxiv:2606.19641` → paper-analyzer 精读
- [ ] **arxiv:2612.31680** — Can NVIDIA Alpamayo2-Edge-Robotics Replace Nav2? Lessons from Testing a Vision-Language-Action Model for Indoor Navigation（relevance 78.9）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 63.1 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.31680` → paper-analyzer 精读
- [ ] **arxiv:2612.29585** — Measuring the Model, Not the Drive: How Well Do Open-Loop Metrics Predict Closed-Loop Driving Robustness under Visual Degradations?（relevance 78.0）
  命中：closed-loop、open-loop、carla、evaluation ｜ frontier 60.0 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29585` → paper-analyzer 精读
- [ ] **arxiv:2612.34004** — EmbodiGrade: Benchmarking Embodied Generalization from Lab Skills to Real-World Works（relevance 77.2）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 57.3 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.34004` → paper-analyzer 精读
- [ ] **arxiv:2612.40954** — From Policies to Systems: Characterizing and Optimizing Embodied AI Execution with EmbodiedPerf（relevance 77.0）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 56.5 ｜ 2026-12-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40954` → paper-analyzer 精读
- [ ] **arxiv:2612.29367** — DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies（relevance 75.4）
  命中：closed-loop、open-loop、benchmark、evaluation ｜ frontier 51.2 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29367` → paper-analyzer 精读
- [ ] **arxiv:2612.24126** — NavHumans: Safety-Critical Pedestrian Scenarios for Post-Training and Closed-Loop Evaluation（relevance 75.2）
  命中：closed-loop、navsim、benchmark、simulation、evaluation ｜ frontier 50.6 ｜ 2026-12-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.24126` → paper-analyzer 精读
- [ ] **arxiv:2612.29683** — When Signs Give the Orders: A Security Analysis of Tool Hijacking by Indirect Prompt Injection in Agentic Autonomous Driving（relevance 75.2）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 50.8 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29683` → paper-analyzer 精读
- [ ] **arxiv:2612.17071** — DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation（relevance 74.4）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 48.0 ｜ 2026-12-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17071` → paper-analyzer 精读
- [ ] **arxiv:2612.28604** — Agent-Centric Scene Initialization and Future-Replacement Policy Optimization for Realistic Traffic Simulation（relevance 74.4）
  命中：closed-loop、benchmark、simulation、scenario generation ｜ frontier 48.1 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28604` → paper-analyzer 精读
- [ ] **arxiv:2611.28129** — Urban State Representation for Autonomous Mobility: A Survey of Multimodal Perception, Architectures, Datasets, and Benchmarks（relevance 74.2）
  命中：benchmark、sim-to-real、dataset、evaluation ｜ frontier 47.4 ｜ 2026-11-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.28129` → paper-analyzer 精读
- [ ] **arxiv:2612.12009** — Glance to Update, One Pass to Decide: Real-Time Vision-Language-Action Models for Autonomous Driving（relevance 73.1）
  命中：closed-loop、open-loop、simulation、evaluation ｜ frontier 43.8 ｜ 2026-12-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.12009` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xu-wod-e2e-waymo-open-dataset-for-end-to-end-driving-in-challenging-long-tail-d8dec2e9** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 72.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-lu-activead-planning-oriented-active-learning-for-end-to-end-autonomous-driving-33fe58f1** — ActiveAD: Planning-Oriented Active Learning for End-to-End Autonomous Driving（relevance 72.6）
  命中：closed-loop、open-loop、carla、dataset、evaluation ｜ frontier 25.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2611.23813** — SWIFT: Slow World, Instant Freshness, and Timely Action for Asynchronous Autonomous Driving（relevance 72.3）
  命中：closed-loop、open-loop、navsim、benchmark ｜ frontier 41.0 ｜ 2026-11-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.23813` → paper-analyzer 精读
- [ ] **arxiv:2611.36881** — WorldOcc: A Real-Time Occupancy Simulator Towards Closed-Loop Evaluation with Diverse and Learnable Traffic Behaviors（relevance 72.1）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 40.3 ｜ 2026-11-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.36881` → paper-analyzer 精读
- [ ] **arxiv:2611.10264** — Look Only Where You Plan for Real-Time End-to-End Urban Driving（relevance 71.5）
  命中：closed-loop、open-loop、navsim、evaluation ｜ frontier 38.2 ｜ 2026-11-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.10264` → paper-analyzer 精读
- [ ] **arxiv:2612.02878** — Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation（relevance 71.5）
  命中：closed-loop、carla、benchmark、simulation、scenario generation ｜ frontier 38.3 ｜ 2026-12-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.02878` → paper-analyzer 精读
- [ ] **arxiv:2610.11583** — SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving（relevance 71.1）
  命中：closed-loop、open-loop、navsim、benchmark、simulation、evaluation ｜ frontier 37.1 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11583` → paper-analyzer 精读
- [ ] **arxiv:2611.21924** — GridDriver: On-Board BEV-Based Language Planning and Reasoning（relevance 70.9）
  命中：open-loop、navsim、benchmark、evaluation ｜ frontier 36.3 ｜ 2026-11-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.21924` → paper-analyzer 精读
- [ ] **arxiv:2611.22374** — AutoE2E: Don't speak - Language free end-to-end autonomy for L2++ ADAS and L4 Robotaxis（relevance 70.9）
  命中：closed-loop、open-loop、benchmark、evaluation ｜ frontier 36.4 ｜ 2026-11-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.22374` → paper-analyzer 精读
- [ ] **arxiv:2611.20107** — SAFER: Navigating the Exploration-Exploitation Dilemma in World-Model-Based Planning for Autonomous Driving（relevance 70.8）
  命中：closed-loop、carla、simulation、evaluation ｜ frontier 36.0 ｜ 2026-11-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.20107` → paper-analyzer 精读
- [ ] **arxiv:2612.07032** — NaviDrive: Navigation Reasoning with Intent-Specific Experts for End-to-End Autonomous Driving（relevance 70.8）
  命中：closed-loop、open-loop、navsim、evaluation ｜ frontier 35.9 ｜ 2026-12-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.07032` → paper-analyzer 精读
- [ ] **arxiv:2612.14854** — FAWN: Future-Aligned World-Model Navigation（relevance 70.6）
  命中：closed-loop、benchmark、dataset、evaluation ｜ frontier 35.2 ｜ 2026-12-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.14854` → paper-analyzer 精读
- [ ] **arxiv:2612.05215** — GaussPilot: Querying Gaussian Futures for End-to-End Autonomous Driving（relevance 70.5）
  命中：closed-loop、open-loop、navsim、benchmark ｜ frontier 35.0 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.05215` → paper-analyzer 精读
- [ ] **arxiv:2612.17181** — 3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications（relevance 70.3）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 34.3 ｜ 2026-12-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.17181` → paper-analyzer 精读
- [ ] **arxiv:2606.12396** — VLGA: Vision-Language-Geometry-Action Models for Autonomous Driving（relevance 70.2）
  命中：closed-loop、open-loop、dataset、evaluation ｜ frontier 33.9 ｜ 2026-06-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2606.12396` → paper-analyzer 精读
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
- [ ] **arxiv:2612.09675** — TopoKin: Multi-agent traffic simulation via topology-guided attention and kinematics-constrained tokenization（relevance 70.1）
  命中：closed-loop、simulation、dataset、evaluation ｜ frontier 33.6 ｜ 2026-12-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.09675` → paper-analyzer 精读
- [ ] **arxiv:2612.40652** — Inferring counterfactual traffic worlds under heterogeneous driving styles: A diverse interactive world model（relevance 70.1）
  命中：closed-loop、simulation、dataset ｜ frontier 83.7 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40652` → paper-analyzer 精读
- [ ] **arxiv:2610.28696** — PCLA-Bridge: A Framework for Cross-Domain Deployment of CARLA Agents（relevance 69.9）
  命中：closed-loop、carla、simulation、sim-to-real、dataset ｜ frontier 33.1 ｜ 2026-10-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.28696` → paper-analyzer 精读
- [ ] **arxiv:2612.14923** — CARLAcoustics: An Open-Source, Modular Approach to Dynamic Acoustic Generation for the CARLA Simulator（relevance 69.6）
  命中：carla、benchmark、simulation、evaluation ｜ frontier 32.1 ｜ 2026-12-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.14923` → paper-analyzer 精读
- [ ] **arxiv:2612.02290** — GigaEvo-Robotics: From Failed Rollouts to Reusable Skills for Long-Horizon Tasks in Simulation and on Real Robots（relevance 69.5）
  命中：closed-loop、simulation、sim-to-real、evaluation ｜ frontier 31.7 ｜ 2026-12-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.02290` → paper-analyzer 精读
- [ ] **arxiv:2612.13148** — Beyond Endpoint Error: Evaluating Event-Based Optical Flow by Driving Outcomes（relevance 69.5）
  命中：open-loop、carla、benchmark、dataset ｜ frontier 31.5 ｜ 2026-12-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.13148` → paper-analyzer 精读
- [ ] **arxiv:2612.06583** — CarlAnomaly: A Large-Scale Multimodal Anomaly Detection Benchmark for Autonomous Driving（relevance 69.4）
  命中：carla、benchmark、dataset、evaluation ｜ frontier 31.2 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.06583` → paper-analyzer 精读
- [ ] **arxiv:2612.06567** — SirenScene: Evaluating Video World Models in Emergency-Vehicle Scenarios（relevance 69.3）
  命中：carla、benchmark、simulation、evaluation ｜ frontier 31.1 ｜ 2026-12-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.06567` → paper-analyzer 精读
- [ ] **arxiv:2611.12382** — AutoVLA-D: Learn a Trajectory-Geometric Condition from Reasoning for Autonomous Driving VLA（relevance 68.9）
  命中：closed-loop、open-loop、navsim、benchmark ｜ frontier 29.8 ｜ 2026-11-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.12382` → paper-analyzer 精读
- [ ] **arxiv:2607.07601** — CARLA-GS: Decoupling Representation, Reasoning, and Physics Simulation for Autonomous Driving Corner-Case Synthesis（relevance 68.8）
  命中：carla、simulation、dataset、evaluation ｜ frontier 29.3 ｜ 2026-07-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.07601` → paper-analyzer 精读
- [ ] **arxiv:2612.10347** — RAMACoBench: A Real-Time Asynchronous Closed-Loop Benchmark for Autonomous Driving under Realistic Temporal Constraints（relevance 68.8）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 29.3 ｜ 2026-12-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.10347` → paper-analyzer 精读
- [ ] **arxiv:2611.41523** — Interpreting Driving World Models with Spatial Block-Sparse Features（relevance 68.6）
  命中：navsim、benchmark、dataset、evaluation ｜ frontier 28.7 ｜ 2026-11-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.41523` → paper-analyzer 精读
- [ ] **arxiv:2612.22840** — Reins: Agentic Autonomous Driving（relevance 68.5）
  命中：closed-loop、carla、benchmark ｜ frontier 45.0 ｜ 2026-12-14 ｜ 代码 ✓ https://github.com/valeoai/Reins
  动作：`python -m src.pipeline fetch arxiv:2612.22840` → paper-analyzer 精读
- [ ] **arxiv:2609.26792** — DreamStream: Towards Policy-Oriented Generative Simulation for End-to-End Driving（relevance 68.3）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real ｜ frontier 27.6 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26792` → paper-analyzer 精读
- [ ] **arxiv:2609.38472** — Diffusion-2BC: Hybrid Diffusion and Regression Training for Offline Behavior Cloning in Autonomous Driving（relevance 68.3）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 27.6 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38472` → paper-analyzer 精读
- [ ] **arxiv:2610.16634** — Language2Drive: Do Vision-Language-Action Models Really Follow the Instructions in Autonomous Driving?（relevance 68.3）
  命中：closed-loop、open-loop、carla、benchmark、simulation、evaluation ｜ frontier 27.8 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16634` → paper-analyzer 精读
- [ ] **arxiv:2610.18030** — FlowSim: Rendering-Free Closed-Loop Simulation for Evaluating End-to-End Driving Systems（relevance 68.3）
  命中：closed-loop、navsim、simulation、evaluation ｜ frontier 27.8 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18030` → paper-analyzer 精读
- [ ] **arxiv:2610.00575** — Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation（relevance 67.9）
  命中：closed-loop、open-loop、benchmark、simulation、evaluation ｜ frontier 26.3 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.00575` → paper-analyzer 精读
- [ ] **arxiv:2510.26125** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 67.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2025-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2510.26125` → paper-analyzer 精读
- [ ] **arxiv:2611.17720** — Ego2Flow: Benchmarking the Traffic-System Impact of Autonomous Driving on Maps Distilled from Real-World Roads（relevance 67.8）
  命中：closed-loop、carla、benchmark、simulation、dataset ｜ frontier 26.1 ｜ 2026-11-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.17720` → paper-analyzer 精读
- [ ] **arxiv:2611.13790** — RiSE-Drive: Risk-Sensitive Long-Horizon Candidate Evaluation for End-to-End Autonomous Driving（relevance 67.7）
  命中：closed-loop、navsim、benchmark、evaluation ｜ frontier 25.6 ｜ 2026-11-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.13790` → paper-analyzer 精读
- [ ] **arxiv:2611.17438** — Real-Time Diffusion Relighting as a Neural Sensor: Closing the Low-Light Domain Gap for Robotic Perception（relevance 67.6）
  命中：closed-loop、carla、benchmark、simulation ｜ frontier 25.4 ｜ 2026-11-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.17438` → paper-analyzer 精读
- [ ] **arxiv:2611.33255** — CriticalScenes: Scalable Photorealistic Critical-Scenario Generation for Closed-Loop Driving Adaptation（relevance 67.6）
  命中：closed-loop、open-loop、benchmark、evaluation、scenario generation ｜ frontier 25.3 ｜ 2026-11-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.33255` → paper-analyzer 精读
- [ ] **arxiv:2612.41273** — Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections（relevance 67.6）
  命中：closed-loop、benchmark、simulation ｜ frontier 75.5 ｜ 2026-12-24 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.41273` → paper-analyzer 精读
- [ ] **arxiv:2610.41772** — WorkIng: A Real-World and Synthetic Highway Work-Zone Benchmark Dataset for Autonomous Navigation（relevance 67.5）
  命中：carla、benchmark、simulation、dataset ｜ frontier 24.9 ｜ 2026-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.41772` → paper-analyzer 精读
- [ ] **arxiv:2611.08111** — Reinforcing End-to-End Autonomous Driving Safety via Negative-Aware Planning in a Unified World-Action Model（relevance 67.5）
  命中：closed-loop、navsim、benchmark、evaluation ｜ frontier 24.9 ｜ 2026-11-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.08111` → paper-analyzer 精读
- [ ] **arxiv:2611.04392** — Aero-VPA: Few-Step Flow-Matching Control over Non-Reconstructive JEPA Latents for Agile Flight on Edge Hardware（relevance 67.4）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 24.6 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04392` → paper-analyzer 精读
- [ ] **arxiv:2610.25534** — AQUAACT: A Joystick-Level Underwater Teleoperation Dataset and Closed-Loop Benchmark（relevance 67.1）
  命中：closed-loop、benchmark、simulation、dataset ｜ frontier 23.6 ｜ 2026-10-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25534` → paper-analyzer 精读
- [ ] **arxiv:2610.04366** — Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation（relevance 67.0）
  命中：closed-loop、simulation、dataset、evaluation、scenario generation ｜ frontier 23.3 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.04366` → paper-analyzer 精读
- [ ] **arxiv:2610.13232** — FPD-Drive: Future Policy Distillation for End-to-End Autonomous Driving（relevance 67.0）
  命中：closed-loop、navsim、benchmark、evaluation ｜ frontier 23.4 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13232` → paper-analyzer 精读
- [ ] **arxiv:2610.21741** — Comfortably Stuck: Evaluation Pitfalls in Bench2Drive's Closed-Loop Protocol（relevance 67.0）
  命中：closed-loop、open-loop、carla、benchmark、simulation、evaluation ｜ frontier 23.5 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.21741` → paper-analyzer 精读
- [ ] **arxiv:2611.09888** — Scenario Orchestration for Closed-loop Policy Evaluation of Autonomous Driving（relevance 66.2）
  命中：closed-loop、carla、simulation、evaluation ｜ frontier 20.6 ｜ 2026-11-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.09888` → paper-analyzer 精读
- [ ] **arxiv:2612.25979** — SeamPrune: One Visual-Token Pruner for Any Driving VLA（relevance 65.9）
  命中：closed-loop、navsim、carla ｜ frontier 69.8 ｜ 2026-12-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.25979` → paper-analyzer 精读
- [ ] **arxiv:2610.22340** — PlayPolicy: Dexterity from Supervised Play（relevance 65.8）
  命中：closed-loop、simulation、sim-to-real、evaluation ｜ frontier 19.2 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.22340` → paper-analyzer 精读
- [ ] **arxiv:2609.33264** — VehDyn: A Driving World Model Benchmark for Vehicle Dynamics（relevance 65.7）
  命中：carla、benchmark、simulation、dataset、evaluation ｜ frontier 18.9 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33264` → paper-analyzer 精读
- [ ] **arxiv:2610.20866** — SHRED: Self-Play for Heterogeneous Road-Users without Expert Demonstrations（relevance 65.7）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 19.1 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20866` → paper-analyzer 精读
- [ ] **arxiv:2609.27275** — BranchDrive: A Branch-Structured Dataset for Action-Conditioned Driving Prediction（relevance 65.5）
  命中：closed-loop、carla、benchmark、dataset、evaluation ｜ frontier 18.2 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27275` → paper-analyzer 精读
- [ ] **arxiv:2609.27296** — Teach-to-Crash: A Closed-Loop Student-Teacher LLM Framework for Collision-Inducing Test Scenario Generation（relevance 65.5）
  命中：closed-loop、carla、simulation、scenario generation ｜ frontier 18.2 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27296` → paper-analyzer 精读
- [ ] **arxiv:2611.10392** — Tiresias: Towards Language-Conditioned World Models（relevance 64.7）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 15.7 ｜ 2026-11-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.10392` → paper-analyzer 精读
- [ ] **arxiv:2611.06453** — Beyond Infraction Scores: Failure-Boundary Profiles for Closed-Loop Evaluation of Driving and Robot Navigation Agents（relevance 64.6）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 15.4 ｜ 2026-11-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.06453` → paper-analyzer 精读
- [ ] **arxiv:2611.02790** — MultiMental-IAS: A Multimodal Driver Mental State Analysis Dataset for Context-Aware Non-IID Evaluation（relevance 64.5）
  命中：carla、benchmark、simulation、dataset、evaluation ｜ frontier 15.1 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02790` → paper-analyzer 精读
- [ ] **arxiv:2612.37446** — Multimodal Unstructured Drive (MUDrive)（relevance 64.5）
  命中：benchmark、dataset、evaluation ｜ frontier 64.9 ｜ 2026-12-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.37446` → paper-analyzer 精读
- [ ] **arxiv:2610.24436** — BodyBridge: Grounded Body Layers for Sim-to-Real Translation of Vulnerable Road Users（relevance 64.3）
  命中：carla、simulation、sim-to-real、evaluation ｜ frontier 14.2 ｜ 2026-10-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.24436` → paper-analyzer 精读
- [ ] **arxiv:2612.37227** — Learning to Generalize across Visual Domains for Vision-Language-Action Models（relevance 64.3）
  命中：benchmark、simulation、evaluation ｜ frontier 64.4 ｜ 2026-12-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.37227` → paper-analyzer 精读
- [ ] **arxiv:2611.06817** — Open-HumanScale: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models（relevance 64.2）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 14.0 ｜ 2026-11-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.06817` → paper-analyzer 精读
- [ ] **arxiv:2609.17757** — Imitation Learning for Autonomous Driving in CARLA（relevance 64.0）
  命中：closed-loop、carla、evaluation ｜ frontier 29.9 ｜ 2026-09-15 ｜ 代码 ✓ https://github.com/xzrderek/RayCarla
  动作：`python -m src.pipeline fetch arxiv:2609.17757` → paper-analyzer 精读
- [ ] **arxiv:2610.13781** — SimVTA: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models（relevance 64.0）
  命中：closed-loop、navsim、simulation、evaluation ｜ frontier 13.3 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13781` → paper-analyzer 精读
- [ ] **arxiv:2611.16742** — Fog-FWL: A Large-Scale Full-Waveform LiDAR Dataset for Recovering Fog-Hidden Objects（relevance 63.8）
  命中：benchmark、sim-to-real、dataset、evaluation ｜ frontier 12.8 ｜ 2026-11-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.16742` → paper-analyzer 精读
- [ ] **arxiv:2611.08286** — Interactive Visual Gym: Evaluating Visual Interaction Models with Simulated Users in Interactive Worlds（relevance 63.3）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 10.9 ｜ 2026-11-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.08286` → paper-analyzer 精读
- [ ] **arxiv:2609.32863** — SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data（relevance 63.0）
  命中：benchmark、simulation、sim-to-real、dataset ｜ frontier 10.1 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32863` → paper-analyzer 精读
- [ ] **arxiv:2604.28196** — HERMES++: Toward a Unified Driving World Model for 3D Scene Understanding and Generation（relevance 62.8）
  命中：benchmark、simulation、evaluation ｜ frontier 25.9 ｜ 2026-04-30 ｜ 代码 ✓ https://github.com/H-EmbodVis/HERMESV2
  动作：`python -m src.pipeline fetch arxiv:2604.28196` → paper-analyzer 精读
- [ ] **arxiv:2609.38463** — TrafficSignBench: Rule-Centric Closed-Loop Evaluation of Traffic-Sign Compliance in Autonomous Driving（relevance 62.8）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 9.5 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38463` → paper-analyzer 精读
- [ ] **arxiv:2609.27656** — InternW0: A Foundational Physical World Model for Efficient Real-World Interactions（relevance 62.7）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 9.0 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27656` → paper-analyzer 精读
- [ ] **arxiv:2609.31814** — DriveHierarchy: A Benchmark for Diagnosing VLM Driving Capabilities from Open-Loop Understanding to Closed-Loop Execution（relevance 62.7）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 9.0 ｜ 2026-09-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.31814` → paper-analyzer 精读
- [ ] **arxiv:2610.20693** — Orbia: Do Generated Videos Form a Consistent 3D World?（relevance 62.6）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 8.8 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20693` → paper-analyzer 精读
- [ ] **arxiv:2612.40964** — MoRA-World: A World Robots Can Practice In（relevance 61.9）
  命中：closed-loop、simulation、evaluation ｜ frontier 56.5 ｜ 2026-12-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.40964` → paper-analyzer 精读
- [ ] **arxiv:2610.18449** — Autonomous Science Bench: Evaluating AI Agents for Autonomous Scientific Discovery（relevance 61.5）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 5.1 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18449` → paper-analyzer 精读
- [ ] **arxiv:2612.22613** — DriveRSI: Recursive Self-Improvement of World Action Models for End-to-end Autonomous Driving（relevance 61.1）
  命中：closed-loop、navsim、benchmark ｜ frontier 53.6 ｜ 2026-12-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.22613` → paper-analyzer 精读
- [ ] **arxiv:2612.22690** — MARCS: Multi-Agent Reasoning for CARLA Simulations of Autonomous Driving from the Waymo Open Motion Dataset（relevance 61.1）
  命中：carla、simulation、dataset ｜ frontier 53.7 ｜ 2026-12-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.22690` → paper-analyzer 精读
- [ ] **arxiv:2612.30369** — Learning Occlusion-Aware Driving with Self-Play: Seeing Less Does Not Teach More（relevance 61.0）
  命中：benchmark、simulation、dataset ｜ frontier 53.2 ｜ 2026-12-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.30369` → paper-analyzer 精读
- [ ] **arxiv:2612.28250** — PhotoDAgger: On-Policy Distillation of Self-Play Driving Policies into End-to-End Planners via Render-to-Photo Feature Translation（relevance 60.6）
  命中：closed-loop、navsim、benchmark ｜ frontier 51.9 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28250` → paper-analyzer 精读
- [ ] **arxiv:2612.29206** — Tail2Drive: A Collaborative Benchmark for Long-Tail Driving（relevance 60.3）
  命中：closed-loop、carla、benchmark ｜ frontier 51.0 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.29206` → paper-analyzer 精读
- [ ] **arxiv:2612.20007** — ROS-EVS: Reliable Off-Trajectory Supervision for Extrapolative View Synthesis for Autonomous Driving（relevance 60.2）
  命中：closed-loop、carla、evaluation ｜ frontier 50.8 ｜ 2026-12-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.20007` → paper-analyzer 精读
- [ ] **arxiv:2612.34088** — Stable but Wrong: Revisiting Flow Matching Uncertainty in Autonomous Driving（relevance 60.2）
  命中：closed-loop、open-loop、simulation ｜ frontier 50.6 ｜ 2026-12-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.34088` → paper-analyzer 精读

### BEV / 占据网络与检测（11 篇）

- [ ] **arxiv:2612.28093** — End-to-End Driving via Decoupled Camera-LiDAR World Modeling（relevance 80.5）
  命中：occupancy、bev、lidar、detection ｜ frontier 68.2 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28093` → paper-analyzer 精读
- [ ] **arxiv:2609.00111** — Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving（relevance 79.0）
  命中：occupancy、bev、3d object detection、detection ｜ frontier 29.9 ｜ 2026-08-31 ｜ 代码 ✓ https://github.com/QwenLM/Qwen-Drive-1.0
  动作：`python -m src.pipeline fetch arxiv:2609.00111` → paper-analyzer 精读
- [ ] **arxiv:2611.30283** — AdvMTO: Multimodal and Temporal Adversarial Object Attacks via 2D Gaussian Splatting for BEV-Based 3D Object Detection（relevance 68.7）
  命中：bev、3d object detection、lidar、detection ｜ frontier 29.1 ｜ 2026-11-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.30283` → paper-analyzer 精读
- [ ] **arxiv:2610.37153** — FastBEVFusion: Simple Multi-Modal Fusion for 3D Object Detection at 50 FPS（relevance 67.2）
  命中：bev、3d object detection、lidar、detection ｜ frontier 24.1 ｜ 2026-10-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.37153` → paper-analyzer 精读
- [ ] **arxiv:2611.20431** — Winning Solution to UrbanTwin Sim2Real LiDAR Challenge 2026 (V2X-Real Track): Site-Calibrated Synthetic Data and Multi-Detector Fusion（relevance 66.7）
  命中：bev、3d object detection、lidar、detection ｜ frontier 22.4 ｜ 2026-11-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.20431` → paper-analyzer 精读
- [ ] **arxiv:2611.04300** — CLOCs-R: Radar-Assisted Camera-LiDAR Fusion for Long-Range Object Detection（relevance 66.2）
  命中：bev、3d object detection、lidar、detection ｜ frontier 20.8 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04300` → paper-analyzer 精读
- [ ] **arxiv:2612.38470** — RoboGeo: Benchmarking Camera-Geometry Robustness in Multi-Camera BEV Perception（relevance 64.9）
  命中：bev、3d object detection、detection ｜ frontier 66.3 ｜ 2026-12-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.38470` → paper-analyzer 精读
- [ ] **arxiv:2610.27617** — Provisioning Robust and Efficient LiDAR Perception for Autonomous Driving（relevance 64.5）
  命中：bev、3d object detection、lidar、detection、tracking ｜ frontier 14.9 ｜ 2026-10-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.27617` → paper-analyzer 精读
- [ ] **arxiv:2609.21000** — Do Spinning Radar Doppler Velocity Measurements Improve Vehicle Detection and Tracking?（relevance 64.3）
  命中：lidar、detection、tracking、multi-object tracking ｜ frontier 14.3 ｜ 2026-09-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21000` → paper-analyzer 精读
- [ ] **arxiv:2609.26325** — Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping（relevance 62.8）
  命中：bev、3d object detection、lidar、detection ｜ frontier 9.5 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26325` → paper-analyzer 精读
- [ ] **pi:cvpr2026-du-sparseworld-tc-trajectory-conditioned-sparse-occupancy-world-model-4924d7ec** — SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model（relevance 60.2）
  命中：occupancy、bev、bird's eye view ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）

### 4D 毫米波与多传感融合（6 篇）

- [ ] **pi:cvpr2026-xia-r4det-4d-radar-camera-fusion-for-high-performance-3d-object-detection-6a644bcd** — R4Det: 4D Radar-Camera Fusion for High-Performance 3D Object Detection（relevance 69.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2604.04797** — Multi-Modal Sensor Fusion using Hybrid Attention for Autonomous Driving（relevance 66.4）
  命中：4d radar、radar、sensor fusion、radar-camera ｜ frontier 21.3 ｜ 2026-04-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2604.04797` → paper-analyzer 精读
- [ ] **arxiv:2610.16012** — Adversarial Robustness of Camera-Radar Sensor Fusion for Autonomous Driving（relevance 65.7）
  命中：radar、sensor fusion、camera-radar、multi-sensor ｜ frontier 19.1 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16012` → paper-analyzer 精读
- [ ] **arxiv:2611.02992** — MS-DOTT: A Multi-Modal Dataset for Off-Road Traversability Estimation（relevance 64.6）
  命中：4d radar、radar、sensor fusion、multi-sensor ｜ frontier 15.2 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02992` → paper-analyzer 精读
- [ ] **arxiv:2601.21454** — 4D-CAAL: 4D Radar-Camera Calibration and Auto-Labeling for Autonomous Driving（relevance 64.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-01-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2601.21454` → paper-analyzer 精读
- [ ] **arxiv:2611.02147** — Refining Roadside 4D Radar Vehicle Classification Using Point-Cloud Dispersion（relevance 63.2）
  命中：4d radar、radar、camera-radar、multi-sensor、point cloud ｜ frontier 10.7 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02147` → paper-analyzer 精读

## 已下载 PDF，待精读（1 篇）

- [ ] **arxiv:2609.39601** — GroundingPI: A Grounding Foundation Model towards Physical Intelligence with Visual Primitives（relevance 71.0）
  命中：closed-loop、open-loop、benchmark、dataset ｜ frontier 36.6 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39601` → paper-analyzer 精读

## 已完成精读（0 篇）

（空）

<!-- aurora:end -->

## 我的精读顺序（人工维护，生成器不碰）

1. 

9. 爸爸手工加的条目
