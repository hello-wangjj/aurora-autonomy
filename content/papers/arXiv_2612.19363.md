# Weight-Space Programming for Autonomous Driving: From Benchmarks to a Real Car

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.19363`
- **前沿分**：68.9 ｜ **relevance**：65.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-11 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.19363) ｜ [PDF](https://arxiv.org/pdf/2612.19363)

## 摘要

When a neural network fails in a specific situation, the usual remedy is to collect more data of that situation and to retrain the network. Weight-space programming (WSP) offers an alternative. A large language model (LLM) agent reads the weights of the trained network, works out what individual parts of the network do, and then edits a few weights directly, without gradient descent. In this paper, we apply WSP to neural networks in the context of autonomous driving, in open and closed loop. We study UniAD, because it is one of the most widely used end-to-end planners, and Qwen-Drive, because vision-language driving is a promising new direction in the autonomous driving community. On the nuScenes benchmark, WSP lowers UniAD's open-loop planning error by 9%, but this improvement does not carry over to closed-loop driving in the HUGSIM simulator. When the agent instead edits UniAD directly in closed loop in HUGSIM, driving also improves on held-out scenarios, which show other streets but the same types of traffic. We then ask a harder question: do edits also transfer to traffic conditions that the agent has never seen? To this end, an agent tunes UniAD in only one of HUGSIM's four traffic types (easy, medium, hard and extreme), and we test the result in the other three. We find that gains transfer to a similar traffic type, but not to dissimilar ones. Lastly, we apply WSP to Qwen-Drive on a real 1:6 model car. In a replay of recorded drives, the edits make the car start from standstill in 92% of the frames instead of 17%, and stay behind the stop line at a red light in 81% instead of 79%. We also test the edited network in closed loop on the car itself.

## 笔记（人工维护，生成器不碰）

1. 
