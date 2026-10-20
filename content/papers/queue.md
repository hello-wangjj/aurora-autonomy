# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

<!-- aurora:begin -->

## 待精读（117 篇）

### 端到端与世界模型（68 篇）

- [ ] **arxiv:2610.10390** — Explicit Geometric Chain-of-Thought for Vision-Language-Action in Autonomous Driving（relevance 85.1）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 50.4 ｜ 2026-10-07 ｜ 代码 ✓ https://github.com/TabGuigui/GeoCoTDrive
  动作：`python -m src.pipeline fetch arxiv:2610.10390` → paper-analyzer 精读
- [ ] **arxiv:2610.20609** — SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving（relevance 82.1）
  命中：end-to-end autonomous、vision-language-action、vla、world model ｜ frontier 73.6 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20609` → paper-analyzer 精读
- [ ] **arxiv:2610.25734** — Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving（relevance 82.1）
  命中：vision-language-action、vla、world model、planning、trajectory ｜ frontier 73.8 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25734` → paper-analyzer 精读
- [ ] **arxiv:2610.17688** — OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching（relevance 81.1）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 70.3 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17688` → paper-analyzer 精读
- [ ] **arxiv:2604.00813** — DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 33.4 ｜ 2026-04-01 ｜ 代码 ✓ https://github.com/wzzheng/LDM
  动作：`python -m src.pipeline fetch arxiv:2604.00813` → paper-analyzer 精读
- [ ] **arxiv:2610.17903** — DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving（relevance 79.7）
  命中：world model、trajectory、imitation learning、reinforcement learning ｜ frontier 65.7 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17903` → paper-analyzer 精读
- [ ] **arxiv:2610.16985** — AUGUstus: Autonomous Driving VLA Model with Unified Generation and Understanding（relevance 79.2）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 64.1 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16985` → paper-analyzer 精读
- [ ] **arxiv:2512.16760** — Vision-Language-Action Models for Autonomous Driving: Past, Present, and Future（relevance 78.8）
  命中：vision-language-action、vla、driving policy、planning ｜ frontier 29.3 ｜ 2025-12-18 ｜ 代码 ✓ https://github.com/worldbench/awesome-vla-for-ad
  动作：`python -m src.pipeline fetch arxiv:2512.16760` → paper-analyzer 精读
- [ ] **arxiv:2603.25740** — Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving（relevance 78.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 29.3 ｜ 2026-03-26 ｜ 代码 ✓ https://github.com/tasl-lab/DMW
  动作：`python -m src.pipeline fetch arxiv:2603.25740` → paper-analyzer 精读
- [ ] **arxiv:2512.13636** — MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning（relevance 77.6）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2025-12-15 ｜ 代码 ✓ https://github.com/xiaomi-mlab/MindDrive
  动作：`python -m src.pipeline fetch arxiv:2512.13636` → paper-analyzer 精读
- [ ] **arxiv:2601.22032** — Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving（relevance 77.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-01-29 ｜ 代码 ✓ https://github.com/linhanwang/Drive-JEPA
  动作：`python -m src.pipeline fetch arxiv:2601.22032` → paper-analyzer 精读
- [ ] **pi:28qUA2bSe5** — AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning（relevance 77.6）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 42.0 ｜ 2026-03-02 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.18167** — Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving（relevance 77.4）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 57.9 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18167` → paper-analyzer 精读
- [ ] **arxiv:2610.23262** — Expand-and-Prune: Test-Time Candidate-Space Adaptation for End-to-End Autonomous Driving（relevance 76.9）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 56.3 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.23262` → paper-analyzer 精读
- [ ] **arxiv:2610.16908** — ConDenseDrive: Knowledge-Dense, Token-Sparse Visual Encoder for End-to-End Autonomous Driving（relevance 76.6）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 55.3 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16908` → paper-analyzer 精读
- [ ] **arxiv:2608.07468** — SimWAM: A Simple World Action Model for End-to-End Autonomous Driving（relevance 76.5）
  命中：end-to-end autonomous、planning、trajectory、reinforcement learning ｜ frontier 21.6 ｜ 2026-08-07 ｜ 代码 ✓ https://github.com/H-EmbodVis/SimWAM
  动作：`python -m src.pipeline fetch arxiv:2608.07468` → paper-analyzer 精读
