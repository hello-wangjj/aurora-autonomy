# StreetWorld: A Photorealistic Closed-Loop Simulator for Benchmarking Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.47804`
- **前沿分**：70.9 ｜ **relevance**：81.3
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-12-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.47804) ｜ [PDF](https://arxiv.org/pdf/2612.47804)

## 摘要

This paper aims to develop a comprehensive and photorealistic street simulator for evaluating end-to-end autonomous driving policies in a closed-loop manner. Existing open-loop and pseudo-simulation benchmarks are insufficient for evaluating the long-term planning and deviation recovery capabilities of autonomous vehicles. While closed-loop benchmarks rely on crafted 3D assets, they typically lack photorealism and real-world complexity. In this paper, we propose StreetWorld, a novel closed-loop street simulator for autonomous driving evaluation designed to achieve photorealism, interactivity, scalability, and modularity. StreetWorld is built on three core components: a Scene Manager for handling diverse assets and configuring scenarios, a closed-loop simulation framework for agent-environment interaction, and a compatible Env Interface. Traffic agents are driven by pluggable policies and traffic models. Another key feature of our simulator is a renderer interface that decouples the scene representation from the simulator core, allowing us to integrate advanced scene representations with an interface file. We open-source the StreetWorld benchmark, which consists of over 1,000 Gaussian-based street assets. The open-loop experiments demonstrate that our simulated environment closely aligns with the real world. We then evaluate 10 end-to-end autonomous driving policies on the StreetWorld benchmark and obtain novel findings valuable to the development of autonomous driving.

## 笔记（人工维护，生成器不碰）

1. 
