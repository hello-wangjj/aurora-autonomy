# Argonaut: Evidence-Aware Multimodal Scenario Mining for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.23374`
- **前沿分**：62.6 ｜ **relevance**：33.8
- **主题**：感知与多传感器融合、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.23374) ｜ [PDF](https://arxiv.org/pdf/2612.23374)

## 摘要

Scenario mining retrieves events of interest from large collections of multimodal autonomous vehicle (AV) driving logs. Existing methods struggle to identify and evaluate the evidence required by open-ended natural-language queries with sufficient accuracy and efficiency. To address this limitation, we present Argonaut, an evidence-aware framework for natural-language scenario mining. In Argonaut, a large language model planner identifies the evidence required by each query and selects the appropriate retrieval pathway. For queries defined by structured evidence such as actor motion and map geometry, the symbolic matching pathway translates open-ended descriptions into logical combinations of predefined atomic functions and evaluates them deterministically. For queries requiring visual evidence such as object appearance or scene context, the visual reasoning pathway uses a vision-language model to localize events directly in camera footage and link the observed actors to their 3D tracks. In the CVPR 2026 Argoverse 2 Scenario Mining Challenge, Argonaut ranks first in log-level retrieval (80.75 Log Balanced Accuracy) and actor-level tracking (55.11 HOTA-Track), and second in timestamp-level localization (75.50 Timestamp Balanced Accuracy) and temporal actor tracking (37.04 HOTA-Temporal), substantially outperforming existing code-generation baselines across all four metrics. Ablation studies show that evidence-aware routing improves all four retrieval metrics over relying on either pathway alone, enabling Argonaut to retrieve diverse driving scenarios with high accuracy and low inference cost. These results establish Argonaut as a practical framework for building targeted collections of real-world driving events for AV development and evaluation. Our code will be available at https://michigan-traffic-lab.github.io/Argonaut/.

## 笔记（人工维护，生成器不碰）

1. 
