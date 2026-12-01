# RiskStage: Low-Cost Scene-Adaptive Generation of Safety-Critical Driving Scenarios with Semantic Feed-Forward Gaussians

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.38776`
- **前沿分**：61.8 ｜ **relevance**：63.5
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-11-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.38776) ｜ [PDF](https://arxiv.org/pdf/2611.38776)

## 摘要

Safety-critical scenarios are essential for testing and training end-to-end (E2E) driving models, yet generating them at scale with realistic appearance while keeping them solvable for the ego vehicle remains challenging. We present RiskStage, a framework for low-cost generation of safety-critical 3D driving scenarios. The framework first uses Semantic Feed-Forward Gaussians (SFG) to reconstruct a unified, editable 3D representation of geometry, appearance, and semantics from multi-view images without scene-specific optimization. Building on this representation, Scene-Adaptive Interaction Generation (SAIG) constructs challenging yet solvable interactions. It initializes an adversarial vehicle based on road geometry and surrounding traffic and guides trajectory search by evaluating ego avoidance responses under full-scene constraints. Coordinated Generation Scheduling (CGS) coordinates computation across SFG-based scene reconstruction and multi-view observation synthesis for SAIG-generated interactions to reduce computational cost. The resulting scenarios pair synchronized multi-view observations with pseudo-expert ego trajectories, supporting both testing and training. Extensive experiments on nuScenes demonstrate that RiskStage generates visually realistic scenarios with diverse interactions while reducing GPU time per valid scenario by a factor of 11.1-13.3 compared with video-based baselines. Evaluations on three E2E driving models show that the generated scenarios expose model limitations. Compared with controls fine-tuned on original-scene renderings, models fine-tuned with these data achieve relative reductions of 8.6%-12.5% in open-loop collision rates on the adversarial test set. Fine-tuning with these data can also improve closed-loop driving performance.

## 笔记（人工维护，生成器不碰）

1. 
