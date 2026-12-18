# SeamPrune: One Visual-Token Pruner for Any Driving VLA

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.25979`
- **前沿分**：88.1 ｜ **relevance**：71.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-16 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.25979) ｜ [PDF](https://arxiv.org/pdf/2612.25979)

## 摘要

Driving vision-language-action models spend their inference on thousands of visual tokens. Most existing pruning methods read attention to decide which tokens to drop, which means those language-model layers are already paid; while a fixed rule at the vision-language interface avoids that cost, it does not travel as a trained scorer. SeamPrune learns the score at that interface. An 18,561-parameter MLP reads 14 width-free statistics (11 on single-frame layouts), trained once by distilling a fixed layer-12 attention row; at test time no language-model layer runs before the cut. On all 11,576 NAVSIM scenarios, keeping half and 30% of the visual tokens costs only 0.06 and 0.05 points of Predictive Driver Model Score (PDMS) --- both intervals contain zero, statistically tied with attention-reading SOTA --- while random and uniform pruning at the same budgets lose 5.08 and 4.21 points. The method runs at 1.27x and 1.45x end-to-end (+27%/+45% speedup), the lowest latency of any arm. The same 14-d weights transfer across scale (8B to 2B InternVL, 0.09 points) and family (AutoVLA-3B/Qwen2.5-VL, 0.62 points); on single-frame layouts, where three statistics degenerate, a dimension-aligned 11-d variant runs closed-loop CARLA, where route completion rises by 39 points with driving score unchanged. On three first-person games, with no game data, the same checkpoint posts the highest firing rate of any arm (88.1%, against 39.3% for FastV), and in real-time play the agent it drives moves more smoothly, responds more promptly, and its per-round kills essentially always beat the no-pruning baseline.

## 笔记（人工维护，生成器不碰）

1. 
