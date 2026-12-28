# Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.40282`
- **前沿分**：78.0 ｜ **relevance**：83.4
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-24 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.40282) ｜ [PDF](https://arxiv.org/pdf/2612.40282)

## 摘要

Vision-Language-Action (VLA) models provide a unified framework for autonomous driving, yet existing approaches often rely on implicit attention to fuse latent world states with ego-motion information, without explicitly modeling their planning-relevant interactions. We propose Polarity-Aware Interactive Routing (PAIR), an ego-conditioned interaction module that models dynamic-geometry interactions across multiple future horizons and softly routes them through Stable, Conflict, and Fade polarity branches to construct compact planner-facing interaction tokens. We integrate PAIR into a latent-reasoning VLA framework and evaluate it on nuScenes and NAVSIM V2 using paired bootstrap analysis. Relative to exposing latent world states alone, explicit dynamic-geometry interaction modeling recovers most of the trajectory and compliance degradation on nuScenes, and polarity-aware routing adds scene-dependent gains in drivable-area compliance and in Stop-and-Go and risk-sensitive groups, at the cost of reduced motion comfort. On NAVSIM V2, PAIR consistently increases ego progress under both zero-shot and fine-tuned protocols, but trades off safety, compliance, and comfort and does not improve the overall score over generic interaction modeling. Routing and occlusion analyses indicate that the learned branches do not behave as a static mixture: routing mass shifts from Stable toward Conflict as interaction and risk increase, and the branches exhibit different visual sensitivities and spatial support patterns. These results suggest that structured polarity-aware ego-scene interaction is a viable alternative to purely implicit fusion, with benefits that are scene-dependent rather than uniform.

## 笔记（人工维护，生成器不碰）

1. **首篇精读（2026-12-28）**：PAIR 把自车条件下的动态-几何跨 horizon 交互显式化，并用 Stable/Conflict/Fade 三极性软路由构造规划 token。核心结论：nuScenes 受控消融相对 LWS 挽回大部分轨迹/合规退化，但相对 Baseline 仍差；NAVSIM V2 上总分反而低于通用交互（EP 提升伴随安全/舒适下降）；最大缺口是缺 prior 消融与闭环验证。
   **判断**：值得精读方法设计，暂不建议完整复现。
   **详阅**：`content/papers/arXiv_2612.40282/arXiv_2612.40282_分析_20261228.md`（中文翻译：同目录 `arXiv_2612.40282_中文翻译_20261228.md`）。
