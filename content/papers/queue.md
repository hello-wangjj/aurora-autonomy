# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

<!-- aurora:begin -->

## 待精读（97 篇）

### 端到端与世界模型（52 篇）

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

### 闭环评测 / 仿真 / 数据集（35 篇）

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

### BEV / 占据网络与检测（4 篇）

- [ ] **arxiv:2612.28093** — End-to-End Driving via Decoupled Camera-LiDAR World Modeling（relevance 80.5）
  命中：occupancy、bev、lidar、detection ｜ frontier 68.2 ｜ 2026-12-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2612.28093` → paper-analyzer 精读
- [ ] **arxiv:2609.00111** — Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving（relevance 79.0）
  命中：occupancy、bev、3d object detection、detection ｜ frontier 29.9 ｜ 2026-08-31 ｜ 代码 ✓ https://github.com/QwenLM/Qwen-Drive-1.0
  动作：`python -m src.pipeline fetch arxiv:2609.00111` → paper-analyzer 精读
- [ ] **arxiv:2611.04300** — CLOCs-R: Radar-Assisted Camera-LiDAR Fusion for Long-Range Object Detection（relevance 66.2）
  命中：bev、3d object detection、lidar、detection ｜ frontier 20.8 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04300` → paper-analyzer 精读
- [ ] **arxiv:2609.21000** — Do Spinning Radar Doppler Velocity Measurements Improve Vehicle Detection and Tracking?（relevance 64.3）
  命中：lidar、detection、tracking、multi-object tracking ｜ frontier 14.3 ｜ 2026-09-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21000` → paper-analyzer 精读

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
