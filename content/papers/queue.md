# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

<!-- aurora:begin -->

## 待精读（90 篇）

### 端到端与世界模型（54 篇）

- [ ] **arxiv:2610.11382** — PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving（relevance 83.5）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 78.4 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11382` → paper-analyzer 精读
- [ ] **arxiv:2610.10390** — Explicit Geometric Chain-of-Thought for Vision-Language-Action in Autonomous Driving（relevance 82.9）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 76.3 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.10390` → paper-analyzer 精读
- [ ] **arxiv:2610.06469** — Odyssey: A Closed-Loop Benchmark for Long-Horizon Real-World Driving with Explicit Navigation Routes（relevance 82.3）
  命中：end-to-end driving、vision-language-action、vla、planning、trajectory ｜ frontier 74.2 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06469` → paper-analyzer 精读
- [ ] **arxiv:2610.09943** — Many Ways to Succeed: Diversity-Driven RL Fine-Tuning for VLA Generalization（relevance 81.4）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 71.3 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09943` → paper-analyzer 精读
- [ ] **arxiv:2604.00813** — DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 33.4 ｜ 2026-04-01 ｜ 代码 ✓ https://github.com/wzzheng/LDM
  动作：`python -m src.pipeline fetch arxiv:2604.00813` → paper-analyzer 精读
- [ ] **arxiv:2610.09940** — Juno: Taming Predictive Latents for Vision-Language-Action Models（relevance 78.9）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 63.0 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09940` → paper-analyzer 精读
- [ ] **arxiv:2512.16760** — Vision-Language-Action Models for Autonomous Driving: Past, Present, and Future（relevance 78.8）
  命中：vision-language-action、vla、driving policy、planning ｜ frontier 29.3 ｜ 2025-12-18 ｜ 代码 ✓ https://github.com/worldbench/awesome-vla-for-ad
  动作：`python -m src.pipeline fetch arxiv:2512.16760` → paper-analyzer 精读
- [ ] **arxiv:2603.25740** — Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving（relevance 78.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 29.3 ｜ 2026-03-26 ｜ 代码 ✓ https://github.com/tasl-lab/DMW
  动作：`python -m src.pipeline fetch arxiv:2603.25740` → paper-analyzer 精读
- [ ] **arxiv:2609.32681** — RCVLA: 4D Radar-Grounded Semantic Reasoning and Trajectory Arbitration for Autonomous Driving（relevance 77.8）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 59.5 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32681` → paper-analyzer 精读
- [ ] **arxiv:2609.36851** — RoXDrive: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts（relevance 77.7）
  命中：end-to-end autonomous、world model、driving policy、trajectory、imitation learning、reinforcement learning ｜ frontier 59.1 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.36851` → paper-analyzer 精读
- [ ] **arxiv:2512.13636** — MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning（relevance 77.6）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2025-12-15 ｜ 代码 ✓ https://github.com/xiaomi-mlab/MindDrive
  动作：`python -m src.pipeline fetch arxiv:2512.13636` → paper-analyzer 精读
- [ ] **pi:28qUA2bSe5** — AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning（relevance 77.6）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 42.0 ｜ 2026-03-02 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.26299** — ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model（relevance 77.5）
  命中：end-to-end autonomous、world model、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 58.3 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26299` → paper-analyzer 精读
