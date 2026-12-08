# NaviDrive: Navigation Reasoning with Intent-Specific Experts for End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.07032`
- **前沿分**：64.1 ｜ **relevance**：79.2
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-04 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.07032) ｜ [PDF](https://arxiv.org/pdf/2612.07032)

## 摘要

End-to-end (E2E) autonomous driving has advanced rapidly, with growing emphasis on ensuring driving safety. However, reaching a destination along a prescribed route also requires navigation reasoning, such as choosing the right lane well before an upcoming turn, which has been largely overlooked as an explicit decision in E2E planning. To this end, we propose NaviDrive, an E2E framework that first decides the navigation intent and then plans the trajectory to realize it. Specifically, IntentGuide predicts a navigation meta-action from the standard-definition (SD) route and sensor observations, and IntentExpert executes it with a dedicated trajectory expert under Safety Guardrail. Furthermore, to address the scarcity of lane changes and turns in real-world logs, Counterfactual Navigation Augmentation renders photorealistic demonstrations of the maneuvers required under alternative lanes or routes. As a result, NaviDrive achieves state-of-the-art performance, with a RouteDS of 74.4 in closed-loop evaluation on Odyssey and an EPDMS of 90.8 in open-loop evaluation on NAVSIM.

## 笔记（人工维护，生成器不碰）

1. 
