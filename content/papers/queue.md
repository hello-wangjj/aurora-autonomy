# 精读队列

> 由 `src/generate/queue.py` 按 `config/reading_profile.json` 生成，relevance 阈值见其 `min_relevance`
> （头部骨架首建后冻结，故不写具体数值）。生成区夹在 aurora begin/end 两个 HTML 注释标记之间，
> 可整段重建；标记之外是人工区，生成器不碰。

<!-- aurora:begin -->

## 待精读（150 篇）

### 端到端与世界模型（85 篇）

- [ ] **arxiv:2611.02076** — Scene-Adaptive Readout and Decoding in Diffusion Driving VLAs（relevance 84.3）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 80.9 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02076` → paper-analyzer 精读
- [ ] **arxiv:2611.02526** — INTERACT: Learning Interaction-Aware World Dynamics from Driving Videos for Autonomous Driving（relevance 83.4）
  命中：end-to-end driving、world model、planning、trajectory ｜ frontier 77.9 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02526` → paper-analyzer 精读
- [ ] **arxiv:2611.05072** — Trajectory Evaluation via Rollout-Free World Model for End-to-end Autonomous Driving（relevance 80.5）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 68.5 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.05072` → paper-analyzer 精读
- [ ] **arxiv:2610.10390** — Explicit Geometric Chain-of-Thought for Vision-Language-Action in Autonomous Driving（relevance 80.3）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 34.5 ｜ 2026-10-07 ｜ 代码 ✓ https://github.com/TabGuigui/GeoCoTDrive
  动作：`python -m src.pipeline fetch arxiv:2610.10390` → paper-analyzer 精读
- [ ] **arxiv:2604.00813** — DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 33.4 ｜ 2026-04-01 ｜ 代码 ✓ https://github.com/wzzheng/LDM
  动作：`python -m src.pipeline fetch arxiv:2604.00813` → paper-analyzer 精读
- [ ] **arxiv:2604.09059** — Learning Vision-Language-Action World Models for Autonomous Driving（relevance 80.0）
  命中：end-to-end autonomous、vision-language-action、vla、world model、planning、trajectory、reinforcement learning ｜ frontier 33.4 ｜ 2026-04-10 ｜ 代码 ✓ https://github.com/eliahuhorwitz/Academic-project-page-template
  动作：`python -m src.pipeline fetch arxiv:2604.09059` → paper-analyzer 精读
- [ ] **arxiv:2512.16760** — Vision-Language-Action Models for Autonomous Driving: Past, Present, and Future（relevance 78.8）
  命中：vision-language-action、vla、driving policy、planning ｜ frontier 29.3 ｜ 2025-12-18 ｜ 代码 ✓ https://github.com/worldbench/awesome-vla-for-ad
  动作：`python -m src.pipeline fetch arxiv:2512.16760` → paper-analyzer 精读
- [ ] **arxiv:2603.25740** — Drive My Way: Preference Alignment of Vision-Language-Action Model for Personalized Driving（relevance 78.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning ｜ frontier 29.3 ｜ 2026-03-26 ｜ 代码 ✓ https://github.com/tasl-lab/DMW
  动作：`python -m src.pipeline fetch arxiv:2603.25740` → paper-analyzer 精读
- [ ] **arxiv:2611.02853** — Scaling Action-Free Video Latent Prediction for Transferable Representations in End-to-End Autonomous Driving（relevance 78.1）
  命中：end-to-end driving、end-to-end autonomous、driving policy、planning ｜ frontier 60.4 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02853` → paper-analyzer 精读
- [ ] **arxiv:2512.13636** — MindDrive: A Vision-Language-Action Model for Autonomous Driving via Online Reinforcement Learning（relevance 77.6）
  命中：vision-language-action、vla、trajectory、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2025-12-15 ｜ 代码 ✓ https://github.com/xiaomi-mlab/MindDrive
  动作：`python -m src.pipeline fetch arxiv:2512.13636` → paper-analyzer 精读
- [ ] **arxiv:2601.22032** — Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving（relevance 77.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-01-29 ｜ 代码 ✓ https://github.com/linhanwang/Drive-JEPA
  动作：`python -m src.pipeline fetch arxiv:2601.22032` → paper-analyzer 精读
- [ ] **pi:28qUA2bSe5** — AutoVLA: A Vision-Language-Action Model for End-to-End Autonomous Driving with Adaptive Reasoning and Reinforcement Fine-Tuning（relevance 77.6）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 42.0 ｜ 2026-03-02 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.35044** — DriveUniTok: A Unified Multimodal Tokenizer for Driving World-Action Models（relevance 77.4）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 58.0 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.35044` → paper-analyzer 精读
- [ ] **arxiv:2608.07468** — SimWAM: A Simple World Action Model for End-to-End Autonomous Driving（relevance 76.4）
  命中：end-to-end autonomous、planning、trajectory、reinforcement learning ｜ frontier 21.4 ｜ 2026-08-07 ｜ 代码 ✓ https://github.com/H-EmbodVis/SimWAM
  动作：`python -m src.pipeline fetch arxiv:2608.07468` → paper-analyzer 精读
- [ ] **arxiv:2610.36079** — Closed-Loop Aware Planning via Imitation-Free Speed Scoring for End-to-End Autonomous Driving（relevance 76.1）
  命中：end-to-end driving、end-to-end autonomous、planning、imitation learning ｜ frontier 53.7 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.36079` → paper-analyzer 精读