- [ ] **arxiv:2609.38641** — Vision-Language-Action Autonomous Driving Agent with Language-based Memory（relevance 76.8）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 56.0 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38641` → paper-analyzer 精读
- [ ] **arxiv:2608.07468** — SimWAM: A Simple World Action Model for End-to-End Autonomous Driving（relevance 76.6）
  命中：end-to-end autonomous、planning、trajectory、reinforcement learning ｜ frontier 21.9 ｜ 2026-08-07 ｜ 代码 ✓ https://github.com/H-EmbodVis/SimWAM
  动作：`python -m src.pipeline fetch arxiv:2608.07468` → paper-analyzer 精读
- [ ] **arxiv:2609.35003** — Learning to Act under Visual Interruptions with Vision-Language-Action Models（relevance 75.2）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 50.6 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35003` → paper-analyzer 精读
- [ ] **pi:cvpr2026-yang-drivemoe-mixture-of-experts-for-vision-language-action-model-in-end-to-end-autonomous-8062a7e5** — DriveMoE: Mixture-of-Experts for Vision-Language-Action Model in End-to-End Autonomous Driving（relevance 75.0）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 33.4 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.35078** — RefineDrive: Reliable Failure-Guided Learning for Vision-Language-Action Driving（relevance 74.7）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 49.0 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35078` → paper-analyzer 精读
- [ ] **arxiv:2609.34387** — CAR-VLA: Complexity-Aware and Risk-Adaptive Reasoning for Autonomous Driving（relevance 74.5）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 48.5 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34387` → paper-analyzer 精读
- [ ] **arxiv:2609.34085** — AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving（relevance 74.4）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory、imitation learning ｜ frontier 48.1 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34085` → paper-analyzer 精读
- [ ] **arxiv:2609.33854** — ReDrive: Shaping Representations with World Modeling for End-to-End Driving（relevance 74.3）
  命中：end-to-end driving、world model、driving policy、planning ｜ frontier 47.7 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33854` → paper-analyzer 精读
- [ ] **arxiv:2610.06926** — SWAP: Stepwise Action Policy Routing for Vision-Language-Action Models（relevance 74.0）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 46.6 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06926` → paper-analyzer 精读
- [ ] **arxiv:2609.22582** — Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift（relevance 73.5）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 45.1 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22582` → paper-analyzer 精读
- [ ] **arxiv:2609.39178** — Exploiting Vulnerabilities: Universal Adversarial Attacks on Vision-Language-Action Models in Robotics（relevance 73.5）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 45.0 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39178` → paper-analyzer 精读
- [ ] **arxiv:2609.21712** — ZYT-World: A Real-Time Controllable World Model for Closed-Loop Autonomous-Driving Simulation（relevance 72.8）
  命中：vision-language-action、world model、driving policy、trajectory ｜ frontier 42.6 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21712` → paper-analyzer 精读
- [ ] **pi:CAz7UGRdLs** — Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)（relevance 72.6）
  命中：end-to-end autonomous、world model、planning、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2026-03-05 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.23488** — FeasibleFlow: One-Step Joint Transport of Configuration Feasibility and Trajectories for End-to-End Driving（relevance 71.3）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 37.8 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23488` → paper-analyzer 精读
- [ ] **arxiv:2609.28314** — TANDEM: Task and Motion Planning with As-Needed Demonstrations for Efficient Vision-Language-Action Model Fine-tuning（relevance 71.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 36.6 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.28314` → paper-analyzer 精读
- [ ] **arxiv:2609.22879** — Prioritized Rollouts for Efficient World Model-based Vision-Language-Action Policy Optimization（relevance 69.1）
  命中：vision-language-action、vla、world model、reinforcement learning ｜ frontier 30.2 ｜ 2026-09-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22879` → paper-analyzer 精读
- [ ] **arxiv:2607.20988** — HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving（relevance 68.9）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.6 ｜ 2026-07-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.20988` → paper-analyzer 精读
- [ ] **arxiv:2605.22089** — LVDrive: Latent Visual Representation Enhanced Vision-Language-Action Autonomous Driving Model（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.3 ｜ 2026-05-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.22089` → paper-analyzer 精读
- [ ] **arxiv:2609.24118** — CARE: Experience-Guided Atomic Corrective Execution for Vision-Language-Action Policies（relevance 68.4）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 27.9 ｜ 2026-09-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.24118` → paper-analyzer 精读
- [ ] **arxiv:2609.23944** — Topology-Informed Visual Prompting For Vision Language Action Policies（relevance 68.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 27.6 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23944` → paper-analyzer 精读
- [ ] **arxiv:2607.08072** — Post-Training in End-to-End Autonomous Driving（relevance 67.8）
  命中：end-to-end autonomous、vision-language-action、driving policy、trajectory ｜ frontier 26.0 ｜ 2026-07-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.08072` → paper-analyzer 精读
