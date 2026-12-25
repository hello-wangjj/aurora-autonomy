# FORA: Allocating Gaussians Across Time for Feed-Forward Driving Scene Reconstruction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.41130`
- **前沿分**：70.9 ｜ **relevance**：0.0
- **主题**：工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-24 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.41130) ｜ [PDF](https://arxiv.org/pdf/2612.41130)

## 摘要

A driving camera may observe the same stretch of road in every frame but glimpse a vehicle boundary only briefly. Assigning one Gaussian to each image pixel ties the representation to how often a surface is seen. We introduce FORA, which shares a foreground Gaussian budget across a video window. A preview localizes errors in the source images. Depth-consistent reprojection estimates how much evidence other frames provide for each location. A joint ranking then selects extra primitives at diminishing marginal utility. Integrated into four feed-forward models, FORA improves reconstruction by 0.80 to 3.57 dB and temporal interpolation by 0.45 to 1.38 dB on 202 Waymo validation scenes with eight front-camera inputs. The DGGT integration also improves interpolation by 4.41 dB on nuScenes without target-domain fitting. To isolate placement, we freeze the trained candidates and match the active count. On the first window of each Waymo scene, FORA gains 1.50 dB over uniform allocation in reconstruction and 0.16 dB in interpolation. Ranking by preview error alone recovers most of these gains. Temporal support shifts capacity toward weakly observed edges, sometimes at the expense of detail elsewhere.

## 笔记（人工维护，生成器不碰）

1. 
