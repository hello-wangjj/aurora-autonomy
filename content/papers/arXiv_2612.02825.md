# You Better Be Sure: Evaluating Corrective Input Text on Driving-Based VLA Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.02825`
- **前沿分**：64.5 ｜ **relevance**：64.3
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-01 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.02825) ｜ [PDF](https://arxiv.org/pdf/2612.02825)

## 摘要

Driving Vision-Language-Action (VLA) models predict trajectories or actions from visuals and navigation instructions. However, users may state wrong commands and correct them. We study whether driving VLAs discard superseded commands or exhibit residual trajectory shifts toward withdrawn maneuvers. Using fixed-observation open-loop protocols, we evaluate Alpamayo1.5, Alpamayo2, AutoVLA, and LMDrive on 200 turn-approaching scenes across 23 navigation-text conditions covering directional repairs, timing and distance corrections, and wording controls. First, explicit corrections fail to eliminate motion toward withdrawn turns: predicted motion toward withdrawn directions rises above clean-instruction baselines across Alpamayo1.5, Alpamayo2, and AutoVLA, and significantly exceeds no-text controls in Alpamayo1.5 and AutoVLA. Second, corrective wording frequently erases the benefit of language guidance altogether. Third, low perturbation sensitivity can mask weak instruction following rather than genuine repair resolution. These findings motivate accounting for speech self-repair when designing and testing language-guided driving systems so withdrawn commands no longer influence planned maneuvers.

## 笔记（人工维护，生成器不碰）

1. 
