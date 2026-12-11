# VectorReLoc: Reliable Vectorized SD Map Visual Re-localization with Contrastive Feature Alignment

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.12930`
- **前沿分**：63.0 ｜ **relevance**：63.9
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-08 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.12930) ｜ [PDF](https://arxiv.org/pdf/2612.12930)

## 摘要

Standard-definition (SD) maps are widely used in autonomous driving, but accurate ego-centric SD map retrieval typically relies on costly RTK-GNSS joint localization. In contrast, low-cost GNSS introduces meter-level 3-DoF pose offsets with high variance, yielding misaligned local maps that can degrade downstream planning and control. Prior visual re-localization methods mostly rely on dense rasterized BEV representations, which are computation-heavy and easily distracted by scene content irrelevant to road geometry. We propose VectorReLoc, the first sparse re-localization framework that directly aligns vectorized SD maps with online-constructed vectorized visual maps to estimate the 3-DoF pose offset. VectorReLoc further introduces a feature alignment objective that structures the embedding space for accurate offset regression, together with a reliability predictor to identify potentially unreliable corrections and mitigate silent failures. To enable realistic training and evaluation, we additionally present a large-scale dataset with paired RTK-retrieved and GNSS-retrieved SD maps, providing real pose-offset labels rather than simulated noise used in prior work. Experiments on public benchmarks and the proposed dataset demonstrate improved accuracy, robustness, and efficiency over previous approaches.

## 笔记（人工维护，生成器不碰）

1. 
