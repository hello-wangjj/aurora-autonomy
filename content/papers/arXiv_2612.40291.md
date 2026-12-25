# SpecDrive: Selective Distillation from Perception Specialists for End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40291`
- **前沿分**：78.6 ｜ **relevance**：68.6
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-24 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.40291) ｜ [PDF](https://arxiv.org/pdf/2612.40291)

## 摘要

Standalone perception models encode object geometry and road structure, yet their representations are not optimized for trajectory planning. Transferring this knowledge to an end-to-end driving system requires identifying planning-relevant information and teaching the planner how to use it. We propose a selective distillation framework that transfers knowledge from pretrained detection and mapping models to a camera-only driving planner through two complementary objectives. Probe-Guided BEV KD trains planning-grounded probes on frozen teacher features to evaluate candidate trajectories, and uses them to selectively transfer only the BEV features and anchor-level responses that govern planning decisions. Refiner KD uses specialist teacher refiners built on the same frozen features to evaluate and correct the student's own candidate trajectories, directly supervising candidate scoring and refinement. With a ResNet-34 backbone, SpecDrive achieves state-of-the-art results across benchmarks, reaching 93.2 PDMS (NAVSIM-v1) and 92.3 EPDMS (NAVSIM-v2) on navtest, 45.7 EPDMS on navhard, and 41.2 HD-Score on HUGSIM.

## 笔记（人工维护，生成器不碰）

1. 
