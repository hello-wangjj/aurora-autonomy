# LoopVLN: A Dual-Brain Harness Coupling Reasoning and VLA Execution Loops for Agentic Vision-and-Language Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.08956`
- **前沿分**：62.9 ｜ **relevance**：48.9
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-05 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.08956) ｜ [PDF](https://arxiv.org/pdf/2612.08956)

## 摘要

Recent agentic vision-and-language navigation (VLN) methods improve the flexibility of conventional VLN by invoking general-purpose foundation models to interpret observations, select actions, and revise routes. However, relying on the same high-level reasoner for primitive-action control requires frequent, expensive model invocations even for routine local movements. Even when a local subgoal such as passing through a doorway remains fixed, physical execution requires continuous visual adjustments, creating a severe bottleneck in inference latency and computational cost. To bridge this gap, we introduce LoopVLN, a dual-brain agentic VLN harness that couples an outer high-level reasoning loop with an inner vision-language-action (VLA) execution loop. In the inner loop, once delegated a local subgoal, a compact VLA policy autonomously predicts short action chunks from ongoing observations to adapt movements in a closed loop. For robustness to deviations, we train it on subgoal segments augmented with perturbed rollouts, expert-relabeled policy states, and explicit completion supervision. To close the outer loop, our harness monitors step-level execution and returns an execution report upon local completion, interruption, or budget exhaustion for route-level replanning and backtracking. On OpenNav-100, LoopVLN achieves a 77.7% success rate (SR), outperforming our strongest baseline by 6.0 percentage points while reducing high-level VLM calls by 69.2% (3.2x) and median episode time by 8.9x. It further achieves a state-of-the-art 74.3% SR on full R2R-CE val-unseen and 72.1% zero-shot SR on RxR-CE. On a Unitree G1 humanoid, it completes all 30 trials across three real-world scenes without real-world fine-tuning. Project Page: https://yangning-k.github.io/LoopVLN/

## 笔记（人工维护，生成器不碰）

1. 