- [ ] **arxiv:2611.02922** — An intelligent satellite must do nothing well（relevance 75.3）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 51.1 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02922` → paper-analyzer 精读
- [ ] **pi:cvpr2026-yang-drivemoe-mixture-of-experts-for-vision-language-action-model-in-end-to-end-autonomous-8062a7e5** — DriveMoE: Mixture-of-Experts for Vision-Language-Action Model in End-to-End Autonomous Driving（relevance 75.0）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 33.4 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.20609** — SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving（relevance 74.3）
  命中：end-to-end autonomous、vision-language-action、vla、world model ｜ frontier 47.7 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20609` → paper-analyzer 精读
- [ ] **arxiv:2610.17688** — OccWAM: Occupancy World-Action Models with Joint Scene-to-Ego Flow Matching（relevance 74.1）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 47.1 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17688` → paper-analyzer 精读
- [ ] **arxiv:2610.30319** — TerraTransfer++: Demonstration-Free End-to-End Planner（relevance 73.8）
  命中：end-to-end autonomous、trajectory、imitation learning、reinforcement learning ｜ frontier 46.1 ｜ 2026-10-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.30319` → paper-analyzer 精读
- [ ] **arxiv:2609.26299** — ForeDrive: Foresight-Guided End-to-End Autonomous Driving with a Planning-Relevant Latent World Model（relevance 73.1）
  命中：end-to-end autonomous、world model、planning、trajectory、imitation learning、reinforcement learning ｜ frontier 43.7 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26299` → paper-analyzer 精读
- [ ] **arxiv:2610.32093** — DiscoDemo: Discovering Efficient and Diverse Robot Demonstrations for Imitation Learning（relevance 73.0）
  命中：vla、trajectory、imitation learning、reinforcement learning ｜ frontier 43.2 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.32093` → paper-analyzer 精读
- [ ] **arxiv:2610.17903** — DriveWLA: Unifying Future Dynamics and Scene Semantics through World-Language-Action Modeling for Autonomous Driving（relevance 72.7）
  命中：world model、trajectory、imitation learning、reinforcement learning ｜ frontier 42.2 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.17903` → paper-analyzer 精读
- [ ] **pi:CAz7UGRdLs** — Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)（relevance 72.6）
  命中：end-to-end autonomous、world model、planning、imitation learning、reinforcement learning ｜ frontier 25.3 ｜ 2026-03-05 ｜ venue NeurIPS 2025 poster
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.16985** — AUGUstus: Autonomous Driving VLA Model with Unified Generation and Understanding（relevance 72.5）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 41.7 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16985` → paper-analyzer 精读
- [ ] **arxiv:2609.32681** — RCVLA: 4D Radar-Grounded Semantic Reasoning and Trajectory Arbitration for Autonomous Driving（relevance 72.0）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 40.1 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32681` → paper-analyzer 精读
- [ ] **arxiv:2610.25734** — Think Densely, Act Sparsely: Latent Expert Cognitive Chains for Vision-Language-Action Autonomous Driving（relevance 71.6）
  命中：vision-language-action、vla、world model、planning、trajectory ｜ frontier 38.6 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25734` → paper-analyzer 精读
- [ ] **arxiv:2605.31271** — DriveMA: Driving Vision-Language-Action Models with verifiable Meta-Actions（relevance 71.4）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 38.0 ｜ 2026-05-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.31271` → paper-analyzer 精读
- [ ] **arxiv:2610.06469** — Odyssey: A Closed-Loop Benchmark for Long-Horizon Real-World Driving with Explicit Navigation Routes（relevance 71.4）
  命中：end-to-end driving、vision-language-action、vla、planning、trajectory ｜ frontier 37.9 ｜ 2026-10-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06469` → paper-analyzer 精读
- [ ] **arxiv:2610.37299** — Structured Representation Probing for Risk Anticipation in End-to-End Autonomous Driving（relevance 71.2）
  命中：end-to-end driving、end-to-end autonomous、driving policy、trajectory ｜ frontier 37.2 ｜ 2026-10-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.37299` → paper-analyzer 精读
- [ ] **arxiv:2610.29676** — DriveMLP: When Training Strategy Outperforms Model Complexity in Autonomous Driving（relevance 71.1）
  命中：planning、trajectory、imitation learning、reinforcement learning ｜ frontier 37.0 ｜ 2026-10-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.29676` → paper-analyzer 精读
- [ ] **arxiv:2609.36851** — RoXDrive: Closed-Loop Reinforcement Learning for End-to-End Autonomous Driving via Action-Faithful Rollouts（relevance 70.7）
  命中：end-to-end autonomous、world model、driving policy、trajectory、imitation learning、reinforcement learning ｜ frontier 35.8 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.36851` → paper-analyzer 精读
- [ ] **arxiv:2610.13409** — ManeuverFlow: Maneuver Hypothesis Generation with Future Evidence for Trajectory Evaluation and Refinement in End-to-End Autonomous Driving（relevance 70.6）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 35.4 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13409` → paper-analyzer 精读
- [ ] **arxiv:2610.11382** — PlanWAM: Planning-Shaped Future Representations for End-to-End Autonomous Driving（relevance 70.4）
  命中：end-to-end autonomous、world model、planning、trajectory ｜ frontier 34.8 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11382` → paper-analyzer 精读
- [ ] **arxiv:2610.18167** — Beyond Planning: Differentiable Control-in-the-loop End-to-End Autonomous Driving（relevance 70.3）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 34.2 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18167` → paper-analyzer 精读
- [ ] **arxiv:2609.22582** — Beyond the Leaderboard: Counterfactual Diagnosis of End-to-End and VLA Driving Policies Under Domain Shift（relevance 70.1）
  命中：vision-language-action、vla、driving policy、trajectory ｜ frontier 33.8 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22582` → paper-analyzer 精读
- [ ] **arxiv:2610.16908** — ConDenseDrive: Knowledge-Dense, Token-Sparse Visual Encoder for End-to-End Autonomous Driving（relevance 69.9）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 33.0 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16908` → paper-analyzer 精读
- [ ] **arxiv:2609.21712** — ZYT-World: A Real-Time Controllable World Model for Closed-Loop Autonomous-Driving Simulation（relevance 69.6）
  命中：vision-language-action、world model、driving policy、trajectory ｜ frontier 32.0 ｜ 2026-09-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21712` → paper-analyzer 精读
- [ ] **arxiv:2609.38641** — Vision-Language-Action Autonomous Driving Agent with Language-based Memory（relevance 69.5）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 31.6 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38641` → paper-analyzer 精读
- [ ] **arxiv:2610.14802** — YOUDrive: Driving Style as a Composable Direction for End-to-End Autonomous Driving（relevance 69.5）
  命中：end-to-end driving、end-to-end autonomous、driving policy、trajectory ｜ frontier 31.6 ｜ 2026-10-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.14802` → paper-analyzer 精读
- [ ] **arxiv:2610.14871** — MORE: Learning Motion-Oriented Registers for Driving World Models and Planning（relevance 69.5）
  命中：end-to-end driving、world model、planning、trajectory ｜ frontier 31.6 ｜ 2026-10-10 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.14871` → paper-analyzer 精读
