# Chronicle: A Unified Data, Post-Training, and Evaluation Framework for Real-Time Dual-Brain Voice Agents

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.41890`
- **前沿分**：64.3 ｜ **relevance**：64.3
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-29 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.41890) ｜ [PDF](https://arxiv.org/pdf/2612.41890)
- **信号**：▲ 7

## 摘要

We introduce Chronicle and WavAgentBench, a unified data synthesis, post-training, and evaluation framework for voice agents that coordinate a real-time full-duplex front-brain with an asynchronous generalist back-brain. WavAgentBench comprises 1,007 live sandbox instances (749 single-turn snapshots and 258 end-to-end tasks) across code and generalist domains; through a harness-agnostic design, it enables decoupled evaluation of standalone front-brains, single-harness cross-model generalization, and full system performance across direct chat, local tool use, and asynchronous delegation. For data construction, we build a live-execution closed-loop collection pipeline that decouples offline user behavior specifications encoding task constraints, knowledge boundaries, and dependency-gated nodes from an online agentic user simulator equipped with read-only environment perception, asynchronous timing decisions, and first-person appraisal to generate real-time spoken instructions in live sandboxes, while further exploring a node-free simulated back-brain for low-resource training. We also explore a multi-stage post-training pipeline spanning mixed SFT and online RL, combining Predicate Graph process rewards with Sibling Branching counterfactual replay to address sparse terminal credit assignment, node-criticality differentiation, and fatal delegation error attribution across heterogeneous harnesses. Post-trained models substantially outperform their base models and match frontier closed-source realtime voice models on WavAgentBench while preserving foundational spoken and full-duplex capabilities. Finally, we conduct systematic attribution analyses over trajectory synthesis paradigms, role pools, SFT data composition, harness protocols, and RL mechanisms, and open-source the complete framework, benchmark, data, and model weights.

## 笔记（人工维护，生成器不碰）

1. 
