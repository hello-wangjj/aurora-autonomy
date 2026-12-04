# UnloadBench: A Closed-Loop, Ground-Truth-Free Benchmark for Robotic Truck Unloading and Depalletizing

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.02100`
- **前沿分**：68.1 ｜ **relevance**：65.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-01 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.02100) ｜ [PDF](https://arxiv.org/pdf/2612.02100)

## 摘要

Robotic truck unloading and depalletizing lack a common benchmark: perception is scored on photo datasets, and manufacturers report pick rates on private sites. We introduce UnloadBench, to our knowledge the first benchmark in which complete systems for these tasks, from perception to motion, unload mixed loads in closed loop. A system drives a replaceable robot through frozen physics scenes using sensor streams, proprioception and the shipment manifest, without ground truth. Only simulator-verified outcomes enter the score. A benchmark-side ledger counts delivered, disturbed and damaged items and checks the system's own claims. An episode is void if the robot or its load penetrates the carrier, the conveyor or the robot itself by more than 5 mm or if the robot would tip over; a carton it presses in by more than 5 mm or beyond 2.5 kN counts as damaged. The 1,000 test scenes cover containers, trailers, box trucks and pallets in four difficulty tiers. Their loads are generated from site photos and delivery records of a commercial unloader's deployments, rendered photorealistically, and compared with 1,125 of its reviewed picks and 704 picks by human workers. We evaluate a privileged oracle, a perception-only reference stack, a vision-language-model (VLM) picker, two end-to-end policies ($π_{0.5}$ and ACT) and our dual world model, which ranks candidate picks by their predicted outcomes and effects on the rest of the load. Under the same pick executor the oracle reaches an UnloadBench Score (UBS) of 68 on trucks and 89 on pallets; the perception-based systems fall far behind on trucks, where the wall hides the load (ours 39, the reference stack 3), and less on pallets seen from above (74 and 50), and the end-to-end policies deliver almost nothing. Scores of single picks compress these gaps, which the whole job reveals.

## 笔记（人工维护，生成器不碰）

1. 
