# ConVeRT: Verifying Offline VLM Constraints for Weather-Aware Driving Policy Fine-Tuning

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.04460`
- **前沿分**：67.1 ｜ **relevance**：50.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-02 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.04460) ｜ [PDF](https://arxiv.org/pdf/2612.04460)

## 摘要

Vision-language models (VLMs) can reason about driving scenes but are too slow for a control loop, while reinforcement learning (RL) planners run in real time with safety thresholds set by hand. We let a frozen VLM propose scene-dependent driving constraints offline from nuScenes frames and fine-tune an RL planner under them, so that only the planner runs at test time. The VLM selects constraints from a fixed catalog and sets their thresholds, and a rule-based verifier rejects proposals that fall below safety floors, omit a required constraint, are looser in rain or at night than clear-weather limits, or fail a simplified one-second check. We fine-tune the pretrained CaRL planner with PPO-Lagrangian in CARLA, where rain lowers tire friction and darkness limits visibility, and compare the VLM constraints with a hand-written weather table. After reward-only fine-tuning, the planner runs red lights in 38% of episodes in Town05, which was held out during fine-tuning. The constrained groups share a red-light cost and run red lights less often. Constraints from either source reduce collisions relative to CaRL but cost progress, depending on the cap on the Lagrange multipliers; most rate multipliers reach this cap, and the rate budgets are not met. At the lower cap, planners fine-tuned under either source reach similar driving scores, but those under VLM constraints have fewer collisions (pooled over settings and seeds, 0.15 vs. 0.29 per km) and drive more slowly. This advantage does not appear when all six groups are retrained with weather inputs to the actor, so we do not attribute it to the VLM's judgement. Success varied less across seeds with the verifier only in the original higher-cap runs.

## 笔记（人工维护，生成器不碰）

1. 
