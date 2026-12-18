# KART: Key-Value Adapter for Rig Transfer to Generalize a Driving VLA Across Vehicle Platforms

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.28003`
- **前沿分**：74.0 ｜ **relevance**：52.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-17 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.28003) ｜ [PDF](https://arxiv.org/pdf/2612.28003)

## 摘要

A vision-language-action driving model on another vehicle observes the road through a different camera rig. This study investigated how much the released Alpamayo 2 Edge degrades in closed loop when only the camera rig changes, and whether it can be adapted without target-vehicle recordings. At the reported inference latency, its scene score on validation scenes decreased from 0.953 (passenger-vehicle rig) to 0.775 (truck rig) and 0.698 (bus rig). Neither image reprojection nor supervised fine-tuning improved closed-loop driving. KART, a key-value adapter for rig transfer, adds a low-rank correction to the cached keys and values read by the frozen action expert. Its 4.1M parameters learn from the model's own best samples in simulation. With another truck's recordings added, KART raised the scene score on test scenes with the truck rig from 0.670 to 0.732 and lowered the at-fault collision rate from 0.144 to 0.096. With an unseen bus rig, the scene score increased from 0.657 to 0.710. KART reduced the displacement error by 37% on held-out scenes of that truck and, trained in simulation alone with randomized rigs, by 14% on a real passenger vehicle with a different camera configuration. The released model can thus be adapted without retraining.

## 笔记（人工维护，生成器不碰）

1. 
