# Runtime Test Adequacy for ML-Enabled Systems in Test-Based Behavior Vector Spaces

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34104`
- **前沿分**：60.2 ｜ **relevance**：48.1
- **主题**：数据集 / 仿真 / 评测
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34104) ｜ [PDF](https://arxiv.org/pdf/2612.34104)

## 摘要

Machine learning(ML)-enabled systems such as autonomous driving systems(ADSs) are tested largely in simulation, but no test suite covers every situation, so in operation the system meets situations that its tests never reached. A safety case must trace its evidence, so operation needs runtime test adequacy, the adequacy of the test suite for the situation the system is in. Existing coverage criteria measure the whole suite, or they measure the current input against training data or prior inputs, so none tells how the tests near the current situation ended. We build a test-based behavior vector space from hidden states(HBVS), whose points are the states that the suite executed with their test outcomes, and judge each operational window as untested, tested-passing, tested-mixed, or tested-failing. On the InterFuser ADS in CARLA, windows judged tested-passing failed at 0.24% against a base rate of 5.34%, and lane departures were mostly judged untested. Interaction failures stayed tested-mixed, and 27 of the 39 tested ones ran with a perception value wrong for the ego. We plan a space that separates failures by combining the hidden state with information absent from it, and tests that target untested and tested-mixed situations.

## 笔记（人工维护，生成器不碰）

1. 
