# Retrospection, Inspection and Prospection: Holistic Temporal Modeling for Vision-and-Language Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.13021`
- **前沿分**：62.5 ｜ **relevance**：33.8
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-08 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.13021) ｜ [PDF](https://arxiv.org/pdf/2612.13021)

## 摘要

Large vision-language models (VLMs) have shown promising capabilities in scene understanding, enhancing the explainability of driving behaviors and interactivity with users. Existing methods primarily fine-tune general-purpose VLMs on multi-view images and driving-related text, or integrate them with end-to-end (E2E) driving systems. However, these approaches often lack effective cross-view interaction, task-specific adaptation, and structured spatial and motion priors required for complex driving scenarios. To address these limitations, we propose a novel vision-language framework tailored for autonomous driving, called TriPNav. Our framework emulates modern E2E driving paradigms by incorporating holistic scene understanding and a task-specialized structure into VLMs. Specifically, we introduce a Preliminary Interaction (PI) encoder to capture cross-view scene relationships through alternating attention, and Parallel LoRA (P-LoRA) to enable specialized reasoning across perception, prediction, and planning tasks. Furthermore, we integrate intermediate features from a pretrained E2E driving model, enriched with numerical and textual prompts, to enhance spatial awareness and motion understanding. Extensive experiments on DriveLM demonstrate that TriPNav consistently improves three representative VLM backbones, achieving absolute Final Score gains of 1.57, 1.58, and 1.72 points, respectively. On nuScenes-QA, TriPNav achieves 51.8% overall accuracy, outperforming the strongest compared baseline by 1.3 percentage points.

## 笔记（人工维护，生成器不碰）

1. 
