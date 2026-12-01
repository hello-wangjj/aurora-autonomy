# VLA$^3$: Towards Native Spatial Super-Sensing in Vision Language Action Model

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.40705`
- **前沿分**：68.5 ｜ **relevance**：50.6
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2611.40705) ｜ [PDF](https://arxiv.org/pdf/2611.40705)

## 摘要

Built upon remarkable advances in large language models (LLM) and vision-language models (VLM), vision-language-action (VLA) models have emerged as a central research paradigm, inheriting extensive visual-language knowledge to enhance robotic generalization. However, their reliance on pure 2D data inherently constrains spatial reasoning for the 3D physical world, leading to insufficient spatial understanding that hinders dexterous fine-grained manipulation in complex environments. Existing solutions (using raw 3D data, auxiliary geometric models, or text-based 3D reasoning data) remain constrained by data scarcity, architectural and feature misalignment, or limited transfer to real-world interaction. In this work, we present VLA$^3$, a minimally invasive VLA model that achieves native spatial supersensing. Departing from intricate architectural engineering with dedicated designs, we unlock the inherent geometric potential of a standard mixture-of-transformer VLA backbone via lightweight extensions: an understanding expert for unified multimodal perception and geometric reasoning, and an action expert for continuous robot manipulation. The model is jointly optimized under a unified single-stage multi-task paradigm with three complementary objectives: multimodal semantic understanding, metric-space dense geometric reconstruction, and continuous robotic action generation. Comprehensive experiments across three core dimensions validate the effectiveness of VLA$^3$: it obtains competitive dense reconstruction results compared to specialized geometric models, and delivers notable improvements in real-robot manipulation success rates over VLA baselines, while retaining strong general multimodal reasoning capabilities.

## 笔记（人工维护，生成器不碰）

1. 
