# HATSUNE: Human-Reset-Aware Temporally Local Residual Policy for Online VLA Adaptation

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.34118`
- **前沿分**：64.6 ｜ **relevance**：64.4
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.34118) ｜ [PDF](https://arxiv.org/pdf/2612.34118)

## 摘要

Vision-language-action (VLA) models provide a promising foundation for generalist robotic manipulation, yet their adaptation through online reinforcement learning remains costly in robot interactions and human resets. Existing approaches typically optimize policies at the episode level, although failures of pretrained policies often arise within short, temporally localized segments of otherwise successful behaviors. We hypothesize that exploiting this temporal locality can improve the sample efficiency of online adaptation, while repeatedly practicing these segments can reduce reliance on human resets. To test this hypothesis, we present HATSUNE, a temporally localized residual policy learning framework that concentrates learning on grasp segments identified through the VLA's own action predictions. The key idea is to leverage temporal localization to enable dense geometric feedback and autonomous retries through reverse replay, while preserving pretrained behaviors outside the targeted segments. This enables informative experience collection without repeatedly executing entire tasks or requiring task-specific reset procedures. Experiments on six LIBERO-Plus tasks show that HATSUNE raises success within four human resets and outperforms DSRL and EXPO-FT by 14-63 points on five tasks. Ablation studies confirm that temporal localization is most effective when coupled with dense geometric feedback, while segment repetition consistently improves sample efficiency per human reset. These results demonstrate that exploiting temporal locality enables both informative feedback and autonomous practice, substantially reducing the human effort required for online VLA adaptation.

## 笔记（人工维护，生成器不碰）

1. 
