# Trajectory-guided Control Prediction for End-to-end Autonomous Driving: A Simple yet Strong Baseline

> 由 `src/generate/knowledge.py` 生成的经典论文卡片（经典种子层，不受 frontier 衰减门槛限制），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2206.08129`
- **前沿分**：23.1 ｜ **relevance**：51.9
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2022-06-16 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2206.08129) ｜ [PDF](https://arxiv.org/pdf/2206.08129)

## 摘要

Current end-to-end autonomous driving methods either run a controller based on a planned trajectory or perform control prediction directly, which have spanned two separately studied lines of research. Seeing their potential mutual benefits to each other, this paper takes the initiative to explore the combination of these two well-developed worlds. Specifically, our integrated approach has two branches for trajectory planning and direct control, respectively. The trajectory branch predicts the future trajectory, while the control branch involves a novel multi-step prediction scheme such that the relationship between current actions and future states can be reasoned. The two branches are connected so that the control branch receives corresponding guidance from the trajectory branch at each time step. The outputs from two branches are then fused to achieve complementary advantages. Our results are evaluated in the closed-loop urban driving setting with challenging scenarios using the CARLA simulator. Even with a monocular camera input, the proposed approach ranks first on the official CARLA Leaderboard, outperforming other complex candidates with multiple sensors or fusion mechanisms by a large margin. The source code is publicly available at https://github.com/OpenPerceptionX/TCP

## 笔记（人工维护，生成器不碰）

1. 
