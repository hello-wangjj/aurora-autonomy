# GenLPO: Generation-Informed Local Preference Optimization for Driving World Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.38965`
- **前沿分**：62.9 ｜ **relevance**：33.9
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-11-28 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.38965) ｜ [PDF](https://arxiv.org/pdf/2611.38965)

## 摘要

Driving world models enable controllable synthesis of evolving traffic scenes for autonomous driving. While preference optimization offers a promising way to refine these models, video-level comparisons do not explicitly distinguish regions needing refinement, and random local selection ignores discrepancies in generated content. In generated driving scenes, object mismatches involving dynamic traffic participants and cross-frame geometric inconsistencies in static surroundings provide complementary cues for targeted region selection. Therefore, we propose GenLPO, a localized preference optimization framework that uses the model's own generations to guide both region selection and preference construction. Specifically, we introduce Object Mismatch Localization (OML) to identify missing or displaced traffic participants through object-level spatial correspondence, and Geometric Inconsistency Localization (GIL) to localize static-scene discrepancies through cross-frame geometric analysis. Generation-Informed Preference Construction (GIPC) constructs verified local preference pairs by replacing selected real-video regions with model-generated content while preserving surrounding context. These preferences drive region-aware direct preference optimization within an iterative generation-feedback loop. Experiments on nuScenes demonstrate consistent improvements across multiple metrics on MagicDrive-V2 and UniMLVG, including FVD reductions of 17.5% and 18.8%, respectively. Qualitative results further reveal clearer scene structures, more complete traffic content, and improved object-level visual fidelity.

## 笔记（人工维护，生成器不碰）

1. 
