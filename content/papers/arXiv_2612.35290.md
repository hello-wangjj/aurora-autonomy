# RoaDSaVe: A Robust Lane Detection Method Based on Validity Borrowing From Reliable Lines

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.35290`
- **前沿分**：66.8 ｜ **relevance**：35.0
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-21 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.35290) ｜ [PDF](https://arxiv.org/pdf/2612.35290)

## 摘要

Lane detection is a critical but challenging task in autonomous driving, especially in complex scenes. In most of the complicated scenes, only a part of the scene is challenged, and the whole road surface is not involved. We believe that perception of the scene's structure and using information of reliable areas to detect lanes in challenging areas is the key to robust lane detection. This paper proposes a novel lane detection method that can provide a reliable system even in complex situations and meet real-time requirements, called RoaDSaVe. The RoaDSaVe method consists of three major modules: scene awareness, physical inference, and validity effectiveness. The scene awareness module takes advantage of an effective combination of shallow and deep features in a neural network, resulting in a more accurate acquisition of spatial and semantic feature maps. Following that, an optimization method is used to obtain the physical parameters of the lane lines based on road and lane semantic labels. The physical inference module creates an adjusted histogram and considers locations with high scores and reliability to be valid lines. In the validity effectiveness module, the potential points are stimulated by the valid lines. If a potential line did not achieve sufficient validity in the previous module, it can still be considered valid if it meets the required score. The experiments on several public datasets show that the RoaDSaVe lane detection method has significant ability in scenes with local challenges and achieves excellent performance compared to the state-of-the-art methods.

## 笔记（人工维护，生成器不碰）

1. 
