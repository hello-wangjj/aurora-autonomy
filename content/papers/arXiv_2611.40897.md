# GWMDriveVLA: A Comprehensive Benchmark for Driving Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.40897`
- **前沿分**：77.4 ｜ **relevance**：83.2
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.40897) ｜ [PDF](https://arxiv.org/pdf/2611.40897)

## 摘要

Vision-language-action (VLA) models have emerged as a promising paradigm for autonomous driving, bringing the world knowledge and reasoning of large vision-language models to safety-critical trajectory planning, yet their reliability when cameras blur, darken, or compress remains poorly understood. It is unclear which design choices yield both accuracy and robustness, as methods differ in inputs, training recipes, and evaluation code, while clean benchmark scores reveal little about performance under corruption. We introduce GWMDriveVLA, a unified codebase and benchmark for driving VLAs that natively runs ten VLA families and a world-action reference on NAVSIM, nuScenes, and Bench2Drive, reproduces their reported results, and evaluates all methods with a common image-corruption layer and protocol. Our analysis reveals that ground-truth selection of the best sampled trajectory inflates PDMS by 0.90-1.34 points, exceeding many method gaps; clean accuracy does not predict robustness; and RL improves clean scores but has method-dependent effects on robustness. These findings motivate DriveBase+, a strong, robust baseline that adapts an 8B VLM with corruption augmentation before standard GRPO. On NAVSIM navtest, DriveBase+ ranks first among all compared methods on clean inputs (91.27 PDMS) and under every primary corruption (90.78 mean PDMS), while halving the degradation of its 2B predecessor. Code is available at https://github.com/GWM-Drive-Research/GWMDriveVLA.

## 笔记（人工维护，生成器不碰）

1. 
