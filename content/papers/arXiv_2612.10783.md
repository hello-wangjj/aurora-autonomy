# D2-OGM: Dual-Domain Occupancy Grid Mapping

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10783`
- **前沿分**：73.9 ｜ **relevance**：67.2
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-07 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.10783) ｜ [PDF](https://arxiv.org/pdf/2612.10783)

## 摘要

Occupancy grid mapping for LiDAR has to handle two different domains. The measurements are typically generated as range returns along angularly sampled rays, while the final bird's-eye-view (BEV) occupancy map is usually represented on a Cartesian ground plane for metric reasoning, planning, and spatial regularisation. We propose D2-OGM, a dual-domain occupancy grid mapping method that jointly optimises a polar ray-observation domain and a Cartesian BEV map domain. In the polar domain, a polar forward sensor model predicts the distribution of LiDAR returns over azimuth-range bins, preserving the near-to-far ordering of range measurements. To regularise occupied support, instead of only visible return boundaries, the ray-stop probabilities are derived from a latent polar occupancy field. In the Cartesian domain, a latent BEV map carries geometric regularisers that encourage compact and spatially coherent occupancy. A sparse overlap-consistency term couples the polar and Cartesian latent fields, allowing ray-aligned observation fitting and Cartesian map regularisation to be optimised jointly. Experiments on the nuScenes dataset compare D2-OGM with Cartesian occupancy-grid baselines and a fixed polar ablation. The results show that the proposed joint optimisation improves occupied-support recovery and scan-space consistency, as compared to the Cartesian baselines. Compared with the fixed polar ablation, joint optimisation recovers more complete occupied support.

## 笔记（人工维护，生成器不碰）

1. 
