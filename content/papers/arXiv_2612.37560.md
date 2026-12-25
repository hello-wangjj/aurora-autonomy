# CooperTrace: Cooperative Multi-Modal End-to-End Motion Prediction via V2X Communication

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.37560`
- **前沿分**：65.1 ｜ **relevance**：49.5
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合、工业界产品与量产
- **发布**：2026-12-22 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.37560) ｜ [PDF](https://arxiv.org/pdf/2612.37560)

## 摘要

Modern autonomous driving stacks transition from modular pipelines to end-to-end learning frameworks. Equipped with diverse sensing modalities, autonomous vehicles are increasingly robust to sensor degradation and long-tail events. In the meantime, leveraging Vehicle-to-everything (V2X) communication, recent cooperative autonomy research also expands from perception to downstream tasks, demonstrating the benefits of situational awareness beyond individual sensing range. However, it is unclear how multi-modal sensing would interact with the end-to-end learning paradigm in the V2X setting. In this paper, we present CooperTrace, a cooperative, multi-modal, and end-to-end motion prediction framework to explore the feasibility and efficacy of this three-fold combination. CooperTrace fuses LiDAR and camera at every agent, attends to the features of connected agents, and trains the forecaster on explicit tracker-generated cooperative histories. Under a unified protocol that counts the agents each method misses, we find that recent query-centric cooperative systems lose accuracy by discarding explicit coordinates and training without realistic tracker noise. Extensive evaluations on both simulated and real-world cooperative datasets show that CooperTrace achieves up to 67% lower minADE@5s and 173% higher MOTA than the state-of-the-art methods. We further evaluate its cooperative gains under emulated sensor degradation, applied to simulated and real-world sensor data, partner delays, and compressed communication. CooperTrace's multi-modal multi-agent fusion maintains stable performance across these settings and degrades gracefully when one modality becomes unavailable, and its features can be compressed from 18 MB to 13.5 KB per partner per frame at a cost of only 1.5 points of detection mAP_BEV. The project page is at https://cisl.ucr.edu/CooperTrace.

## 笔记（人工维护，生成器不碰）

1. 
