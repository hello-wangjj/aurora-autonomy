# FastBEVFusion: Simple Multi-Modal Fusion for 3D Object Detection at 50 FPS

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2610.37153`
- **前沿分**：68.2 ｜ **relevance**：80.5
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-10-27 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2610.37153) ｜ [PDF](https://arxiv.org/pdf/2610.37153)

## 摘要

Reliable real-time 3D object detection based on LiDAR and camera data is critical for safety in autonomous driving, where systems must accurately perceive their surroundings with minimal latency. Many state-of-the-art systems achieve high-quality detection results but fail to meet real-time constraints, limiting their practical use. To address this challenge, we propose FastBEVFusion, a simple, fast, and robust fusion system for 3D object detection. Based on modality-specific features, FastBEVFusion projects these features into semi-aligned modality-specific BEV spaces, without relying on a computationally intensive and potentially error-prone depth estimation. Given these BEV spaces, we propose a light-weight, soft, and dynamic fusion module based on cross-attention, which adapts dynamically to the scene context and enables feature fusion across the entire BEV spaces. Experiments on the complex nuScenes dataset show that FastBEVFusion outperforms state-of-the-art real-time systems, and achieves over 50 FPS without deployment libraries. Additionally, our system shows strong robustness to calibration errors, making FastBEVFusion a powerful 3D object detection system for real-world applications.

## 笔记（人工维护，生成器不碰）

1. 
