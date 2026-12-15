# MARCS: Multi-Agent Reasoning for CARLA Simulations of Autonomous Driving from the Waymo Open Motion Dataset

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22690`
- **前沿分**：78.0 ｜ **relevance**：68.4
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-14 ｜ **来源**：arxiv（多源：arxiv、papers_cool、alphaxiv）
- **链接**：[摘要](https://arxiv.org/abs/2612.22690) ｜ [PDF](https://arxiv.org/pdf/2612.22690)

## 摘要

Testing autonomous driving systems in simulation depends on scenarios that reflect real traffic. But writing such scenarios by hand is slow and covers only a narrow range of situations. Here, we present an end-to-end pipeline that uses Multi-Agent Reasoning for CARLA Simulations (MARCS) from the Waymo Open Motion Dataset. This pipeline converts annotated real driving scenes into Scenic programs for CARLA. We use the WOMD-Reasoning dataset that describes each scene in natural language as questions and answers. We design four LLM agents, built on GPT 6 Luna, that specify the key elements of the CARLA simulation: an environment agent, an ego vehicle agent, a surrounding vehicle agent and an interaction agent. Each agent works through a fixed YAML template, and our design ensures that the agents perform their required actions on the YAML step by step. A rule-based step then converts the completed YAML into a simulator-ready specification, and a fifth agent writes a Scenic program from this specification by calling a library of verified driving behaviors. We show the application of our pipeline in running successful CARLA simulations for several real driving scenarios in the WOMD-Reasoning dataset. We evaluate our pipeline on 46 four-way junction cases that include complex ego maneuvers such as turning left, turning right and yielding to surrounding vehicles. In 25 of the 26 cases that required a vehicle to yield, the simulation showed the correct yielding behavior. We compare the performance of MARCS with baseline one-shot and few-shot pipelines using frontier LLM models. We find that our pipeline outperforms the baseline Scenic code generation which fails to simulate several simple scenarios. This demonstrates the utility of our multi-agent pipeline in generating verified and reliable 3D simulations of real autonomous driving scenarios.

## 笔记（人工维护，生成器不碰）

1. 
