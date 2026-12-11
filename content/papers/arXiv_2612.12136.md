# AGT: Amodal 4D Reconstruction from Obstructed Driving Videos

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.12136`
- **前沿分**：65.8 ｜ **relevance**：64.7
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶、工业界产品与量产
- **发布**：2026-12-07 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.12136) ｜ [PDF](https://arxiv.org/pdf/2612.12136)

## 摘要

With the recent advancement of 4D Gaussian Splatting (4DGS) reconstruction, autonomous driving policies are increasingly trained and evaluated in reconstructed simulation worlds. However, these reconstructions rely on clean, curated data from dedicated autonomous driving datasets, which limits their scale. In-the-wild driving videos are abundant on the web, but they carry no annotations and are obstructed by occluders, reflections and watermarks. To bridge this gap, we present Amodal Gaussian Transformer (AGT), a feed-forward model for amodal 4D reconstruction. It reconstructs the full 4D scene from obstructed driving videos, including the parts that camera-attached occluders hide. As the camera moves, other frames observe part of each occluded region, and no input frame observes the rest. AGT therefore reconstructs the observed part from the input frames in a single forward pass and fills only the unobserved part with generative completion. To train and evaluate the model, we build AmodalDrive, a dataset synthesized from dashcam videos and curated driving datasets. Trained only on the Waymo part of AmodalDrive, AGT outperforms prior feed-forward and per-scene optimization methods by 3 dB in PSNR on its test split. It also transfers to other datasets without fine-tuning and to real in-the-wild driving videos. In closed-loop simulation, scenes reconstructed by AGT are more consistent with a clean reference world than those of the baseline method.

## 笔记（人工维护，生成器不碰）

1. 
