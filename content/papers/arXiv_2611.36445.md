# Apollo World: Building Driveable Worlds at Scale

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.36445`
- **前沿分**：71.1 ｜ **relevance**：51.3
- **主题**：工业界产品与量产、数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-11-26 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.36445) ｜ [PDF](https://arxiv.org/pdf/2611.36445)

## 摘要

Autonomous driving requires experience with rare and unfamiliar situations, as well as interactions that change in response to the vehicle's actions. Driving logs provide an essential foundation, but each recording captures only one realization of a scene: one route, one set of conditions, and one sequence of interactions. To model how these interactions unfold under different driving decisions, we introduce Apollo World, an agentic multimodal world model for autonomous driving. Apollo World builds an Agentic World in which traffic participants are modeled as interacting AI-driven agents. Each agent pursues its own goal and adapts its behavior to the ego vehicle and other agents. These interactions drive world evolution, while Generative World jointly produces the corresponding multi-view camera and LiDAR observations in causal order. Generation is conditioned on predicted agent states through either layouts or, where reconstructions are available, Gaussian renderings of the reconstructed scene, which provide captured geometry and appearance. Apollo World enables autonomy stacks to explore driving worlds beyond recorded experience through closed-loop interaction, from individual scenarios to continuous virtual rides analogous to complete robotaxi trips. Scenario-level interactions support focused exploration and learning in controlled driving situations; trip-level interactions support training and evaluation through sustained experience as decisions and their consequences unfold over an entire journey.

## 笔记（人工维护，生成器不碰）

1. 
