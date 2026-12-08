# KPE-AC: Kinetic Path Energy for Adaptive Chunking in Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10401`
- **前沿分**：60.7 ｜ **relevance**：48.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-07 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.10401) ｜ [PDF](https://arxiv.org/pdf/2612.10401)

## 摘要

Action chunking enables a vision-language-action (VLA) policy to predict multiple future actions in a single inference, improving efficiency while maintaining temporal coherence. A main challenge is selecting the execution horizon---that is, how many actions from the generated chunk to execute before querying the policy again. Short horizons allow frequent observation updates and more precise control but require more computation, whereas long horizons reduce inference frequency but delay responses to changes in the environment. Recent works have proposed adaptive execution-horizon selection methods, but this problem is still underexplored. In this work, we look inside the generation process of a single action chunk to guide adaptive action chunking. Inspired by Kinetic Path Energy analysis in image generation, we introduce Kinetic Path Energy-guided Adaptive Chunking (KPE-AC). We adapt KPE to action generation by measuring deviations from constant-velocity transport, yielding correction KPE. We analyze how this energy reflects uncertainty in future actions and leverage it to determine how many actions to execute. Beyond looking inside a single action chunk, we assess Cross-Chunk Consistency (CCC) by comparing actions predicted for the same future time steps in the previous and current action chunks. CCC adjusts the execution horizon while leaving the predicted actions unchanged. Experiments in simulation and real-world manipulation demonstrate the effectiveness of KPE-AC across multiple flow-based VLA backbones. See https://crkdljh.github.io/KPE-AC/ for videos and source code.

## 笔记（人工维护，生成器不碰）

1. 