- [ ] **arxiv:2610.18866** — AutoAgent0: An Agentic Runtime for Safe Closed-Loop Driving（relevance 76.1）
  命中：end-to-end driving、driving policy、planning、trajectory ｜ frontier 53.6 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18866` → paper-analyzer 精读
- [ ] **arxiv:2610.13409** — ManeuverFlow: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving（relevance 76.0）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 53.4 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13409` → paper-analyzer 精读
- [ ] **arxiv:2610.06469** — Odyssey: A Closed-Loop Benchmark for Long-Horizon Real-World Driving with Explicit Navigation Routes（relevance 75.5）
  命中：end-to-end driving、vision-language-action、vla、planning、trajectory ｜ frontier 51.7 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06469` → paper-analyzer 精读
- [ ] **arxiv:2610.11382** — PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving（relevance 75.4）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 51.4 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11382` → paper-analyzer 精读
- [ ] **arxiv:2610.14871** — MORE: Learning Motion-Oriented Registers for Driving World Models and Planning（relevance 75.3）
  命中：end-to-end driving、world model、planning、trajectory ｜ frontier 51.0 ｜ 2026-10-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.14871` → paper-analyzer 精读
- [ ] **arxiv:2610.14802** — YOUDrive: Driving Style as a Composable Direction for End-to-End Autonomous Driving（relevance 75.2）
  命中：end-to-end driving、end-to-end autonomous、driving policy、trajectory ｜ frontier 50.8 ｜ 2026-10-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.14802` → paper-analyzer 精读
- [ ] **arxiv:2610.18650** — ForkCast: Predictive Recovery for Vision-Language-Action Policies via Counterfactual Futures（relevance 75.0）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 50.1 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18650` → paper-analyzer 精读
- [ ] **pi:cvpr2026-yang-drivemoe-mixture-of-experts-for-vision-language-action-model-in-end-to-end-autonomous-8062a7e5** — DriveMoE: Mixture-of-Experts for Vision-Language-Action Model in End-to-End Autonomous Driving（relevance 75.0）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 33.4 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.26299** — ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model（relevance 74.8）
  命中：end-to-end autonomous、world model、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 49.2 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26299` → paper-analyzer 精读
- [ ] **arxiv:2610.13453** — Reflect-VLA: Internalizing Reflective Guidance via Dual-Path On-Policy Self-Distillation for Autonomous Driving（relevance 74.7）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 49.0 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13453` → paper-analyzer 精读
- [ ] **arxiv:2609.32681** — RCVLA: 4D Radar-Grounded Semantic Reasoning and Trajectory Arbitration for Autonomous Driving（relevance 74.2）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 47.5 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32681` → paper-analyzer 精读
- [ ] **arxiv:2610.09943** — Many Ways to Succeed: Diversity-Driven RL Fine-Tuning for VLA Generalization（relevance 73.7）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 45.7 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09943` → paper-analyzer 精读
- [ ] **arxiv:2609.36851** — RoXDrive: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts（relevance 73.4）
  命中：end-to-end autonomous、world model、driving policy、trajectory、imitation learning、reinforcement learning ｜ frontier 44.7 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.36851` → paper-analyzer 精读
- [ ] **pi:CAz7UGRdLs** — Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)（relevance 72.6）
  命中：end-to-end autonomous、world model、planning、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2026-03-05 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.38641** — Vision-Language-Action Autonomous Driving Agent with Language-based Memory（relevance 72.3）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 40.9 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38641` → paper-analyzer 精读
- [ ] **arxiv:2610.09940** — Juno: Taming Predictive Latents for Vision-Language-Action Models（relevance 71.6）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 38.7 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09940` → paper-analyzer 精读
- [ ] **arxiv:2605.31271** — DriveMA: Driving Vision-Language-Action Models with verifiable Meta-Actions（relevance 71.4）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 38.0 ｜ 2026-05-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.31271` → paper-analyzer 精读
- [ ] **arxiv:2609.22582** — Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift（relevance 71.4）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 38.1 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22582` → paper-analyzer 精读
- [ ] **arxiv:2609.35003** — Learning to Act under Visual Interruptions with Vision-Language-Action Models（relevance 71.3）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 37.6 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35003` → paper-analyzer 精读
- [ ] **arxiv:2609.21712** — ZYT-World: A Real-Time Controllable World Model for Closed-Loop Autonomous-Driving Simulation（relevance 70.8）
  命中：vision-language-action、world model、driving policy、trajectory ｜ frontier 36.0 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21712` → paper-analyzer 精读
