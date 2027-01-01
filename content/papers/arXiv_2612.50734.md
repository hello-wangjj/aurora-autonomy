# PolarFlow: World-Guided Reinforcement Learning via Attraction and Repulsion for One-Step Driving Policies

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.50734`
- **前沿分**：83.9 ｜ **relevance**：85.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-31 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.50734) ｜ [PDF](https://arxiv.org/pdf/2612.50734)

## 摘要

World-action models (WAMs) leverage scenario prediction to provide flow-matching action experts with rich spatiotemporal priors for end-to-end autonomous driving. However, existing WAMs entangle scene conditioning and policy exploration with action-level noise and stochastic transitions, yielding redundant, noise-sensitive world features and limited, inefficient exploration for one-step planners. We train PolarFlow, a one-step planner, with world-guided RL that combines attraction and repulsion in control space. It aggregates multi-view dynamics into compact scene registers and injects these world representations into action generation via asymmetric joint attention and adaptive layer normalization. During training, ExploreNet queries the same registers to guide joint sampling of longitudinal acceleration and yaw rate sequences, generating a group of candidate trajectories per scene for RL. One-step reinforcement flow distillation maps signed advantages derived from intra-group reward differences to a single velocity target. This target jointly updates the world model and planner, steering the policy toward higher-reward maneuvers and away from lower-reward ones. Trained solely on NAVSIM, PolarFlow generates a single trajectory in one step, scoring 93.76 PDMS and 93.00 EPDMS on navtest. It also sets the state of the art in zero-shot planning on nuScenes and in closed-loop driving on HUGSIM and WorldEngine. Code is available at https://github.com/wyh-autonomy/PolarFlow.

## 笔记（人工维护，生成器不碰）

1. 