- [ ] **arxiv:2610.13453** — Reflect-VLA: Internalizing Reflective Guidance via Dual-Path On-Policy Self-Distillation for Autonomous Driving（relevance 69.3）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 31.1 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13453` → paper-analyzer 精读
- [ ] **arxiv:2610.09943** — Many Ways to Succeed: Diversity-Driven RL Fine-Tuning for VLA Generalization（relevance 69.0）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 30.0 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09943` → paper-analyzer 精读
- [ ] **arxiv:2609.35003** — Learning to Act under Visual Interruptions with Vision-Language-Action Models（relevance 68.9）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 29.6 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35003` → paper-analyzer 精读
- [ ] **arxiv:2511.22532** — CoT4AD: A Vision-Language-Action Model with Explicit Chain-of-Thought Reasoning for Autonomous Driving（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、planning、trajectory ｜ frontier 29.3 ｜ 2025-11-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.22532` → paper-analyzer 精读
- [ ] **arxiv:2605.22089** — LVDrive: Latent Visual Representation Enhanced Vision-Language-Action Autonomous Driving Model（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.3 ｜ 2026-05-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.22089` → paper-analyzer 精读
- [ ] **arxiv:2607.20988** — HyWorldVLA: A Vision-Language-Action Model with Hybrid World Modeling for Autonomous Driving（relevance 68.8）
  命中：end-to-end autonomous、vision-language-action、vla、world model、trajectory ｜ frontier 29.4 ｜ 2026-07-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.20988` → paper-analyzer 精读
- [ ] **arxiv:2610.18866** — AutoAgent0: An Agentic Runtime for Safe Closed-Loop Driving（relevance 68.8）
  命中：end-to-end driving、driving policy、planning、trajectory ｜ frontier 29.4 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18866` → paper-analyzer 精读
- [ ] **arxiv:2610.18650** — ForkCast: Predictive Recovery for Vision-Language-Action Policies via Counterfactual Futures（relevance 68.2）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 27.3 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18650` → paper-analyzer 精读
- [ ] **arxiv:2610.23262** — Expand-and-Prune: Test-Time Candidate-Space Adaptation for End-to-End Autonomous Driving（relevance 68.2）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 27.2 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.23262` → paper-analyzer 精读
- [ ] **arxiv:2609.33854** — ReDrive: Shaping Representations with World Modeling for End-to-End Driving（relevance 68.0）
  命中：end-to-end driving、world model、driving policy、planning ｜ frontier 26.7 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33854` → paper-analyzer 精读
- [ ] **arxiv:2609.34085** — AD-E2E-JEPA: A Joint-Embedding Predictive Architecture For End-to-End Autonomous Driving（relevance 68.0）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory、imitation learning ｜ frontier 26.7 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34085` → paper-analyzer 精读
- [ ] **arxiv:2609.34387** — CAR-VLA: Complexity-Aware and Risk-Adaptive Reasoning for Autonomous Driving（relevance 68.0）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 26.8 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.34387` → paper-analyzer 精读
- [ ] **arxiv:2609.35078** — RefineDrive: Reliable Failure-Guided Learning for Vision-Language-Action Driving（relevance 68.0）
  命中：vision-language-action、vla、planning、trajectory、reinforcement learning ｜ frontier 26.8 ｜ 2026-09-28 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.35078` → paper-analyzer 精读
- [ ] **arxiv:2607.08072** — Post-Training in End-to-End Autonomous Driving（relevance 67.8）
  命中：end-to-end autonomous、vision-language-action、driving policy、trajectory ｜ frontier 25.9 ｜ 2026-07-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.08072` → paper-analyzer 精读
- [ ] **arxiv:2610.26757** — Simulation Priors for Rapid Adaptation in Model-Based RL for Autonomous Racing（relevance 67.7）
  命中：world model、planning、trajectory、reinforcement learning ｜ frontier 25.5 ｜ 2026-10-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.26757` → paper-analyzer 精读
- [ ] **arxiv:2605.29114** — ReasonBreak: Probing Vulnerabilities in Reasoning-Enabled Vision-Language-Action Models for Autonomous Driving（relevance 67.6）
  命中：end-to-end autonomous、vision-language-action、vla、trajectory ｜ frontier 25.3 ｜ 2026-05-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2605.29114` → paper-analyzer 精读
