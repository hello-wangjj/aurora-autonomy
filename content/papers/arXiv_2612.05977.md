# Beyond Joint Generation: Learning Visual--Action Consistency in World Action Models for Cross-Embodiment Navigation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05977`
- **前沿分**：70.4 ｜ **relevance**：36.1
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-03 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.05977) ｜ [PDF](https://arxiv.org/pdf/2612.05977)

## 摘要

World action models (WAMs) jointly generate future observations and actions, yet individually plausible outputs may not describe the same physical transition. Existing consistency objectives mainly compare predicted transitions with externally specified or executed actions, leaving mismatches within freely generated visual--action pairs without a direct training objective. We call this the Visual--Action Consistency Gap (VACG) and introduce NaviX-WAM, a navigation WAM that learns within-sample consistency during pre-training and reinforcement-learning post-training. NaviX-WAM represents visual observations and waypoint actions as an interleaved latent sequence in a single diffusion backbone. After bootstrapping locomotion priors from pseudo-trajectories recovered from egocentric videos, Transition-Consistent Anchor Conditioning (TCAC) randomly reveals sparse visual and action anchors and requires the model to complete the remaining sequence under a shared physical transition. Visual--Action Intra-Sample Trajectory Alignment (VISTA) recovers ego-motion from freely generated videos and aligns it with the jointly generated action trajectory, while task-specific rewards preserve navigation performance. The same text-conditioned architecture is separately adapted to ground robots, UAVs, and autonomous vehicles. Across CityWalker, OpenFly, and nuScenes, NaviX-WAM achieves leading or competitive performance, including a $9.3^\circ$ scenario-mean MAOE on CityWalker. On OpenFly test-unseen, it improves success rate from $26.2\%$ to $64.3\%$ and SPL from $18.0\%$ to $52.4\%$ over the benchmark baseline. Ablations in factual and counterfactual settings show that the full model yields the lowest trajectory error, the highest directional agreement, and the strongest response to action interventions, confirming that the gains arise from reducing VACG rather than improving either modality in isolation.

## 笔记（人工维护，生成器不碰）

1. 
