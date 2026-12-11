# VAGA: Towards Scalable Subtask Supervision for Robot Foundation Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.13611`
- **前沿分**：67.1 ｜ **relevance**：80.1
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-11 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.13611) ｜ [PDF](https://arxiv.org/pdf/2612.13611)
- **信号**：▲ 1

## 摘要

Recent robot foundation models use high-level policies to decompose complex tasks into executable subtasks, reducing the reasoning burden on low-level vision-language-action (VLA) policies. However, most existing robot datasets provide only episode-level instructions, lacking the temporally aligned subtask annotations needed to supervise high-level planning and subtask-conditioned action generation. Existing approaches based on vision-language models (VLMs) can overlook key events in robot videos, limiting the accuracy of subtask annotations. To address this issue, we propose Visual Action-Grounded subtask Annotation (VAGA). Our key insight is that visual observations around changes in the motion patterns of individual robot body parts provide key evidence of task progress. VAGA detects visual signal changes to localize action event boundaries, then uses visual evidence from boundary frames to guide a VLM in aggregating action events into subtasks. Experiments on our human-annotated VAGA-Bench and downstream robot learning tasks demonstrate improved temporal annotation quality and effective supervision for high-level policies, VLA models, and world models. The project page of this work is available at https://hu-zijing.github.io/VAGA/

## 笔记（人工维护，生成器不碰）

1. 