- [ ] **arxiv:2609.35078** — RefineDrive: Reliable Failure-Guided Learning for Vision-Language-Action Driving（relevance 70.6）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 35.3 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35078` → paper-analyzer 精读
- [ ] **arxiv:2609.34085** — AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving（relevance 70.5）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory、imitation learning ｜ frontier 34.9 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34085` → paper-analyzer 精读
- [ ] **arxiv:2609.34387** — CAR-VLA: Complexity-Aware and Risk-Adaptive Reasoning for Autonomous Driving（relevance 70.5）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 35.0 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34387` → paper-analyzer 精读
- [ ] **arxiv:2609.33854** — ReDrive: Shaping Representations with World Modeling for End-to-End Driving（relevance 70.4）
  命中：end-to-end driving、world model、driving policy、planning ｜ frontier 34.7 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33854` → paper-analyzer 精读
- [ ] **arxiv:2609.39178** — Exploiting Vulnerabilities: Universal Adversarial Attacks on Vision-Language-Action Models in Robotics（relevance 69.1）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 30.3 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39178` → paper-analyzer 精读
- [ ] **arxiv:2609.23488** — FeasibleFlow: One-Step Joint Transport of Configuration Feasibility and Trajectories for End-to-End Driving（relevance 69.0）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 30.0 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23488` → paper-analyzer 精读
- [ ] **arxiv:2511.22532** — CoT4AD: A Vision-Language-Action Model with Explicit Chain-of-Thought Reasoning for Autonomous Driving（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 29.3 ｜ 2025-11-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.22532` → paper-analyzer 精读
- [ ] **arxiv:2605.22089** — LVDrive: Latent Visual Representation Enhanced Vision-Language-Action Autonomous Driving Model（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.3 ｜ 2026-05-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.22089` → paper-analyzer 精读
- [ ] **arxiv:2607.20988** — HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.4 ｜ 2026-07-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.20988` → paper-analyzer 精读
- [ ] **arxiv:2610.06926** — SWAP: Stepwise Action Policy Routing for Vision-Language-Action Models（relevance 68.6）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 28.8 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06926` → paper-analyzer 精读
- [ ] **arxiv:2609.28314** — TANDEM: Task and Motion Planning with As-Needed Demonstrations for Efficient Vision-Language-Action Model Fine-tuning（relevance 68.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 26.8 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.28314` → paper-analyzer 精读
- [ ] **arxiv:2607.08072** — Post-Training in End-to-End Autonomous Driving（relevance 67.8）
  命中：end-to-end autonomous、vision-language-action、driving policy、trajectory ｜ frontier 25.9 ｜ 2026-07-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.08072` → paper-analyzer 精读
- [ ] **arxiv:2605.29114** — ReasonBreak: Probing Vulnerabilities in Reasoning-Enabled Vision-Language-Action Models for Autonomous Driving（relevance 67.6）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 25.3 ｜ 2026-05-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.29114` → paper-analyzer 精读
- [ ] **arxiv:2606.30421** — OWMDrive: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model（relevance 67.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-06-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2606.30421` → paper-analyzer 精读
- [ ] **arxiv:2609.22879** — Prioritized Rollouts for Efficient World Model-based Vision-Language-Action Policy Optimization（relevance 67.0）
  命中：vision-language-action、vla、world model、reinforcement learning ｜ frontier 23.3 ｜ 2026-09-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22879` → paper-analyzer 精读
- [ ] **arxiv:2511.19912** — Reasoning-VLA: A Fast and General Vision-Language-Action Reasoning Model for Autonomous Driving（relevance 66.6）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 21.9 ｜ 2025-11-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.19912` → paper-analyzer 精读
- [ ] **arxiv:2609.23944** — Topology-Informed Visual Prompting For Vision Language Action Policies（relevance 66.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 19.9 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23944` → paper-analyzer 精读
- [ ] **arxiv:2609.24118** — CARE: Experience-Guided Atomic Corrective Execution for Vision-Language-Action Policies（relevance 66.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 20.0 ｜ 2026-09-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.24118` → paper-analyzer 精读
- [ ] **arxiv:2610.26487** — SPAR: Structural Pruning and Action Recovery for Vision-Language-Action Models（relevance 65.0）
  命中：vision-language-action、vla、reinforcement learning ｜ frontier 66.8 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.26487` → paper-analyzer 精读
- [ ] **arxiv:2610.26287** — Robotic Photography System based on Vision-Language-Action Model（relevance 64.7）
  命中：vision-language-action、vla、planning ｜ frontier 65.7 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.26287` → paper-analyzer 精读
