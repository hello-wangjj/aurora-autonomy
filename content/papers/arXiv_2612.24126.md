# NavHumans: Safety-Critical Pedestrian Scenarios for Post-Training and Closed-Loop Evaluation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.24126`
- **前沿分**：67.9 ｜ **relevance**：80.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-15 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.24126) ｜ [PDF](https://arxiv.org/pdf/2612.24126)

## 摘要

End-to-end driving planners are trained and evaluated on real-world logs recorded under safe, everyday driving, which rarely contain safety-critical scenarios such as a pedestrian stepping out from behind a parked vehicle or crossing outside a marked crosswalk. In NAVSIM v1, only 3.5% of training sequences contain a pedestrian crossing event, and a much smaller percentage happen outside of designated locations such as crosswalks---too few to provide a reliable training signal for high-risk contexts. We introduce NavHumans, a benchmark and data generator for pedestrian-ego conflicts in photorealistic closed-loop simulation. The benchmark contains 277 scenes, scored with a closed-loop protocol on general driving (PDMS) and pedestrian collision avoidance. The data generator procedurally inserts pedestrians into 3D Gaussian Splatting reconstructions of real driving scenes in a way that ensures a collision along the recorded trajectory while leaving sufficient response time to prevent it. This approach produces safety-critical training scenarios at scale for both RL and supervised fine-tuning. Training on generated scenes reduces pedestrian-collision rates from 28.9% to 7.2% for VADv2 and from 47.3% to 20.1% for DriveVLA-W0, while improving driving scores and maintaining performance on the original scenes without inserted pedestrians.

## 笔记（人工维护，生成器不碰）

1. 
