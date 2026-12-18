# Leaping Beyond the Teacher via Reinforced On-Policy Distillation for Robotic Manipulation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.26675`
- **前沿分**：62.4 ｜ **relevance**：78.7
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-16 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.26675) ｜ [PDF](https://arxiv.org/pdf/2612.26675)

## 摘要

In vision-language-action (VLA) post-training, reinforcement learning (RL) with sparse rewards can penalize valid intermediate actions in failed trajectories, slowing early convergence. On-policy distillation (OPD) provides dense teacher guidance but does not directly optimize task success and can constrain later improvements. We propose Reinforced On-Policy Distillation (ReOPD), which dynamically shifts priority from teacher guidance to environmental feedback and retains secondary credits only when they favor the same policy update direction as the leading signal. This supports rapid initial learning by the student policy and continued exploration to surpass the teacher. ReOPD supports both parallel discrete and flow-matching continuous action generation, instantiated as ReOPD-OFT and ReOPD-Flow. We further introduce HIL-ReOPD, which incorporates human-corrected trajectory segments alongside autonomous rollouts for efficient real-world robot learning. On LIBERO and RoboTwin 2.0 benchmarks, both instantiations converge rapidly and outperform RL-only training, with the resulting 1B student policies ultimately surpassing their corresponding 4B teachers in task performance. Across four real-world tasks on two robot embodiments, HIL-ReOPD improves task success and generalization over supervised fine-tuning and RL baselines, while the trained student policies achieve a 2.1x inference speedup over their teachers. Project page: https://zzzyzh.github.io/reopd.github.io/

## 笔记（人工维护，生成器不碰）

1. 