- [ ] **arxiv:2604.02190** — UniDriveVLA: Unifying Understanding, Perception, and Action Planning for Autonomous Driving（relevance 64.0）
  命中：vision-language-action、vla、planning ｜ frontier 29.9 ｜ 2026-04-02 ｜ 代码 ✓ https://github.com/xiaomi-research/unidrivevla
  动作：`python -m src.pipeline fetch arxiv:2604.02190` → paper-analyzer 精读
- [ ] **arxiv:2610.26844** — AnyGoal: On World Model Generalization Beyond Expert Rollouts（relevance 63.0）
  命中：world model、planning、trajectory ｜ frontier 59.9 ｜ 2026-10-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.26844` → paper-analyzer 精读
- [ ] **arxiv:2610.25407** — AeroDASH: Asynchronous Vision-Language-Action Control for Continuous UAV Flight（relevance 62.9）
  命中：vision-language-action、vla、trajectory ｜ frontier 59.7 ｜ 2026-10-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25407` → paper-analyzer 精读
- [ ] **arxiv:2610.18774** — GreenWAM: A World Foundation Model for Robotics（relevance 62.8）
  命中：vision-language-action、world model、trajectory ｜ frontier 59.2 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18774` → paper-analyzer 精读
- [ ] **arxiv:2610.22041** — Plans Are Not Executions: Adapting Frozen World-Model Planners to Controller-Induced Execution Shift（relevance 62.5）
  命中：world model、planning、trajectory ｜ frontier 58.4 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.22041` → paper-analyzer 精读
- [ ] **arxiv:2609.06055** — DriveZero: End-to-End Driving Beyond Human Demonstrations（relevance 62.0）
  命中：end-to-end driving、end-to-end autonomous、trajectory ｜ frontier 23.5 ｜ 2026-09-05 ｜ 代码 ✓ https://github.com/XiaomiAutoL3/DriveZero
  动作：`python -m src.pipeline fetch arxiv:2609.06055` → paper-analyzer 精读
- [ ] **arxiv:2610.20442** — Towards Agentic Robots: Model, Data, Environment, and Harness（relevance 61.6）
  命中：vision-language-action、world model、planning ｜ frontier 55.3 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20442` → paper-analyzer 精读
- [ ] **arxiv:2610.18790** — EqC: Equilibrium Energy Control for Introspective Lifelong Robot Learning（relevance 60.9）
  命中：vision-language-action、vla、trajectory ｜ frontier 52.9 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18790` → paper-analyzer 精读
- [ ] **arxiv:2610.19746** — One-shot Human Video-Guided Adaptation for Vision-Language-Action Models（relevance 60.5）
  命中：vision-language-action、vla、trajectory ｜ frontier 51.7 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.19746` → paper-analyzer 精读
- [ ] **arxiv:2610.19825** — What Matters for World Modeling in Vision-Language-Action Models?（relevance 60.5）
  命中：vision-language-action、vla、world model ｜ frontier 51.8 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.19825` → paper-analyzer 精读
