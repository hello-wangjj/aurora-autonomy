# Scenario-Driven Post-Training of End-to-End Autonomous Driving Models via Dual-Source Trajectory Distillation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.42813`
- **前沿分**：63.9 ｜ **relevance**：64.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-26 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.42813) ｜ [PDF](https://arxiv.org/pdf/2612.42813)

## 摘要

Adapting to complex traffic interactions remains challenging for vision-based end-to-end autonomous driving models. Although corrective post-training can improve planning in targeted scenarios, it may compromise previously learned behaviors. Moreover, simply increasing the volume of training data does not necessarily improve adaptation, while repeatedly computing unchanged planning representations incurs unnecessary computational overhead. To address these challenges, this paper proposes a scenario-driven post-training framework that integrates interactive scenario construction, dual-source trajectory distillation, and planning input reuse. The ADISS-20 suite comprises 20 routes systematically designed to capture diverse traffic interactions, varying levels of complexity, and different road geometries. Corrections from a privileged teacher are integrated with predictions from the initial model to balance behavioral adaptation and preservation, while frozen planning representations are cached and reused across optimization iterations to reduce redundant computation. The proposed framework is instantiated on UniAD and evaluated on Bench2Drive v0.0.4 with the teacher disabled. Using 11,055 corrective samples collected from only 15 active routes, the ADISS-20 correction-only model achieves a mean Driving Score of 44.19 across all 220 routes, exceeding the published UniAD reference of 38.69 by 5.50 points. Among five locally evaluated models on 44 development routes, it achieves the highest Driving Score of 47.19, outperforming the 46.31 baseline and historical 64-route adaptations scoring 40.15 and 37.22. These results, reinforced by progress-penalty decomposition and matched-budget retention analyses, suggest that carefully designed interactive scenarios can enable effective closed-loop adaptation with substantially reduced requirements for corrective data collection.

## 笔记（人工维护，生成器不碰）

1. 