- [ ] **arxiv:2605.29114** — ReasonBreak: Probing Vulnerabilities in Reasoning-Enabled Vision-Language-Action Models for Autonomous Driving（relevance 67.6）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 25.3 ｜ 2026-05-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.29114` → paper-analyzer 精读
- [ ] **arxiv:2610.11161** — VGGTWorld-VLA: Intent-Conditioned 3D World Evolution for Autonomous Driving（relevance 67.0）
  命中：vla、world model、trajectory ｜ frontier 73.5 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11161` → paper-analyzer 精读
- [ ] **arxiv:2610.08917** — CARE: Certifying Acceleration for Vision-Language-Action Inference（relevance 66.8）
  命中：vision-language-action、vla、trajectory ｜ frontier 72.7 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.08917` → paper-analyzer 精读
- [ ] **arxiv:2610.09785** — UltraWorld: Learning Interactive Ultrasound World Models from Untracked Clinical Videos with Acoustic Sampling Map（relevance 66.3）
  命中：world model、planning、trajectory ｜ frontier 71.0 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09785` → paper-analyzer 精读
- [ ] **arxiv:2610.07756** — StairVLA: Stage-Aware Hierarchical Action Generation for Vision-Language-Action Models（relevance 65.4）
  命中：vision-language-action、vla、trajectory ｜ frontier 67.9 ｜ 2026-10-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.07756` → paper-analyzer 精读
- [ ] **arxiv:2610.12285** — PLaW-VLA: Predictive Latent World Modeling for Vision-Language-Action Policies（relevance 65.1）
  命中：vision-language-action、vla、world model ｜ frontier 66.9 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.12285` → paper-analyzer 精读
- [ ] **arxiv:2610.09763** — Beyond Policy Support: Interaction Constrained Offline Reinforcement Learning for Autonomous Driving（relevance 65.0）
  命中：world model、trajectory、reinforcement learning ｜ frontier 66.6 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09763` → paper-analyzer 精读
- [ ] **arxiv:2610.06171** — Controllable and Photorealistic Pedestrian Risky Motion Generation for End-to-End Driving Safety Evaluation（relevance 64.7）
  命中：end-to-end driving、end-to-end autonomous、trajectory ｜ frontier 65.6 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06171` → paper-analyzer 精读
- [ ] **arxiv:2610.12459** — WorldGuide: Goal-Directed Video World Model for Procedural Task Execution（relevance 64.5）
  命中：world model、planning、trajectory ｜ frontier 65.0 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.12459` → paper-analyzer 精读
- [ ] **arxiv:2610.09438** — Controllable Crowd Generation through World-Model Planning（relevance 63.4）
  命中：world model、planning、trajectory ｜ frontier 61.5 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09438` → paper-analyzer 精读
- [ ] **arxiv:2609.38862** — Efficient Multi-Modal Planning with Reward-Guided Preference Optimization for Autonomous Driving（relevance 61.9）
  命中：planning、trajectory、imitation learning ｜ frontier 56.4 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38862` → paper-analyzer 精读
- [ ] **arxiv:2609.37098** — V2X-WAM: A Cooperative World Action Model for End-to-End Autonomous Driving（relevance 61.7）
  命中：end-to-end autonomous、planning、trajectory ｜ frontier 55.6 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.37098` → paper-analyzer 精读