- [ ] **pi:cvpr2026-liu-drivepi-spatial-aware-4d-mllm-for-unified-autonomous-driving-understanding-perception-ae46d50e** — DrivePI: Spatial-aware 4D MLLM for Unified Autonomous Driving Understanding, Perception, Prediction and Planning（relevance 60.2）
  命中：vision-language-action、vla、planning ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.21522** — Multi-Teacher On-Policy Distillation for Flow-Based Vision-Language-Action Models（relevance 60.0）
  命中：vision-language-action、vla、trajectory ｜ frontier 50.1 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.21522` → paper-analyzer 精读

### 闭环评测 / 仿真 / 数据集（41 篇）

- [ ] **arxiv:2610.25534** — AQUAACT: A Joystick-Level Underwater Teleoperation Dataset and Closed-Loop Benchmark（relevance 81.8）
  命中：closed-loop、benchmark、simulation、dataset ｜ frontier 72.8 ｜ 2026-10-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25534` → paper-analyzer 精读
- [ ] **arxiv:2604.17915** — OneDrive: Unified Multi-Paradigm Driving with Vision-Language-Action Models（relevance 80.0）
  命中：closed-loop、open-loop、navsim、benchmark、evaluation ｜ frontier 33.4 ｜ 2026-04-20 ｜ 代码 ✓ https://github.com/Z1zyw/OneDrive
  动作：`python -m src.pipeline fetch arxiv:2604.17915` → paper-analyzer 精读
- [ ] **arxiv:2606.19641** — Scaling Self-Play for End-to-End Driving（relevance 79.0）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real、dataset ｜ frontier 29.9 ｜ 2026-06-17 ｜ 代码 ✓ https://github.com/montrealrobotics/gigapixel
  动作：`python -m src.pipeline fetch arxiv:2606.19641` → paper-analyzer 精读
- [ ] **arxiv:2610.21741** — Comfortably Stuck: Evaluation Pitfalls in Bench2Drive's Closed-Loop Protocol（relevance 78.7）
  命中：closed-loop、open-loop、carla、benchmark、simulation、evaluation ｜ frontier 62.4 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.21741` → paper-analyzer 精读
- [ ] **arxiv:2610.18030** — FlowSim: Rendering-Free Closed-Loop Simulation for Evaluating End-to-End Driving Systems（relevance 78.5）
  命中：closed-loop、navsim、simulation、evaluation ｜ frontier 61.5 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18030` → paper-analyzer 精读
- [ ] **arxiv:2610.11583** — SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving（relevance 78.3）
  命中：closed-loop、open-loop、navsim、benchmark、simulation、evaluation ｜ frontier 60.9 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11583` → paper-analyzer 精读
- [ ] **arxiv:2610.16634** — Language2Drive: Do Vision-Language-Action Models Really Follow the Instructions in Autonomous Driving?（relevance 77.8）
  命中：closed-loop、open-loop、carla、benchmark、simulation、evaluation ｜ frontier 59.4 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16634` → paper-analyzer 精读
- [ ] **arxiv:2610.22340** — Dexterity from Supervised Play（relevance 77.6）
  命中：closed-loop、simulation、sim-to-real、evaluation ｜ frontier 58.7 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.22340` → paper-analyzer 精读
- [ ] **arxiv:2610.24436** — BodyBridge: Grounded Body Layers for Sim-to-Real Translation of Vulnerable Road Users（relevance 77.4）
  命中：carla、simulation、sim-to-real、evaluation ｜ frontier 57.9 ｜ 2026-10-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.24436` → paper-analyzer 精读
- [ ] **arxiv:2610.20866** — SHRED: Self-Play for Heterogeneous Road-Users without Expert Demonstrations（relevance 76.9）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 56.3 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20866` → paper-analyzer 精读
- [ ] **arxiv:2610.13232** — FPD-Drive: Future Policy Distillation for End-to-End Autonomous Driving（relevance 74.6）
  命中：closed-loop、navsim、benchmark、evaluation ｜ frontier 48.8 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13232` → paper-analyzer 精读
- [ ] **arxiv:2610.20693** — Orbia: Do Generated Videos Form a Consistent 3D World?（relevance 73.5）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 45.1 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20693` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xu-wod-e2e-waymo-open-dataset-for-end-to-end-driving-in-challenging-long-tail-d8dec2e9** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 72.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-lu-activead-planning-oriented-active-learning-for-end-to-end-autonomous-driving-33fe58f1** — ActiveAD: Planning-Oriented Active Learning for End-to-End Autonomous Driving（relevance 72.6）
  命中：closed-loop、open-loop、carla、dataset、evaluation ｜ frontier 25.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.38472** — Diffusion-2BC: Hybrid Diffusion and Regression Training for Offline Behavior Cloning in Autonomous Driving（relevance 72.2）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 40.8 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38472` → paper-analyzer 精读
