# Driving Through Wildfire Smoke: Closed-Loop Benchmarking and Failure Diagnosis of Vision-Language-Action Models for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.49912`
- **前沿分**：69.5 ｜ **relevance**：80.8
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-31 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.49912) ｜ [PDF](https://arxiv.org/pdf/2612.49912)

## 摘要

Real-world driving data in wildfire smoke are scarce, and testing in these conditions puts drivers at risk. We introduce a closed-loop benchmark in NVIDIA Isaac Sim that pairs clear air with simulated smoke across 18 driving scenarios. These include sharp curves, stalled vehicles, oncoming traffic, and pedestrians. We also generate paired videos with Cosmos-Transfer 2.5. We evaluate seven open driving models and openpilot. Six of the eight systems have a lower Driving Score under smoke, but several failures occur even in clear air. For example, ReCogDrive comes to a near stop without a collision in all 54 clear runs, illustrating how collision counts can conceal premature stalling. To test whether lane information in frozen model representations can improve predicted trajectories, we introduce Lane-Probe Pull (LPP). LPP estimates lateral offset and heading error from hidden states and uses them to correct trajectory curvature. Across 17 scenarios, LPP reduces mean lateral drift for Alpamayo 1.5 by 85.7% in clear air and 83.5% under smoke. For Alpamayo 2 Edge under smoke, drift falls by 62.5%, yet runs with collisions increase from 8 to 24 out of 51. Better lane centering can therefore coincide with more collisions. Code, simulation environments, and a four-camera dataset of 80 driving scenes in clear air and simulated smoke are available at https://github.com/Mi3-Lab/driving-through-weather.

## 笔记（人工维护，生成器不碰）

1. 
