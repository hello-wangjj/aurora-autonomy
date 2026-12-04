# TTT-Drive: Test-Time Scene Memory for Feed-Forward Dynamic Urban Reconstruction

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.04347`
- **前沿分**：67.3 ｜ **relevance**：35.2
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-02 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.04347) ｜ [PDF](https://arxiv.org/pdf/2612.04347)

## 摘要

Feed-forward reconstruction of urban driving scenes must aggregate synchronized multi-camera observations over long temporal horizons while preserving moving traffic participants. Existing methods often rely on global cross-view attention, whose quadratic cost becomes prohibitive for long driving clips. We present TTT-Drive, a local-to-global framework tailored to this structure: views synchronized at each timestep first exchange spatial evidence, and the resulting features are then aggregated into a TTT fast-weight memory. This hierarchy bounds explicit attention while enabling long-range temporal aggregation. To model motion, we separate static and dynamic Gaussians, propagate dynamic instances using object-motion cues, and apply dynamic-region and temporal-warp supervision. On long-horizon nuScenes and zero-shot Waymo and Argoverse 2 evaluations, TTT-Drive outperforms the evaluated baselines in full-image and dynamic-region quality while remaining feasible at horizons where several attention-based methods run out of memory. Our project page: https://aim-uofa.github.io/TTT-Drive/

## 笔记（人工维护，生成器不碰）

1. 
