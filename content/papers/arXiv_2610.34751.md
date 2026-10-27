# Adaptive Probe Design for Auditing AI Agents

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.34751`
- **前沿分**：74.2 ｜ **relevance**：52.3
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-10-26 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2610.34751) ｜ [PDF](https://arxiv.org/pdf/2610.34751)

## 摘要

How can we audit an AI agent before it is safe and practical to deploy? A central task is to estimate its performance under the intended deployment policy (the target policy). However, historical observations may provide insufficient coverage of relevant states and actions, limiting evaluation reliability. We propose CAD (Flow-Constrained Audit Design), a framework that combines historical logs with a limited budget of targeted audit trials (probes). The key idea is to design probes that minimize the mismatch between the combined state-action visitation distribution (occupancy) of the logs and probes and that of the target policy. We formulate this design as a constrained convex optimization problem, directing probes toward regions important to the target policy but underrepresented in historical logs. We develop an adaptive algorithm that iteratively estimates environment dynamics and occupancies to update the probe policy. We link occupancy mismatch to bounds on mean squared error and asymptotic variance, and establish error bounds for CAD's adaptive estimator in finite and continuous state spaces. Experiments in Gridworld, LunarLander, and autonomous driving using real-world logs from the Waymo Open Motion Dataset show improved estimation accuracy over alternative data collection and probe designs.

## 笔记（人工维护，生成器不碰）

1. 