- [ ] **arxiv:2606.30421** — OWMDrive: Causality-Aware End-to-End Autonomous Driving via 4D Occupancy World Model（relevance 67.6）
  命中：end-to-end driving、end-to-end autonomous、world model、planning、trajectory ｜ frontier 25.3 ｜ 2026-06-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2606.30421` → paper-analyzer 精读
- [ ] **arxiv:2609.23488** — FeasibleFlow: One-Step Joint Transport of Configuration Feasibility and Trajectories for End-to-End Driving（relevance 67.6）
  命中：end-to-end driving、end-to-end autonomous、planning、trajectory ｜ frontier 25.2 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23488` → paper-analyzer 精读
- [ ] **arxiv:2610.23886** — EvoAD: Self-Evolving Autonomous Driving via Latent World-Model Guided Post-hoc Reflection（relevance 67.3）
  命中：end-to-end autonomous、world model、driving policy、planning、trajectory ｜ frontier 24.3 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.23886` → paper-analyzer 精读
- [ ] **arxiv:2610.09940** — Juno: Taming Predictive Latents for Vision-Language-Action Models（relevance 67.1）
  命中：vision-language-action、vla、world model、trajectory ｜ frontier 23.8 ｜ 2026-10-07 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.09940` → paper-analyzer 精读
- [ ] **arxiv:2511.19912** — Reasoning-VLA: A Fast and General Vision-Language-Action Reasoning Model for Autonomous Driving（relevance 66.6）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 21.9 ｜ 2025-11-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2511.19912` → paper-analyzer 精读
- [ ] **arxiv:2609.39178** — Exploiting Vulnerabilities: Universal Adversarial Attacks on Vision-Language-Action Models in Robotics（relevance 66.4）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 21.2 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39178` → paper-analyzer 精读
- [ ] **arxiv:2609.28314** — TANDEM: Task and Motion Planning with As-Needed Demonstrations for Efficient Vision-Language-Action Model Fine-tuning（relevance 66.2）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 20.8 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.28314` → paper-analyzer 精读
- [ ] **arxiv:2611.07513** — Concertina: Embodying Manipulation and Cognition in One Diffusion Vision-Language Model（relevance 65.9）
  命中：vision-language-action、vla、trajectory ｜ frontier 69.6 ｜ 2026-11-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.07513` → paper-analyzer 精读
- [ ] **arxiv:2609.22879** — Prioritized Rollouts for Efficient World Model-based Vision-Language-Action Policy Optimization（relevance 65.7）
  命中：vision-language-action、vla、world model、reinforcement learning ｜ frontier 19.1 ｜ 2026-09-19 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.22879` → paper-analyzer 精读
- [ ] **arxiv:2611.05249** — Should the Action Expert Train the VLM? Action-Token Supervision and Gradient Routing in Mixture-of-Transformer VLAs（relevance 65.6）
  命中：vision-language-action、vla、trajectory ｜ frontier 68.7 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.05249` → paper-analyzer 精读
- [ ] **arxiv:2610.06926** — SWAP: Stepwise Action Policy Routing for Vision-Language-Action Models（relevance 65.4）
  命中：vision-language-action、vla、trajectory、reinforcement learning ｜ frontier 17.9 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.06926` → paper-analyzer 精读
- [ ] **arxiv:2609.23944** — Topology-Informed Visual Prompting For Vision Language Action Policies（relevance 64.6）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 15.2 ｜ 2026-09-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.23944` → paper-analyzer 精读
- [ ] **arxiv:2609.24118** — CARE: Experience-Guided Atomic Corrective Execution for Vision-Language-Action Policies（relevance 64.6）
  命中：vision-language-action、vla、planning、trajectory ｜ frontier 15.2 ｜ 2026-09-21 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.24118` → paper-analyzer 精读
- [ ] **arxiv:2611.07850** — Learning Robotic World Models with Semantic and Visual Feedback（relevance 64.6）
  命中：world model、planning、trajectory ｜ frontier 65.2 ｜ 2026-11-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.07850` → paper-analyzer 精读
- [ ] **arxiv:2610.40002** — How Much Should a VLA Trust Its Reasoning? Step-Level Guidance as a Measured Action-Value Function（relevance 64.3）
  命中：end-to-end driving、vision-language-action、vla ｜ frontier 64.4 ｜ 2026-10-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.40002` → paper-analyzer 精读
- [ ] **arxiv:2604.02190** — UniDriveVLA: Unifying Understanding, Perception, and Action Planning for Autonomous Driving（relevance 64.0）
  命中：vision-language-action、vla、planning ｜ frontier 29.9 ｜ 2026-04-02 ｜ 代码 ✓ https://github.com/xiaomi-research/unidrivevla
  动作：`python -m src.pipeline fetch arxiv:2604.02190` → paper-analyzer 精读
- [ ] **arxiv:2611.01283** — DriftingPlanner: Drifting Generative Models for One-Step Trajectory Planning in End-to-End Autonomous Driving（relevance 63.2）
  命中：end-to-end autonomous、planning、trajectory ｜ frontier 60.6 ｜ 2026-10-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.01283` → paper-analyzer 精读
- [ ] **arxiv:2611.08373** — SLA: Scaling Spatial-Language-Action Model via Continual Pre-training（relevance 63.1）
  命中：vision-language-action、vla、trajectory ｜ frontier 60.4 ｜ 2026-11-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.08373` → paper-analyzer 精读
- [ ] **arxiv:2607.23511** — MOJITO: Modal Joint Learning for Unified End-to-End Autonomous Driving（relevance 62.8）
  命中：end-to-end autonomous、planning、trajectory ｜ frontier 25.9 ｜ 2026-07-26 ｜ 代码 ✓ https://github.com/mumucc01/MOJITO
  动作：`python -m src.pipeline fetch arxiv:2607.23511` → paper-analyzer 精读
- [ ] **arxiv:2611.00718** — STEER: Route-Aware Adaptive Reasoning for Autonomous Driving（relevance 62.7）
  命中：end-to-end autonomous、vla、planning ｜ frontier 59.1 ｜ 2026-10-31 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.00718` → paper-analyzer 精读
