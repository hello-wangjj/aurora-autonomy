# Interpreting Driving World Models with Spatial Block-Sparse Features

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41523`
- **前沿分**：69.4 ｜ **relevance**：80.8
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.41523) ｜ [PDF](https://arxiv.org/pdf/2611.41523)

## 摘要

Driving world models (DWMs) unify scene prediction and action generation, but their internal representations remain opaque. Dictionary-based mechanistic interpretability (MI), including Sparse Autoencoders (SAEs), can disentangle language-model activations into interpretable concepts. However, visual driving scenes lack standardised object and relational descriptions that can be linked consistently to dictionary units. We introduce Ego-centric Attributed Road Scene Graph (EARS-Graph), a traceable scene graph representation that grounds dictionary units in spatial entities and quantifies relational fidelity. Extracting spatially coherent concepts remains challenging: Block-Sparse Featurisers (BSFs) group correlated directions into multi-dimensional blocks, but reconstruct tokens independently without coupling object representations across neighbouring tokens. We therefore propose Spatial Block-Sparse Featurisers (spatialBSF), which pairs spatial decoding across neighbouring tokens with residual refinement, updating block selection and coefficients from reconstruction error. We evaluate spatialBSF on NAVSIM across three frozen DWMs: DriveWAM, SimWAM, and DriveLaW. We also contribute multi-layer activation datasets and trained SAE and BSF checkpoints, paired with EARS-Graph semantic references and evaluation code, to support future research on mechanistic interpretability of DWMs. Our eleven-task EARS benchmark evaluates dictionary-unit localisation and the accessibility of relations and object states. spatialBSF achieves the highest mean activation reconstruction fidelity, while EARS rankings vary by dataset and readout. Finally, interventions on spatialBSF blocks shortlisted using EARS-Graph prevent simulated at-fault collisions in two selected SimWAM fitting scenes.

## 笔记（人工维护，生成器不碰）

1. 
