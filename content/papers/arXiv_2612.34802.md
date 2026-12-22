# Autonomous Data Gathering with Radio Occupancy Planner

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34802`
- **前沿分**：61.3 ｜ **relevance**：48.4
- **主题**：感知与多传感器融合
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34802) ｜ [PDF](https://arxiv.org/pdf/2612.34802)

## 摘要

Autonomous data gathering (ADG) aims to navigate a robot to harvest data from remote sensors. Existing ADG methods fail in handling obstacle-rich environments due to a lack of efficient tightly-coupled optimization over complex radio and occupancy conditions. To fill the gap, we propose Radio Occupancy Planner (ROP), which leverages two layers of maps (i.e., radio and occupancy layers), to enable accurate data-amount and mobility-time estimation. This leads to a co-space optimization framework that unifies radio contributions and occupancy costs for robot trajectory designs. To conduct high dimensional search over electromagnetic and physical co- spaces, we propose a memory-augmented graph optimization(MGO) algorithm, which evolves anchor sets by large language model inference over historical solver memories. This allows us to convert the original large problem into a sequence of small problems with robot routing on evolving graph. Extensive simulations experiments confirm the superiority of ROP over extensive benchmark schemes.

## 笔记（人工维护，生成器不碰）

1. 
