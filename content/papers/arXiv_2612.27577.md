# FlowGuide: Future Motion-Aware Attention with Hazard Anticipation for Monocular End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.27577`
- **前沿分**：77.8 ｜ **relevance**：68.3
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-16 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.27577) ｜ [PDF](https://arxiv.org/pdf/2612.27577)

## 摘要

Despite rapid progress in end-to-end autonomous driving, two questions often remain open for learned driving policies that map camera images directly to actions: what they attend to, and whether they anticipate the motion of other road users. We present FlowGuide, to the best of our knowledge the first monocular end-to-end driving model to guide attention and anticipate hazards with predicted future optical flow, without LiDAR, multi-camera setups or language models. Unlike prior methods that consume observed flow as an input or auxiliary task, FlowGuide forecasts multi-scale future flow and trains its spatial attention towards where motion is about to change. From the same flow prediction it derives a hazard signal, which an inference-time arbitration mechanism uses to trigger early braking. In closed-loop CARLA evaluation on the LAV routes, FlowGuide raises the driving score of its backbone by 28% and the infraction score by 24%, with 57% fewer collisions with moving actors and 63% fewer with cyclists. It shows the smallest deviation from its expert's driving performance among the compared imitation agents. With the same settings, it also outperforms the baseline on Longest6 by 24% in driving score. Ablations attribute the gain to anticipation rather than to the flow as an extra signal. Feeding the observed flows to the backbone as input degrades driving, and supervising the flow head on observed instead of future frames removes the gain. Attention guided by the predicted future flow is grounded, covering 4x more of the traffic actors than the baseline's attention and attending, 2 s in advance, to the actor that triggers the expert's braking. Code will be made publicly available.

## 笔记（人工维护，生成器不碰）

1. 
