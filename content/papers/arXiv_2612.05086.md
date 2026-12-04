# Seoul World Model 2: Agentic Simulation of a Real City from Ground to Sky

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05086`
- **前沿分**：60.5 ｜ **relevance**：33.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-04 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.05086) ｜ [PDF](https://arxiv.org/pdf/2612.05086)
- **信号**：▲ 75

## 摘要

Simulating a hypothetical scenario in a real city requires more than rendering it: one must determine what the scenario implies at that location, and where and from what height to observe it. A flood spreading across a district is best seen from above; a tree falling onto a street, from the ground. A recent real-city world model, Seoul World Model (SWM1), renders long-range videos across Seoul from retrieved street-view images, but it leaves these decisions to user-specified text prompts and camera paths, and it observes the city only from street level. To mitigate these limitations, we present Seoul World Model 2 (SWM2), an agentic world simulator that makes these decisions from a natural-language query and observes the city from street level to aerial views. Its agentic workflow derives scenario constraints from terrain, building, and other geospatial records, and plans a camera route at the altitude the scenario calls for. It then edits the retrieved references into a simulation draft that shows the scenario's extent and progression while preserving the surrounding cityscape, and the world model synthesizes the dynamics between these states. To observe the city from above, we synthesize flight videos from sparse aerial panoramas. The world model is trained jointly on aerial and street-level videos, with camera motion normalized to a shared scale so that the same camera control applies at both altitudes. SWM2 reduces street-level FVD by 27.3% and aerial camera error by 65.9% relative to SWM1. It also achieves the best simulation performance among the evaluated video world models and video editing models.

## 笔记（人工维护，生成器不碰）

1. 
