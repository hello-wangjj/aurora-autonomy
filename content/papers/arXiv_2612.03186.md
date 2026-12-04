# Language-Guided Vision-Token Selection for Communication-Efficient Split Inference of Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03186`
- **前沿分**：61.6 ｜ **relevance**：48.5
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-02 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.03186) ｜ [PDF](https://arxiv.org/pdf/2612.03186)

## 摘要

Vision-Language-Action (VLA) models are too large to run continuously on a mobile robot, which makes split inference attractive: the robot keeps the vision encoder and offloads the large language model (LLM) and action head to an edge server. In this split, the vision tokens produced on the robot must be transmitted at every inference, and this traffic hinders split inference. This paper addresses this problem by selecting, before transmission, only the vision tokens relevant to the language instruction the robot already holds, without additional training of the policy. The instruction names the object to manipulate and the target location, so the vision tokens needed for action generation are mainly those of the corresponding regions. We therefore propose a relevance score defined as the cosine similarity between each vision token and the language tokens in the query/key projection space of the first LLM layer, where the LLM relates the instruction to the vision tokens. To reduce the computational overhead of this scoring, only the first-layer head whose scores correlate most strongly with the language-to-vision attention is used, which reduces the robot-side projection cost to that of a single head. On the four LIBERO suites with OpenVLA-OFT, the method retains an average success rate of 79.9\% at 90\% token removal, where random selection succeeds in at most 0.4\% of the episodes. Combined with per-token PCA compression, it reduces the feature payload on LIBERO-Object by more than two orders of magnitude while keeping the success rate close to that without reduction.

## 笔记（人工维护，生成器不碰）

1. 
