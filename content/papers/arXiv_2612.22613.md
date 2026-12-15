# DriveRSI: Recursive Self-Improvement of World Action Models for End-to-end Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22613`
- **前沿分**：77.9 ｜ **relevance**：68.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-14 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.22613) ｜ [PDF](https://arxiv.org/pdf/2612.22613)

## 摘要

World action models (WAMs) generate ego trajectories together with future scene dynamics, enabling them to anticipate the consequences of driving decisions. However, existing WAMs do not use their imagination for self-improvement: it serves only action generation, and post-training in driving relies on external rewards derived from hand-designed rules or separate simulators. Inspired by recursive self-improvement (RSI) in LLM-based agents, we present DriveRSI, an RSI framework built around a single WAM with a mixture-of-transformers (MoT) architecture. The WAM uses role-specific transformer weights and a joint attention for three roles: a policy that proposes candidate trajectories, a simulator that imagines the future associated with each trajectory, and an evaluator that assesses each candidate together with its imagined future. DriveRSI improves itself iteratively through a failure-set-driven two-step process: Failure Mining and Joint Post-Training. Specifically, it first probes the model on the training scenes and collects those on which it still fails, and then post-trains the policy on these scenes with Group Relative Policy Optimization (GRPO), while the evaluator is trained jointly with the policy on the same candidates and corresponding imagined futures. Each round re-selects the failure sets, increases the exploration strength and refines the evaluator, so that the model also improves its own improvement process. With a single trajectory and no video generation at inference time, DriveRSI achieves state-of-the-art (SOTA) results on four benchmarks: NAVSIM navtest with 92.1 PDMS (v1) and 91.8 EPDMS (v2), navhard with 40.1 two-stage EPDMS, and HUGSIM with a zero-shot closed-loop HD-Score of 45.1.

## 笔记（人工维护，生成器不碰）

1. 
