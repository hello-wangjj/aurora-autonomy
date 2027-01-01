# Patch2Fly: Aligning Visual Tokens with Action Space for Aerial Vision-Language Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.46016`
- **前沿分**：68.0 ｜ **relevance**：80.4
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-29 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.46016) ｜ [PDF](https://arxiv.org/pdf/2612.46016)

## 摘要

Most vision-language-action (VLA) models for aerial navigation are trained by behavioral cloning. At each decision step, these methods supervise the model only on the action the expert executed, making limited use of the local navigation intent implicit in the expert's subsequent trajectory and the scene geometry captured by synchronized observations. We propose Patch2Fly, a framework for dense action supervision. Using camera geometry, we map each image patch in the front and downward views to a patch action consisting of a fixed-length 3D displacement and the corresponding yaw rotation. This mapping establishes a one-to-one correspondence between visual tokens and candidate flight actions. During training, we construct a Progress Map from a lookahead point on the expert trajectory and a Clearance Map from synchronized depth observations. Together, these maps supervise both task progress and collision risk for every candidate action in the field of view. At inference, the model takes only the two RGB views and a language instruction and predicts both maps and the probability of arrival in parallel in a single forward pass. A controller then makes closed-loop decisions subject to field-of-view and clearance constraints. On the Seen, Unseen Object, and Unseen Map splits of UAV-Need-Help, Patch2Fly achieves closed-loop navigation success rates of 77.79%, 74.88%, and 59.29%, respectively, with the last rising to 66.18% after clearance scale calibration. Patch2Fly achieves the highest success rates among the imitation learning methods trained solely on offline expert demonstrations.

## 笔记（人工维护，生成器不碰）

1. 
