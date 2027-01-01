# CodeDrive: An Agentic Code World Model for Autonomous Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60、relevance ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.48247`
- **前沿分**：71.1 ｜ **relevance**：66.3
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.48247) ｜ [PDF](https://arxiv.org/pdf/2612.48247)

## 摘要

Autonomous driving simulation requires changing the camera viewpoint or scene layout within a recorded driving scenario and generating realistic videos consistent with those interventions. Existing generative world models often lack a directly editable 3D world state, making it difficult to preserve spatial relationships as the viewpoint changes. Conventional 3D simulators support precise editing, but building realistic road scenes is costly. We introduce CodeDrive, an editable driving world model that decouples 3D world representation from pixel rendering. Executable scene code describes the positions, shapes, and motion of objects, while a generative model synthesizes their appearance. This division removes the need to recover photorealistic detail during reconstruction. A multimodal large language model extracts semantic observations from real driving logs. We use projection errors across views to select views for further inspection, collect additional observations, and refine the 3D layout. By explicitly editing the scene code, we construct counterfactual world states with different object layouts, motion trajectories, and viewpoints. These states provide structural conditions that guide a generative world renderer in synthesizing realistic driving videos consistent with the interventions. Across two driving datasets, CodeDrive reconstructs scenes more accurately and uses fewer tokens than direct layout editing by the same multimodal model. Fine-tuned solely on public data, CodeDrive achieves the lowest FVD-16 among the methods evaluated across both 6-second and 10-second evaluations on nuScenes. We will release our code, model weights, and data. Our project page is available at https://wzm206.github.io/CodeDrive.

## 笔记（人工维护，生成器不碰）

1. 
