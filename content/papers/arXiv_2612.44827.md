# RePairDrive: Contrastive Supervision from Generator Failures for Safer Trajectory Proposals in End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.44827`
- **前沿分**：74.9 ｜ **relevance**：67.5
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-28 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.44827) ｜ [PDF](https://arxiv.org/pdf/2612.44827)

## 摘要

Selection-based planners have become a leading paradigm in end-to-end driving: a Generator produces multiple trajectory proposals, and a Scorer evaluates them to select one for execution. However, as long as unsafe proposals remain in the proposal set, a scoring error can lead the planner to choose an unsafe one. To address this problem, we propose RePairDrive, a contrastive post-training framework that reduces safety violations across the proposal set by training the Generator with corrective supervision tailored to individual unsafe proposals in the set. For a given unsafe proposal, we adjust its speed or path to construct a corrective positive target that resolves the violation. We then construct a hard negative target that retains the violation but lies near the safety boundary. The positive target offers a safe alternative, and its contrast with the hard negative provides explicit supervision for that boundary. During post-training, a contrastive correction loss pulls each Generator prediction that produced an unsafe proposal toward its positive target and away from its hard negative. Applied to DrivoR, RePairDrive reduces unsafe proposals by 41.4% on NAVSIM-v2 navtest and achieves state-of-the-art performance (91.6 EPDMS). In zero-shot closed-loop evaluation, it also sets the state of the art on HUGSIM (39.9 HD-Score) and improves the AlpaSim scene score by 5.1 points over DrivoR.

## 笔记（人工维护，生成器不碰）

1. 