- [ ] **arxiv:2609.06055** — DriveZero: End-to-End Driving Beyond Human Demonstrations（relevance 61.6）
  命中：end-to-end driving、end-to-end autonomous、trajectory ｜ frontier 22.0 ｜ 2026-09-05 ｜ 代码 ✓ https://github.com/XiaomiAutoL3/DriveZero
  动作：`python -m src.pipeline fetch arxiv:2609.06055` → paper-analyzer 精读
- [ ] **arxiv:2610.35448** — Model-Aware Generation of Safety-Critical Scenes for Robust End-to-End Driving via Distilled Planner Surrogates（relevance 61.2）
  命中：end-to-end driving、planning、trajectory ｜ frontier 54.0 ｜ 2026-10-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.35448` → paper-analyzer 精读
- [ ] **arxiv:2609.20756** — OPTED: On-Policy Fine-Tuning for End-to-End Driving using a Render-Free Teacher（relevance 61.1）
  命中：end-to-end driving、driving policy、reinforcement learning ｜ frontier 20.5 ｜ 2026-09-17 ｜ 代码 ✓ https://github.com/01Dami23/opted
  动作：`python -m src.pipeline fetch arxiv:2609.20756` → paper-analyzer 精读
- [ ] **arxiv:2610.31670** — Sensorimotor Alignment: A Platonic Proxy for Embodied Policy Success（relevance 60.7）
  命中：vision-language-action、vla、trajectory ｜ frontier 52.3 ｜ 2026-10-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.31670` → paper-analyzer 精读
- [ ] **arxiv:2611.02777** — Beyond Policy Patches: Distilling RL Specialists into Vision-Language-Action Policies（relevance 60.7）
  命中：vision-language-action、vla、reinforcement learning ｜ frontier 52.5 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02777` → paper-analyzer 精读
- [ ] **pi:cvpr2026-liu-drivepi-spatial-aware-4d-mllm-for-unified-autonomous-driving-understanding-perception-ae46d50e** — DrivePI: Spatial-aware 4D MLLM for Unified Autonomous Driving Understanding, Perception, Prediction and Planning（relevance 60.2）
  命中：vision-language-action、vla、planning ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2602.10098** — VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model（relevance 60.0）
  命中：vision-language-action、vla、world model ｜ frontier 16.7 ｜ 2026-02-10 ｜ 代码 ✓ https://github.com/ginwind/VLA-JEPA
  动作：`python -m src.pipeline fetch arxiv:2602.10098` → paper-analyzer 精读
- [ ] **arxiv:2611.01713** — Route-Guided CBF-QP Repair for Safe Vision-Language-Action Models（relevance 60.0）
  命中：vision-language-action、vla、trajectory ｜ frontier 49.9 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.01713` → paper-analyzer 精读

### 闭环评测 / 仿真 / 数据集（49 篇）

- [ ] **arxiv:2611.08111** — Reinforcing End-to-End Autonomous Driving Safety via Negative-Aware Planning in a Unified World-Action Model（relevance 82.5）
  命中：closed-loop、navsim、benchmark、evaluation ｜ frontier 75.1 ｜ 2026-11-05 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.08111` → paper-analyzer 精读
- [ ] **arxiv:2611.04392** — Aero-VPA: Few-Step Flow-Matching Control over Non-Reconstructive JEPA Latents for Agile Flight on Edge Hardware（relevance 80.2）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 67.3 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04392` → paper-analyzer 精读
- [ ] **arxiv:2604.17915** — OneDrive: Unified Multi-Paradigm Driving with Vision-Language-Action Models（relevance 80.0）
  命中：closed-loop、open-loop、navsim、benchmark、evaluation ｜ frontier 33.4 ｜ 2026-04-20 ｜ 代码 ✓ https://github.com/Z1zyw/OneDrive
  动作：`python -m src.pipeline fetch arxiv:2604.17915` → paper-analyzer 精读
- [ ] **arxiv:2606.19641** — Scaling Self-Play for End-to-End Driving（relevance 79.0）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real、dataset ｜ frontier 29.9 ｜ 2026-06-17 ｜ 代码 ✓ https://github.com/montrealrobotics/gigapixel
  动作：`python -m src.pipeline fetch arxiv:2606.19641` → paper-analyzer 精读
- [ ] **arxiv:2611.06453** — Beyond Infraction Scores: Failure-Boundary Profiles for Closed-Loop Evaluation of Driving and Robot Navigation Agents（relevance 78.6）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 62.0 ｜ 2026-11-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.06453` → paper-analyzer 精读
- [ ] **arxiv:2611.06817** — Open-HumanScale: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models（relevance 78.1）
  命中：closed-loop、benchmark、simulation、evaluation ｜ frontier 60.4 ｜ 2026-11-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.06817` → paper-analyzer 精读
- [ ] **arxiv:2610.41772** — WorkIng: A Real-World and Synthetic Highway Work-Zone Benchmark Dataset for Autonomous Navigation（relevance 77.4）
  命中：carla、benchmark、simulation、dataset ｜ frontier 58.0 ｜ 2026-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.41772` → paper-analyzer 精读
- [ ] **arxiv:2611.02790** — MultiMental-IAS: A Multimodal Driver Mental State Analysis Dataset for Context-Aware Non-IID Evaluation（relevance 76.6）
  命中：carla、benchmark、simulation、dataset、evaluation ｜ frontier 55.3 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02790` → paper-analyzer 精读