- [ ] **arxiv:2610.08150** — ViDAL: A Visual Dynamics-Grounded Action Latent Space for Vision-Language-Action Models（relevance 61.7）
  命中：vision-language-action、vla、trajectory ｜ frontier 55.6 ｜ 2026-10-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.08150` → paper-analyzer 精读
- [ ] **arxiv:2610.07946** — Adapting Vision-Language-Action Models to Unknown Visual Disruptions During Execution（relevance 61.6）
  命中：vision-language-action、vla、trajectory ｜ frontier 55.3 ｜ 2026-10-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.07946` → paper-analyzer 精读
- [ ] **arxiv:2610.00601** — When Reasoning Helps Action: Monitoring and Steering Chain-of-Thought in Vision-Language-Action Policies（relevance 61.0）
  命中：vision-language-action、vla、trajectory ｜ frontier 53.4 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.00601` → paper-analyzer 精读
- [ ] **arxiv:2609.33737** — MomWorld: Momentum-Aware Latent World Model for Long-Horizon Autonomous Driving（relevance 60.7）
  命中：world model、planning、trajectory ｜ frontier 52.5 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33737` → paper-analyzer 精读
- [ ] **pi:cvpr2026-liu-drivepi-spatial-aware-4d-mllm-for-unified-autonomous-driving-understanding-perception-ae46d50e** — DrivePI: Spatial-aware 4D MLLM for Unified Autonomous Driving Understanding, Perception, Prediction and Planning（relevance 60.2）
  命中：vision-language-action、vla、planning ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.05166** — A Safe Action Is Not Enough: Feasible-Future Decoding for Vision-Language-Action Policies（relevance 60.1）
  命中：vision-language-action、vla、trajectory ｜ frontier 50.3 ｜ 2026-10-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.05166` → paper-analyzer 精读
- [ ] **arxiv:2609.36438** — World4Scorer: Outcome-Grounded World Modeling for Autonomous Driving（relevance 60.0）
  命中：world model、planning、trajectory ｜ frontier 49.9 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.36438` → paper-analyzer 精读
- [ ] **arxiv:2610.08271** — Reinforcement Learning with Segment Reward Feedback under Linear Function Approximation（relevance 60.0）
  命中：planning、trajectory、reinforcement learning ｜ frontier 50.0 ｜ 2026-10-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.08271` → paper-analyzer 精读

### 闭环评测 / 仿真 / 数据集（30 篇）

- [ ] **arxiv:2610.11583** — SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving（relevance 86.4）
  命中：closed-loop、open-loop、navsim、benchmark、simulation、evaluation ｜ frontier 88.1 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11583` → paper-analyzer 精读
- [ ] **arxiv:2604.17915** — OneDrive: Unified Multi-Paradigm Driving with Vision-Language-Action Models（relevance 80.0）
  命中：closed-loop、open-loop、navsim、benchmark、evaluation ｜ frontier 33.4 ｜ 2026-04-20 ｜ 代码 ✓ https://github.com/Z1zyw/OneDrive
  动作：`python -m src.pipeline fetch arxiv:2604.17915` → paper-analyzer 精读
- [ ] **arxiv:2606.19641** — Scaling Self-Play for End-to-End Driving（relevance 79.0）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real、dataset ｜ frontier 29.9 ｜ 2026-06-17 ｜ 代码 ✓ https://github.com/montrealrobotics/gigapixel
  动作：`python -m src.pipeline fetch arxiv:2606.19641` → paper-analyzer 精读
