# BATPriors: Learning Behavior-Aware Trajectory Priors for End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.13257`
- **前沿分**：72.2 ｜ **relevance**：66.7
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-08 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.13257) ｜ [PDF](https://arxiv.org/pdf/2612.13257)

## 摘要

A single driving scene may support multiple feasible maneuvers, yet existing driving datasets typically provide only one expert trajectory per scene. Learning a behavior-agnostic policy from such supervision is therefore ill-posed: deterministic regression averages over plausible modes, while winner-takes-all training requires reliable mode assignment and can suffer from sparse or biased supervision. Precomputed anchors restore explicit multimodality, but fixed path-speed patterns trade scene-specific coverage against online selection cost. To address these challenges, we propose Learning Behavior-Aware Trajectory Priors (BATPriors), an end-to-end planning framework that generates scene-conditioned trajectory priors for distinct driving behaviors. Specifically, each learnable behavior query represents a combination of lateral and longitudinal maneuvers and attends to hidden representations from multiple layers of a vision-language model (VLM). The trajectory decoder transforms the behavior features into trajectory priors corresponding to different driving behaviors. Building on behavior-conditioned trajectory priors, BATPriors generates multiple candidate trajectories for each driving behavior and refines them using local BEV features sampled within vehicle-geometry-aware regions. These features enhance the representation of the vehicle's spatial relationships with the road and surrounding traffic participants at future poses, providing local geometric information to guide trajectory refinement. BATPriors achieves a PDMS of 92.7 on NAVSIM v1 and an EPDMS of 89.3 on NAVSIM v2.

## 笔记（人工维护，生成器不碰）

1. 