- [ ] **arxiv:2610.28696** — PCLA-Bridge: A Framework for Cross-Domain Deployment of CARLA Agents（relevance 74.8）
  命中：closed-loop、carla、simulation、sim-to-real、dataset ｜ frontier 49.4 ｜ 2026-10-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.28696` → paper-analyzer 精读
- [ ] **arxiv:2610.11583** — SDPAD: A Fully Spike-Driven Pipeline for End-to-End Autonomous Driving（relevance 73.3）
  命中：closed-loop、open-loop、navsim、benchmark、simulation、evaluation ｜ frontier 44.2 ｜ 2026-10-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.11583` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xu-wod-e2e-waymo-open-dataset-for-end-to-end-driving-in-challenging-long-tail-d8dec2e9** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 72.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **pi:cvpr2026-lu-activead-planning-oriented-active-learning-for-end-to-end-autonomous-driving-33fe58f1** — ActiveAD: Planning-Oriented Active Learning for End-to-End Autonomous Driving（relevance 72.6）
  命中：closed-loop、open-loop、carla、dataset、evaluation ｜ frontier 25.3 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.25534** — AQUAACT: A Joystick-Level Underwater Teleoperation Dataset and Closed-Loop Benchmark（relevance 71.5）
  命中：closed-loop、benchmark、simulation、dataset ｜ frontier 38.3 ｜ 2026-10-18 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.25534` → paper-analyzer 精读
- [ ] **arxiv:2610.18030** — FlowSim: Rendering-Free Closed-Loop Simulation for Evaluating End-to-End Driving Systems（relevance 71.4）
  命中：closed-loop、navsim、simulation、evaluation ｜ frontier 37.9 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18030` → paper-analyzer 精读
- [ ] **arxiv:2610.16634** — Language2Drive: Do Vision-Language-Action Models Really Follow the Instructions in Autonomous Driving?（relevance 71.2）
  命中：closed-loop、open-loop、carla、benchmark、simulation、evaluation ｜ frontier 37.3 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16634` → paper-analyzer 精读
- [ ] **arxiv:2610.21741** — Comfortably Stuck: Evaluation Pitfalls in Bench2Drive's Closed-Loop Protocol（relevance 70.5）
  命中：closed-loop、open-loop、carla、benchmark、simulation、evaluation ｜ frontier 35.1 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.21741` → paper-analyzer 精读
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
- [ ] **arxiv:2609.38472** — Diffusion-2BC: Hybrid Diffusion and Regression Training for Offline Behavior Cloning in Autonomous Driving（relevance 69.5）
  命中：closed-loop、carla、benchmark、evaluation ｜ frontier 31.6 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38472` → paper-analyzer 精读
- [ ] **arxiv:2610.13232** — FPD-Drive: Future Policy Distillation for End-to-End Autonomous Driving（relevance 69.3）
  命中：closed-loop、navsim、benchmark、evaluation ｜ frontier 31.0 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13232` → paper-analyzer 精读
- [ ] **arxiv:2610.22340** — PlayPolicy: Dexterity from Supervised Play（relevance 69.3）
  命中：closed-loop、simulation、sim-to-real、evaluation ｜ frontier 31.0 ｜ 2026-10-15 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.22340` → paper-analyzer 精读
- [ ] **arxiv:2610.00575** — Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation（relevance 69.1）
  命中：closed-loop、open-loop、benchmark、simulation、evaluation ｜ frontier 30.2 ｜ 2026-09-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.00575` → paper-analyzer 精读
- [ ] **arxiv:2610.20866** — SHRED: Self-Play for Heterogeneous Road-Users without Expert Demonstrations（relevance 69.1）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 30.2 ｜ 2026-10-14 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20866` → paper-analyzer 精读
- [ ] **arxiv:2609.26792** — DreamStream: Towards Policy-Oriented Generative Simulation for End-to-End Driving（relevance 69.0）
  命中：closed-loop、navsim、benchmark、simulation、sim-to-real ｜ frontier 30.0 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26792` → paper-analyzer 精读
- [ ] **arxiv:2607.07601** — CARLA-GS: Decoupling Representation, Reasoning, and Physics Simulation for Autonomous Driving Corner-Case Synthesis（relevance 68.8）
  命中：carla、simulation、dataset、evaluation ｜ frontier 29.3 ｜ 2026-07-08 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2607.07601` → paper-analyzer 精读
- [ ] **arxiv:2610.04366** — Human Behavior-Informed Crash Scenario Generation with Real-World Crash Priors for Autonomous Vehicle Safety Evaluation（relevance 68.5）
  命中：closed-loop、simulation、dataset、evaluation、scenario generation ｜ frontier 28.3 ｜ 2026-10-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.04366` → paper-analyzer 精读
- [ ] **arxiv:2610.24436** — BodyBridge: Grounded Body Layers for Sim-to-Real Translation of Vulnerable Road Users（relevance 68.2）
  命中：carla、simulation、sim-to-real、evaluation ｜ frontier 27.2 ｜ 2026-10-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.24436` → paper-analyzer 精读
- [ ] **arxiv:2510.26125** — WOD-E2E: Waymo Open Dataset for End-to-End Driving in Challenging Long-tail Scenarios（relevance 67.8）
  命中：open-loop、benchmark、dataset、evaluation ｜ frontier 25.9 ｜ 2025-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2510.26125` → paper-analyzer 精读
- [ ] **arxiv:2609.33264** — VehDyn: A Driving World Model Benchmark for Vehicle Dynamics（relevance 66.6）
  命中：carla、benchmark、simulation、dataset、evaluation ｜ frontier 22.1 ｜ 2026-09-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.33264` → paper-analyzer 精读
- [ ] **arxiv:2609.27275** — BranchDrive: A Branch-Structured Dataset for Action-Conditioned Driving Prediction（relevance 66.2）
  命中：closed-loop、carla、benchmark、dataset、evaluation ｜ frontier 20.7 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27275` → paper-analyzer 精读
