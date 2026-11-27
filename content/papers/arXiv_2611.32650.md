# LaWanle: Why Can't Leading Driving Models Make a Simple Turn?

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.32650`
- **前沿分**：68.1 ｜ **relevance**：65.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-11-24 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.32650) ｜ [PDF](https://arxiv.org/pdf/2611.32650)

## 摘要

We were surprised to find that leading end-to-end driving models across major paradigms, despite scoring close to human drivers on NAVSIM, cannot reliably make a simple 90-degree turn in photorealistic closed-loop simulators. To investigate why, we build LaWanle, a benchmark of turns drawn from three such simulators. Driving each turn from several starts, we find that the same model passes it from one start and fails it from another, and that the two drives look alike until they enter the junction. Rotating the car by a few degrees at the junction entry can fail a turn it otherwise passes. Conversely, a slight heading correction to the plans can rescue about half of the failed turns we tested. Such errors arise when a model drives by itself, so we post-train an open-source lane-keeping model with closed-loop DAgger on its lateral path. Training 5% of its parameters is enough to raise its turn pass rate from 19% to 76%. The gain transfers to the two other benchmarks, where the policy also scores among the leading models. Further fine-tuning on recovery data repairs the deviations it is trained on but, against a control trained equally long, improves turns on none of the three benchmarks, and every variant stays far below a human driver.

## 笔记（人工维护，生成器不碰）

1. 
