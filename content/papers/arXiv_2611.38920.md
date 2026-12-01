# Bench2Drive-Plan: Bridging Privileged Planner and End-to-End Autonomous Driving under Shared Protocols

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.38920`
- **前沿分**：76.6 ｜ **relevance**：68.0
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-11-28 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.38920) ｜ [PDF](https://arxiv.org/pdf/2611.38920)

## 摘要

Learning-based autonomous driving has developed in two separate communities based on the input information. Privileged planners receive ground-truth object states and HD maps while end-to-end models use raw sensor inputs. Despite sharing many similar modeling ideas, differences in scene inputs, simulation, and metrics make it difficult to compare results and transfer insights across them. In this work, we introduce Bench2Drive-Plan to bridge this gap by evaluating privileged planners under current end-to-end protocols. On Bench2Drive, we implement vectorized, diffusion-based, and language-based planning baselines. We also implement two raster-based CNN baselines using RGB semantic BEV images and multi-channel semantic masks, respectively. Building on this benchmark, we conduct a cross-paradigm study of PLUTO and VAD. By exchanging their input modules, we find that ground-truth scene inputs do not confer a large inherent performance advantage over learned perception. Further experiments examine the role of internal designs in the performance gap and provide additional support for this finding. Besides, We also test whether camera images provide useful information beyond structured scene states. Additional images bring no consistent gains on Bench2Drive-Plan but improve some planners on NAVSIM, suggesting that visual cues may benefit planning in real-world scenes. Together, these studies show how a shared benchmark can benefit the studies of the two communities and we hope Bench2Drive-Plan could pave the way for future studies about synergistically training planner and end-to-end models.Project repository: https://github.com/chtholly3/Bench2Drive-Plan.

## 笔记（人工维护，生成器不碰）

1. 
