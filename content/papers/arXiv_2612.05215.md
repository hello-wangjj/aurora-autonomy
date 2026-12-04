# GaussPilot: Querying Gaussian Futures for End-to-End Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05215`
- **前沿分**：73.6 ｜ **relevance**：82.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-03 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.05215) ｜ [PDF](https://arxiv.org/pdf/2612.05215)

## 摘要

Recent work has explored accurate future prediction to improve end-to-end autonomous driving by anticipating scene evolution and potential risks. However, perfect future prediction is neither realistic nor necessary for effective planning. Instead, an effective planner should remain robust to inevitable prediction errors. To address this challenge, we propose GaussPilot, a Gaussian-based planning framework that leverages imperfect future predictions through three key components: (i) a Gaussian Scene Forecaster predicts future spatial attributes and latent features, providing structured future information without requiring explicit scene reconstruction; (ii) a Predictive Trajectory Generator generates candidate trajectories by leveraging both observed and predicted Gaussian representations, enabling planning to anticipate future scene evolution; and (iii) a Latent Simulator Proxy evaluates these trajectories through spatiotemporal Gaussian attention, learns planning utility from simulator supervision, and guides trajectory generation through differentiable optimization. By querying Gaussian features, GaussPilot enables future-aware planning without requiring accurate future scene reconstruction. Our experiments show that GaussPilot achieves top-ranking performance on both open-loop (NAVSIM v1 and v2) and closed-loop (NavSafe-$\infty$) benchmarks, while demonstrating robust planning under increasingly severe future prediction errors.

## 笔记（人工维护，生成器不碰）

1. 