- [ ] **arxiv:2610.04366** — Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation（relevance 77.8）
  命中：closed-loop、simulation、dataset、evaluation、scenario generation ｜ frontier 59.2 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.04366` → paper-analyzer 精读
- [ ] **arxiv:2609.38472** — Diffusion-2BC: Hybrid Diffusion and Regression Training for Offline Behavior Cloning in Autonomous Driving（relevance 76.7）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 55.8 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38472` → paper-analyzer 精读
- [ ] **arxiv:2610.00575** — Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation（relevance 76.4）
  命中：closed-loop、open-loop、benchmark、simulation、evaluation ｜ frontier 54.8 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.00575` → paper-analyzer 精读
- [ ] **arxiv:2609.26792** — DreamStream: Towards Policy-Oriented Generative Simulation for End-to-End Driving（relevance 73.4）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real ｜ frontier 44.8 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26792` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xu-wod-e2e-waymo-open-dataset-for-end-to-end-driving-in-challenging-long-tail-d8dec2e9** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 72.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.33264** — VehDyn: A Driving World Model Benchmark for Vehicle Dynamics（relevance 72.7）
  命中：carla、benchmark、simulation、dataset、evaluation ｜ frontier 42.4 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33264` → paper-analyzer 精读
- [ ] **pi:cvpr2026-lu-activead-planning-oriented-active-learning-for-end-to-end-autonomous-driving-33fe58f1** — ActiveAD: Planning-Oriented Active Learning for End-to-End Autonomous Driving（relevance 72.6）
  命中：closed-loop、open-loop、carla、dataset、evaluation ｜ frontier 25.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2609.38463** — TrafficSignBench: Rule-Centric Closed-Loop Evaluation of Traffic-Sign Compliance in Autonomous Driving（relevance 71.3）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 37.7 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38463` → paper-analyzer 精读
- [ ] **arxiv:2609.27275** — BranchDrive: A Branch-Structured Dataset for Action-Conditioned Driving Prediction（relevance 70.8）
  命中：closed-loop、carla、benchmark、dataset、evaluation ｜ frontier 35.9 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27275` → paper-analyzer 精读
- [ ] **arxiv:2609.27296** — Teach-to-Crash: A Closed-Loop Student-Teacher LLM Framework for Collision-Inducing Test Scenario Generation（relevance 70.8）
  命中：closed-loop、carla、simulation、scenario generation ｜ frontier 35.9 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27296` → paper-analyzer 精读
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
- [ ] **arxiv:2609.32863** — SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data（relevance 69.9）
  命中：benchmark、simulation、sim-to-real、dataset ｜ frontier 32.9 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32863` → paper-analyzer 精读
- [ ] **arxiv:2610.09695** — Do Better Visual Representations Always Lead to Better End-to-End Autonomous Driving?（relevance 68.9）
  命中：closed-loop、navsim、evaluation ｜ frontier 79.6 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09695` → paper-analyzer 精读
- [ ] **arxiv:2607.07601** — CARLA-GS: Decoupling Representation, Reasoning, and Physics Simulation for Autonomous Driving Corner-Case Synthesis（relevance 68.8）
  命中：carla、simulation、dataset、evaluation ｜ frontier 29.4 ｜ 2026-07-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.07601` → paper-analyzer 精读
- [ ] **arxiv:2609.31814** — DriveHierarchy: A Benchmark for Diagnosing VLM Driving Capabilities from Open-Loop Understanding to Closed-Loop Execution（relevance 68.7）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 28.9 ｜ 2026-09-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.31814` → paper-analyzer 精读
- [ ] **arxiv:2609.27656** — InternW0: A Foundational Physical World Model for Efficient Real-World Interactions（relevance 67.9）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 26.2 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27656` → paper-analyzer 精读
- [ ] **arxiv:2510.26125** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 67.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2025-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2510.26125` → paper-analyzer 精读
- [ ] **arxiv:2610.06121** — Radar2Plan: Benchmarking 4D Radar for End-to-End Open-Loop Ego-Trajectory Planning（relevance 64.6）
  命中：open-loop、benchmark、dataset ｜ frontier 65.5 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06121` → paper-analyzer 精读
- [ ] **arxiv:2604.28196** — HERMES++: Toward a Unified Driving World Model for 3D Scene Understanding and Generation（relevance 62.8）
  命中：benchmark、simulation、evaluation ｜ frontier 25.9 ｜ 2026-04-30 ｜ 代码 ✓ https://github.com/H-EmbodVis/HERMESV2
  动作：`python -m src.pipeline fetch arxiv:2604.28196` → paper-analyzer 精读
- [ ] **arxiv:2610.07521** — Grounding What Shapes the Plan: Rethinking Groundedness for Physical Intelligence in Autonomous Driving（relevance 62.3）
  命中：closed-loop、open-loop、simulation ｜ frontier 57.7 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.07521` → paper-analyzer 精读