- [ ] **arxiv:2609.27296** — Teach-to-Crash: A Closed-Loop Student-Teacher LLM Framework for Collision-Inducing Test Scenario Generation（relevance 66.2）
  命中：closed-loop、carla、simulation、scenario generation ｜ frontier 20.7 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27296` → paper-analyzer 精读
- [ ] **arxiv:2610.13781** — SimVTA: Simulation-Grounded Video-Trajectory Alignment for Driving World Action Models（relevance 66.2）
  命中：closed-loop、navsim、simulation、evaluation ｜ frontier 20.7 ｜ 2026-10-09 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.13781` → paper-analyzer 精读
- [ ] **arxiv:2610.20693** — Orbia: Do Generated Videos Form a Consistent 3D World?（relevance 65.9）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 19.6 ｜ 2026-10-16 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.20693` → paper-analyzer 精读
- [ ] **arxiv:2611.04173** — ReconDreamer#: Self-Evolving Closed-Loop Synergy of Reconstruction and Generation for Dynamic Driving Scenes（relevance 65.0）
  命中：closed-loop、benchmark、evaluation ｜ frontier 66.7 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04173` → paper-analyzer 精读
- [ ] **arxiv:2611.06007** — MotoVerse: A Benchmark for Predictive Perception of Motorized Two-Wheelers in Dense Unstructured Traffic（relevance 65.0）
  命中：benchmark、dataset、evaluation ｜ frontier 66.6 ｜ 2026-11-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.06007` → paper-analyzer 精读
- [ ] **arxiv:2609.17757** — Imitation Learning for Autonomous Driving in CARLA（relevance 64.4）
  命中：closed-loop、carla、evaluation ｜ frontier 31.3 ｜ 2026-09-15 ｜ 代码 ✓ https://github.com/xzrderek/RayCarla
  动作：`python -m src.pipeline fetch arxiv:2609.17757` → paper-analyzer 精读
- [ ] **arxiv:2610.18449** — Autonomous Science Bench: Evaluating AI Agents for Autonomous Scientific Discovery（relevance 64.4）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 14.8 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.18449` → paper-analyzer 精读
- [ ] **arxiv:2609.32863** — SV2V-RSim: A Comprehensive Benchmark for Self-Selective V2V Cooperative Perception with Near-Realistic Data（relevance 64.0）
  命中：benchmark、simulation、sim-to-real、dataset ｜ frontier 13.3 ｜ 2026-09-26 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.32863` → paper-analyzer 精读
- [ ] **arxiv:2609.38463** — TrafficSignBench: Rule-Centric Closed-Loop Evaluation of Traffic-Sign Compliance in Autonomous Driving（relevance 64.0）
  命中：closed-loop、benchmark、simulation、evaluation、scenario generation ｜ frontier 13.4 ｜ 2026-09-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.38463` → paper-analyzer 精读
- [ ] **arxiv:2609.31814** — DriveHierarchy: A Benchmark for Diagnosing VLM Driving Capabilities from Open-Loop Understanding to Closed-Loop Execution（relevance 63.5）
  命中：closed-loop、open-loop、benchmark、simulation、dataset、evaluation ｜ frontier 11.8 ｜ 2026-09-25 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.31814` → paper-analyzer 精读
- [ ] **arxiv:2611.01663** — GatedVLA with Camera-Based Emergency Braking: AlpaSim E2E Closed Loop Challenge Technical Report（relevance 63.5）
  命中：closed-loop、open-loop、evaluation ｜ frontier 61.7 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.01663` → paper-analyzer 精读
- [ ] **arxiv:2609.27656** — InternW0: A Foundational Physical World Model for Efficient Real-World Interactions（relevance 63.4）
  命中：benchmark、simulation、dataset、evaluation ｜ frontier 11.4 ｜ 2026-09-23 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.27656` → paper-analyzer 精读
- [ ] **arxiv:2611.03067** — PlanContext: Benchmarking In-Context Driving Decision-Making（relevance 63.2）
  命中：navsim、benchmark、evaluation ｜ frontier 60.7 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.03067` → paper-analyzer 精读
- [ ] **arxiv:2604.28196** — HERMES++: Toward a Unified Driving World Model for 3D Scene Understanding and Generation（relevance 62.8）
  命中：benchmark、simulation、evaluation ｜ frontier 25.9 ｜ 2026-04-30 ｜ 代码 ✓ https://github.com/H-EmbodVis/HERMESV2
  动作：`python -m src.pipeline fetch arxiv:2604.28196` → paper-analyzer 精读
- [ ] **arxiv:2610.39287** — OpenFlyV2: An onboard vision-language-action model for aerial perception and navigation（relevance 60.4）
  命中：closed-loop、simulation、dataset ｜ frontier 51.4 ｜ 2026-10-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.39287` → paper-analyzer 精读
- [ ] **arxiv:2610.39958** — Observability-Aligned Evidential Masked Pretraining for Reliable VRU Motion Prediction（relevance 60.2）
  命中：benchmark、dataset、evaluation ｜ frontier 50.6 ｜ 2026-10-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.39958` → paper-analyzer 精读

### BEV / 占据网络与检测（8 篇）

- [ ] **arxiv:2609.00111** — Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving（relevance 79.1）
  命中：occupancy、bev、3d object detection、detection ｜ frontier 30.4 ｜ 2026-08-31 ｜ 代码 ✓ https://github.com/QwenLM/Qwen-Drive-1.0
  动作：`python -m src.pipeline fetch arxiv:2609.00111` → paper-analyzer 精读
