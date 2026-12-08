# OccCopy: History-Anchored Token Copying for Occupancy World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.08146`
- **前沿分**：61.6 ｜ **relevance**：48.5
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-01 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.08146) ｜ [PDF](https://arxiv.org/pdf/2612.08146)

## 摘要

Occupancy world models forecast how road users and infrastructure will occupy the space around an automated vehicle, so that candidate trajectories can be checked for collisions. Because most occupied space is static, much of the future is the observed past seen from a new viewpoint. We exploit and examine this property on Occ3D-nuScenes. We propose OccCopy, a copy head with 23,522 parameters for autoregressive token-based world models. At every step, our head warps the last observed frame into the ego frame predicted by the base model, lets each cell point to aligned tokens nearby, and mixes the copied and the base token distributions through a learned spatial gate. Attached to a frozen base model that predicts its own ego motion, our head raises the mean intersection over union from 17.49 to 18.20 percent, mainly on vehicles and small objects. We further show that pasting the static voxels of the aligned last frame reaches 18.47 percent without training and 18.90 percent together with our head, and that our feature-level variant raises the continuous-latent I2-World from 39.69 to 41.21 percent under ground-truth ego motion. We then translate the last observed frame with the ground-truth future ego pose and obtain 39.20 percent with the full pose and 33.66 percent with a planar pose, comparable to methods receiving the same pose information, but only 17.56 percent with a predicted pose. Finally, we identify a discretization artifact in a common collision metric and recommend the predicted-ego setting as the primary benchmark.

## 笔记（人工维护，生成器不碰）

1. 