- [ ] **arxiv:2610.04366** — Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation（relevance 72.0）
  命中：closed-loop、simulation、dataset、evaluation、scenario generation ｜ frontier 40.0 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.04366` → paper-analyzer 精读
- [ ] **arxiv:2610.00575** — Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation（relevance 71.9）
  命中：closed-loop、open-loop、benchmark、simulation、evaluation ｜ frontier 39.6 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.00575` → paper-analyzer 精读
- [ ] **arxiv:2610.13781** — SimVTA: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models（relevance 71.4）
  命中：closed-loop、navsim、simulation、evaluation ｜ frontier 38.0 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13781` → paper-analyzer 精读
- [ ] **arxiv:2610.18449** — Autonomous Science Bench: Evaluating AI Agents for Autonomous Scientific Discovery（relevance 71.2）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 37.5 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18449` → paper-analyzer 精读
- [ ] **arxiv:2609.26792** — DreamStream: Towards Policy-Oriented Generative Simulation for End-to-End Driving（relevance 70.7）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real ｜ frontier 35.6 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26792` → paper-analyzer 精读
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
- [ ] **arxiv:2609.33264** — VehDyn: A Driving World Model Benchmark for Vehicle Dynamics（relevance 69.0）
  命中：carla、benchmark、simulation、dataset、evaluation ｜ frontier 29.9 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33264` → paper-analyzer 精读
- [ ] **arxiv:2607.07601** — CARLA-GS: Decoupling Representation, Reasoning, and Physics Simulation for Autonomous Driving Corner-Case Synthesis（relevance 68.8）
  命中：carla、simulation、dataset、evaluation ｜ frontier 29.4 ｜ 2026-07-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.07601` → paper-analyzer 精读
- [ ] **arxiv:2609.27275** — BranchDrive: A Branch-Structured Dataset for Action-Conditioned Driving Prediction（relevance 68.0）
  命中：closed-loop、carla、benchmark、dataset、evaluation ｜ frontier 26.5 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27275` → paper-analyzer 精读
- [ ] **arxiv:2609.27296** — Teach-to-Crash: A Closed-Loop Student-Teacher LLM Framework for Collision-Inducing Test Scenario Generation（relevance 68.0）
  命中：closed-loop、carla、simulation、scenario generation ｜ frontier 26.5 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27296` → paper-analyzer 精读
- [ ] **arxiv:2510.26125** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 67.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2025-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2510.26125` → paper-analyzer 精读
- [ ] **arxiv:2609.38463** — TrafficSignBench: Rule-Centric Closed-Loop Evaluation of Traffic-Sign Compliance in Autonomous Driving（relevance 66.8）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 22.6 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38463` → paper-analyzer 精读
- [ ] **arxiv:2609.32863** — SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data（relevance 66.2）
  命中：benchmark、simulation、sim-to-real、dataset ｜ frontier 20.7 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32863` → paper-analyzer 精读
- [ ] **arxiv:2609.31814** — DriveHierarchy: A Benchmark for Diagnosing VLM Driving Capabilities from Open-Loop Understanding to Closed-Loop Execution（relevance 65.5）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 18.3 ｜ 2026-09-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.31814` → paper-analyzer 精读
- [ ] **arxiv:2609.17757** — Imitation Learning for Autonomous Driving in CARLA（relevance 65.3）
  命中：closed-loop、carla、evaluation ｜ frontier 34.5 ｜ 2026-09-15 ｜ 代码 ✓ https://github.com/xzrderek/RayCarla
  动作：`python -m src.pipeline fetch arxiv:2609.17757` → paper-analyzer 精读
- [ ] **arxiv:2609.27656** — InternW0: A Foundational Physical World Model for Efficient Real-World Interactions（relevance 65.1）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 17.0 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27656` → paper-analyzer 精读
- [ ] **arxiv:2610.26765** — HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation（relevance 64.6）
  命中：benchmark、simulation、sim-to-real ｜ frontier 65.2 ｜ 2026-10-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.26765` → paper-analyzer 精读
- [ ] **arxiv:2610.19224** — End-to-End Vision-Language-Action Policies for Autonomous Lunar Rover Docking（relevance 64.0）
  命中：closed-loop、simulation、evaluation ｜ frontier 63.3 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.19224` → paper-analyzer 精读