- [ ] **arxiv:2611.04300** — CLOCs-R: Radar-Assisted Camera-LiDAR Fusion for Long-Range Object Detection（relevance 79.0）
  命中：bev、3d object detection、lidar、detection ｜ frontier 63.3 ｜ 2026-11-03 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.04300` → paper-analyzer 精读
- [ ] **arxiv:2610.37153** — FastBEVFusion: Simple Multi-Modal Fusion for 3D Object Detection at 50 FPS（relevance 75.2）
  命中：bev、3d object detection、lidar、detection ｜ frontier 50.8 ｜ 2026-10-27 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.37153` → paper-analyzer 精读
- [ ] **arxiv:2610.27617** — Provisioning Robust and Efficient LiDAR Perception for Autonomous Driving（relevance 69.3）
  命中：bev、3d object detection、lidar、detection、tracking ｜ frontier 31.0 ｜ 2026-10-20 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.27617` → paper-analyzer 精读
- [ ] **arxiv:2609.21000** — Do Spinning Radar Doppler Velocity Measurements Improve Vehicle Detection and Tracking?（relevance 64.8）
  命中：lidar、detection、tracking、multi-object tracking ｜ frontier 15.9 ｜ 2026-09-17 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.21000` → paper-analyzer 精读
- [ ] **arxiv:2609.26325** — Leveraging Vision-Based Point Cloud Map Priors for Camera-Based 3D Object Detection and Online Vectorized HD Mapping（relevance 63.5）
  命中：bev、3d object detection、lidar、detection ｜ frontier 11.8 ｜ 2026-09-22 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.26325` → paper-analyzer 精读
- [ ] **arxiv:2610.41834** — ObjectGuidedMap: An Object-Aware Model for Robust Bird's Eye View Map Prediction in High-Occlusion Scenarios（relevance 62.4）
  命中：bev、bird's eye view、detection ｜ frontier 58.0 ｜ 2026-10-30 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.41834` → paper-analyzer 精读
- [ ] **pi:cvpr2026-du-sparseworld-tc-trajectory-conditioned-sparse-occupancy-world-model-4924d7ec** — SparseWorld-TC: Trajectory-Conditioned Sparse Occupancy World Model（relevance 60.2）
  命中：occupancy、bev、bird's eye view ｜ frontier 33.9 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）

### 4D 毫米波与多传感融合（8 篇）

- [ ] **arxiv:2611.02992** — MS-DOTT: A Multi-Modal Dataset for Off-Road Traversability Estimation（relevance 76.7）
  命中：4d radar、radar、sensor fusion、multi-sensor ｜ frontier 55.6 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02992` → paper-analyzer 精读
- [ ] **arxiv:2611.02147** — Refining Roadside 4D Radar Vehicle Classification Using Point-Cloud Dispersion（relevance 74.8）
  命中：4d radar、radar、camera-radar、multi-sensor、point cloud ｜ frontier 49.3 ｜ 2026-11-01 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.02147` → paper-analyzer 精读
- [ ] **pi:cvpr2026-xia-r4det-4d-radar-camera-fusion-for-high-performance-3d-object-detection-6a644bcd** — R4Det: 4D Radar-Camera Fusion for High-Performance 3D Object Detection（relevance 69.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-06-11 ｜ venue CVPR 2026
  动作：（非 arXiv id，需自行获取 PDF）
- [ ] **arxiv:2610.16012** — Adversarial Robustness of Camera-Radar Sensor Fusion for Autonomous Driving（relevance 68.5）
  命中：radar、sensor fusion、camera-radar、multi-sensor ｜ frontier 28.2 ｜ 2026-10-12 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2610.16012` → paper-analyzer 精读
- [ ] **arxiv:2604.04797** — Multi-Modal Sensor Fusion using Hybrid Attention for Autonomous Driving（relevance 66.4）
  命中：4d radar、radar、sensor fusion、radar-camera ｜ frontier 21.3 ｜ 2026-04-06 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2604.04797` → paper-analyzer 精读
- [ ] **arxiv:2601.21454** — 4D-CAAL: 4D Radar-Camera Calibration and Auto-Labeling for Autonomous Driving（relevance 64.0）
  命中：4d radar、radar、radar-camera、point cloud ｜ frontier 13.2 ｜ 2026-01-29 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2601.21454` → paper-analyzer 精读
- [ ] **arxiv:2611.03942** — Camera Radar LiDAR Fusion via Point-Cloud Projection for Multi-Task Learning（relevance 63.7）
  命中：radar、sensor fusion、point cloud ｜ frontier 62.3 ｜ 2026-11-02 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.03942` → paper-analyzer 精读
- [ ] **arxiv:2611.05818** — Navigational Safety of Marine Surface Vehicles in Restricted Visibility: From Intelligent Vision to Vision-Centered Multi-Sensor Fusion（relevance 61.8）
  命中：radar、sensor fusion、multi-sensor ｜ frontier 56.1 ｜ 2026-11-04 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2611.05818` → paper-analyzer 精读

## 已下载 PDF，待精读（1 篇）

- [ ] **arxiv:2609.39601** — GroundingPI: A Grounding Foundation Model towards Physical Intelligence with Visual Primitives（relevance 73.9）
  命中：closed-loop、open-loop、benchmark、dataset ｜ frontier 46.4 ｜ 2026-10-13 ｜ 无开源/会议信息
  动作：`python -m src.pipeline fetch arxiv:2609.39601` → paper-analyzer 精读

## 已完成精读（0 篇）

（空）

<!-- aurora:end -->

## 我的精读顺序（人工维护，生成器不碰）

1. 

9. 爸爸手工加的条目
