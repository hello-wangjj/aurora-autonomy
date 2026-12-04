# Don't Test Where You Trained: Geographic Overlap Inflates End-to-End Driving Scores

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.28177`
- **前沿分**：72.2 ｜ **relevance**：66.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-04 ｜ **来源**：papers_cool（多源：papers_cool、arxiv、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2611.28177) ｜ [PDF](https://arxiv.org/pdf/2611.28177)

## 摘要

In NAVSIMv1, the standard benchmark for end-to-end driving, 89.6% of the test scenes lie within 4m of a training scene. We show that this geographic overlap inflates the reported scores. We propose a geographically disjoint split of NAVSIMv1 and an evaluation that compares models trained on either split on the same scenes, which neither has seen in training. All sensor-based models we test, DiffusionDrive, Latent TransFuser, and DrivoR, lose 3.4 to 6.1 PDMS points on these scenes, mainly by leaving the road and coming close to other objects, against 1.5 points for a baseline without sensors. The loss concentrates where a training drive of the original split passed the same place. At all other places, models trained on the original split are no better than those trained on the geographic split. Models trained on the original split predict road geometry that no camera can see. The gap persists when the auxiliary map loss is removed, so the models memorize locations even without being supervised to. On nuScenes, the geographic split cuts SparseDrive's mapping accuracy by 59% and also degrades its planning. Driving scores on logged scenes thus partly measure how well a model remembers the test locations. We release the split to evaluate generalization to new places: https://github.com/w-poh/geosplit-navsim .

## 笔记（人工维护，生成器不碰）

1. 
