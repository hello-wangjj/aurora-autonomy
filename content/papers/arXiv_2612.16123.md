# How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.16123`
- **前沿分**：63.0 ｜ **relevance**：48.9
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-10 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.16123) ｜ [PDF](https://arxiv.org/pdf/2612.16123)

## 摘要

In vision-language-action (VLA) models, action chunking is a key technique for improving robotic manipulation capabilities. However, longer action chunks slow the model's response to new information, whereas shorter chunks are more prone to motion discontinuities due to mode switching. Therefore, selecting the optimal chunk length remains a major challenge. Existing methods based on empirically selected chunk lengths constrain the performance and scalability of VLA models across different manipulation tasks during inference. To address this issue, we propose Interaction-Guided Action Chunking (IGAC), an adaptive action chunking strategy. This strategy determines the initial execution horizon based on the degree of disagreement among candidate actions and uses gripper feedback and wrist-view visual observations to drive a hidden semi-Markov model that adaptively adjusts the execution horizon. Results across multiple simulation environments and real robots demonstrate that our method significantly outperforms existing state-of-the-art methods. The source code and pretrained models will be publicly released upon acceptance.

## 笔记（人工维护，生成器不碰）

1. 
