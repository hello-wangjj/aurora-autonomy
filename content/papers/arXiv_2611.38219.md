# Perception Modules Meet End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.38219`
- **前沿分**：60.3 ｜ **relevance**：63.1
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-11-27 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2611.38219) ｜ [PDF](https://arxiv.org/pdf/2611.38219)

## 摘要

This paper presents a method that bridges modular and end-to-end autonomous driving by using perception modules as training-time teachers to compress visual backbone tokens into compact, driving-focused representations, improving end-to-end driving models without requiring perception at inference. Concretely, we introduce two techniques: 1) semantic-segmentation guidance, which uses a gated autoencoder to remove driving-irrelevant background components from image patch tokens; and 2) object-detection guidance, which pulls together scene-level register tokens across driving scenes that share similar driving conditions in terms of detected objects and planned trajectories. Our methodology is agnostic to the driving model backbone, and we apply our techniques to six end-to-end driving models across ViT and ResNet-34 architectures. Extensive experiments on the NAVSIM benchmarks show that our method consistently improves all six models (+1.4 EPDMS on DrivoR and +1.0 on DiffusionDrive), while keeping inference overhead minimal.

## 笔记（人工维护，生成器不碰）

1. 