- [ ] **arxiv:2610.08526** — WareFly-VLA: A Vision-Language-Action Framework for UAV Navigation and Human Tracking in Smart Warehouses（relevance 61.9）
  命中：benchmark、dataset、evaluation ｜ frontier 56.2 ｜ 2026-10-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.08526` → paper-analyzer 精读
- [ ] **arxiv:2610.11322** — USDCraft: Geometrically Grounded Programmatic Modeling of Articulated 3D Assets for Simulation（relevance 61.9）
  命中：benchmark、simulation、sim-to-real ｜ frontier 56.5 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11322` → paper-analyzer 精读
- [ ] **arxiv:2610.05003** — How corner is a corner case? Percentile control for highway scenario generation（relevance 60.9）
  命中：simulation、evaluation、scenario generation ｜ frontier 52.9 ｜ 2026-10-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.05003` → paper-analyzer 精读
- [ ] **arxiv:2610.06184** — Arm-wise Compositional Generalization in Dual-Arm Vision-Language-Action Models（relevance 60.4）
  命中：benchmark、simulation、evaluation ｜ frontier 51.4 ｜ 2026-10-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06184` → paper-analyzer 精读

### BEV / 占据网络与检测（4 篇）

- [ ] **arxiv:2609.00111** — Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving（relevance 80.0）
  命中：occupancy、bev、3d object detection、detection ｜ frontier 33.4 ｜ 2026-08-31 ｜ 代码 ✓ https://github.com/QwenLM/Qwen-Drive-1.0
  动作：`python -m src.pipeline fetch arxiv:2609.00111` → paper-analyzer 精读
- [ ] **arxiv:2609.26325** — Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping（relevance 67.9）
  命中：bev、3d object detection、lidar、detection ｜ frontier 26.4 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26325` → paper-analyzer 精读
- [ ] **arxiv:2609.21000** — Do Spinning Radar Doppler Velocity Measurements Improve Vehicle Detection and Tracking?（relevance 67.8）
  命中：lidar、detection、tracking、multi-object tracking ｜ frontier 25.9 ｜ 2026-09-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21000` → paper-analyzer 精读
- [ ] **pi:cvpr2026-du-sparseworld-tc-trajectory-conditioned-sparse-occupancy-world-model-4924d7ec** — SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model（relevance 60.2）
  命中：occupancy、bev、bird's eye view ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）

### 4D 毫米波与多传感融合（2 篇）

- [ ] **pi:cvpr2026-xia-r4det-4d-radar-camera-fusion-for-high-performance-3d-object-detection-6a644bcd** — R4Det: 4D Radar-Camera Fusion for High-Performance 3D Object Detection（relevance 69.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2601.21454** — 4D-CAAL: 4D Radar-Camera Calibration and Auto-Labeling for Autonomous Driving（relevance 64.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-01-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2601.21454` → paper-analyzer 精读

## 已下载 PDF，待精读（1 篇）

- [ ] **arxiv:2609.39601** — GroundingPI: A Grounding Foundation Model towards Physical Intelligence with Visual Primitives（relevance 79.8）
  命中：closed-loop、open-loop、benchmark、dataset ｜ frontier 65.9 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39601` → paper-analyzer 精读

## 已完成精读（0 篇）

（空）

<!-- aurora:end -->

## 我的精读顺序（人工维护，生成器不碰）

1. 

9. 爸爸手工加的条目
