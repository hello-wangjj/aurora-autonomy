# SkipDreaming: Renderless Closed-Loop Training for End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.29704`
- **前沿分**：77.1 ｜ **relevance**：83.1
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、感知与多传感器融合
- **发布**：2026-12-17 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.29704) ｜ [PDF](https://arxiv.org/pdf/2612.29704)

## 摘要

End-to-end (E2E) autonomous driving models map raw sensor observations directly to actions, reducing reliance on hand-designed interfaces between perception, prediction, and planning. Scaling their training in closed-loop (CL) simulation requires synthesizing these observations through video world models or neural rendering and re-encoding sensor information at every step, incurring in substantial computational costs, limiting training scale. We introduce SkipDreaming, a renderless CL simulation approach that skips pixel-level rendering with direct synthesis of the driving model's perceptual latents. We first train a perceptual encoder on open-loop data, then learn a state-conditioned feature model that predicts its latent representations from simulator states $s$. In a high-throughput vectorized physics simulator, we train a privileged state-based teacher policy $π_{\mathrm{exp}}$ with reinforcement learning (RL) for over 15 billion agent steps. We then distill this teacher into the E2E model's trajectory head $f_T$ with closed-loop DAgger: the student drives in the simulator, the feature model supplies its perceptual features $φ'$, and the teacher provides target trajectories at the states the student visits. No image is rendered or encoded during training. On the NAVSIM v2 benchmark, SkipDreaming improves EPDMS from 48.3 to 52.3 for DrivoR and from 47.4 to 50.8 for DrivoR-BEV. On HUGSIM, it achieves a planned HD-Score of 0.395 and the highest realized HD-Score (0.426).

## 笔记（人工维护，生成器不碰）

1. 