- [ ] **arxiv:2610.18373** — DR-VLA: Learning Human-Like Quadruped Navigation from Egocentric Web Videos via Domain-Invariant Scene Representations（relevance 63.7）
  命中：closed-loop、open-loop、navsim ｜ frontier 62.5 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18373` → paper-analyzer 精读
- [ ] **arxiv:2610.23537** — PanoBench: A Panoptic Occupancy Prediction Benchmark for Autonomous Driving（relevance 63.4）
  命中：benchmark、dataset、evaluation ｜ frontier 61.2 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.23537` → paper-analyzer 精读
- [ ] **arxiv:2604.28196** — HERMES++: Toward a Unified Driving World Model for 3D Scene Understanding and Generation（relevance 62.8）
  命中：benchmark、simulation、evaluation ｜ frontier 25.9 ｜ 2026-04-30 ｜ 代码 ✓ https://github.com/H-EmbodVis/HERMESV2
  动作：`python -m src.pipeline fetch arxiv:2604.28196` → paper-analyzer 精读
- [ ] **arxiv:2610.09695** — Do Better Visual Representations Always Lead to Better End-to-End Autonomous Driving?（relevance 61.3）
  命中：closed-loop、navsim、evaluation ｜ frontier 54.3 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09695` → paper-analyzer 精读

### BEV / 占据网络与检测（5 篇）

- [ ] **arxiv:2609.00111** — Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving（relevance 79.5）
  命中：occupancy、bev、3d object detection、detection ｜ frontier 31.5 ｜ 2026-08-31 ｜ 代码 ✓ https://github.com/QwenLM/Qwen-Drive-1.0
  动作：`python -m src.pipeline fetch arxiv:2609.00111` → paper-analyzer 精读
- [ ] **arxiv:2609.21000** — Do Spinning Radar Doppler Velocity Measurements Improve Vehicle Detection and Tracking?（relevance 65.9）
  命中：lidar、detection、tracking、multi-object tracking ｜ frontier 19.7 ｜ 2026-09-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21000` → paper-analyzer 精读
- [ ] **arxiv:2609.26325** — Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping（relevance 65.2）
  命中：bev、3d object detection、lidar、detection ｜ frontier 17.4 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26325` → paper-analyzer 精读
- [ ] **arxiv:2610.16906** — Mining Cross-Modal Perception Gaps in Autonomous Driving: When Camera and LiDAR Disagree（relevance 61.8）
  命中：3d object detection、lidar、detection ｜ frontier 56.0 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16906` → paper-analyzer 精读
- [ ] **pi:cvpr2026-du-sparseworld-tc-trajectory-conditioned-sparse-occupancy-world-model-4924d7ec** — SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model（relevance 60.2）
  命中：occupancy、bev、bird's eye view ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）

### 4D 毫米波与多传感融合（3 篇）

- [ ] **arxiv:2610.16012** — Adversarial Robustness of Camera-Radar Sensor Fusion for Autonomous Driving（relevance 74.9）
  命中：radar、sensor fusion、camera-radar、multi-sensor ｜ frontier 49.6 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16012` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xia-r4det-4d-radar-camera-fusion-for-high-performance-3d-object-detection-6a644bcd** — R4Det: 4D Radar-Camera Fusion for High-Performance 3D Object Detection（relevance 69.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2601.21454** — 4D-CAAL: 4D Radar-Camera Calibration and Auto-Labeling for Autonomous Driving（relevance 64.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-01-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2601.21454` → paper-analyzer 精读

## 已下载 PDF，待精读（1 篇）

- [ ] **arxiv:2609.39601** — GroundingPI: A Grounding Foundation Model towards Physical Intelligence with Visual Primitives（relevance 80.8）
  命中：closed-loop、open-loop、benchmark、dataset ｜ frontier 69.3 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39601` → paper-analyzer 精读

## 已完成精读（0 篇）

（空）

<!-- aurora:end -->

## 我的精读顺序（人工维护，生成器不碰）

1. 

9. 爸爸手工加的条目
