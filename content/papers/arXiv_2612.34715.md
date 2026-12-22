# Do World Models Help Vision Language Models Anticipate Driving Risks

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34715`
- **前沿分**：71.1 ｜ **relevance**：36.3
- **主题**：端到端 / VLA 自动驾驶、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34715) ｜ [PDF](https://arxiv.org/pdf/2612.34715)

## 摘要

Anticipating hazards gives autonomous vehicles time to respond and requires both semantic scene understanding and prediction of how interactions may evolve. Vision-language models (VLMs) offer semantic reasoning, while world models (WMs) learn to predict future observations or representations. We investigate whether combining these capabilities improves driving safety assessment and which predictive representations are most useful. Our study covers a broad range of WMs, including generative, like Cosmos Predict and Vista, and representation-predictive models, such as VJEPA-2. In our experiments, where we predict whether a safety critical scenario will occur or not using only pre-event observations on the Nexar dashcam dataset, we show that predictive features contributed by WMs improve safety assessment across all evaluated WM-VLM pairings. This benefit also transfers beyond the training dataset to unseen datasets. Our exploration of the design space to combine VLMs and WMs revealed that a simple latent-token concatenation achieves performance comparable to image-space conditioning and supports natural-language safety explanations. WM features improve F1 by 5.2-24.3 percentage points over matched VLM-only baselines across all nine WM-VLM pairings. Cosmos Predict + Qwen3-2B improves F1 over Qwen3-2B alone by up to 15.1 percentage points across three unseen datasets without target-dataset fine-tuning. These findings highlight the value of combining semantic reasoning and learned prediction for anticipatory driving safety.

## 笔记（人工维护，生成器不碰）

1. 
