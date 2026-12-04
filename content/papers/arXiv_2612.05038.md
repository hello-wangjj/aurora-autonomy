# Disentangling 3D Gestalt Completion and Dual-Uncertainty Blind-Spot Reasoning in Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05038`
- **前沿分**：64.5 ｜ **relevance**：34.4
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.05038) ｜ [PDF](https://arxiv.org/pdf/2612.05038)

## 摘要

Autonomous-driving vision-language models (VLMs) increasingly answer 3D spatial queries, yet existing benchmarks equate absent surface returns with empty space and conflate geometric occlusion, occluded-zone occupancy risk, and model predictive uncertainty. Across 4,649 SemanticKITTI SSC keyframes, we audit 36,134 diagnostic QA pairs and build OccReason-KITTI-Clean (21,049 train / 4,716 Val 08) with single-scan visible anchors, chance-level text/letter probes, and 1:1 matched-occluded-zone occupancy tests (ENV), where 10-feature geometric rules reach 54.68% AUROC. We propose Dual-Head QG-3DGC, uniting 3D frustum completion, paraxial Beer-Lambert attenuation, Metric 3D RoI context-halo pooling, stop-gradient heads, and a 36-token Qwen2.5-VL-7B LoRA bridge. On Val 08, RGB-Only LoRA leads All-6, whereas pure-3D QG-3DGC reaches 72.05% ENV AUROC (75.00% 1:1 bipartite matching, 4.6* lower ECE), cuts horizon MAE to 2.66 m (+17.06%), and cuts AURC to 30.50%, while 36-token LoRA attains 57.55% All-6, 68.83% ENV AUROC, and 27.23% AURC.

## 笔记（人工维护，生成器不碰）

1. 
