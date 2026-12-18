# DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.29037`
- **前沿分**：69.0 ｜ **relevance**：50.7
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-18 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.29037) ｜ [PDF](https://arxiv.org/pdf/2612.29037)
- **信号**：▲ 14

## 摘要

Flow-matching action experts in world action models (WAMs) and vision-language-action models (VLAs) typically generate action chunks through iterative denoising. Can direct prediction reduce computation while preserving control performance? We introduce DirectAct, a deterministic approach that preserves the architecture of both the conditioning backbone and the action expert. We set the projected action content embeddings to zero and directly supervise the full action chunk using robot demonstrations. DirectAct requires a single forward pass, with no noise sampling, velocity integration, or teacher distillation. We compare action generation methods in two Mixture-of-Transformers (MoT) models, Fast-WAM and a π-style VLA based on π_{0.5}. We match training data and budgets within each setting and retain the video prediction objective in Fast-WAM. On Fast-WAM/RoboTwin, both one-step integration of conventional flow matching and MeanFlow trail the ten-step baseline by over 12 percentage points in mean success rate, whereas DirectAct falls short by less than 0.25 points. On π-style VLA/LIBERO, DirectAct trails the best method by just 0.5 percentage points. With Fast-WAM, DirectAct and ten-step flow matching achieve similar mean success rates across four real-world Franka tasks. On RoboTwin, DirectAct also reaches high closed-loop success rates earlier in training than the ten-step baseline. In controlled multi-route tests, DirectAct achieves comparable or higher closed-loop success than ten-step flow matching when each scene has one demonstrated route. Relative to ten-step flow matching, DirectAct speeds up the action expert by 7.74 to 9.47times and the full policy by 1.19 to 1.98times at a similar cost per training update. In both architectures, direct prediction combines strong control performance with efficient learning and inference without iterative denoising.

## 笔记（人工维护，生成器不碰）

1. 
