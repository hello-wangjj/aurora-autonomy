# TopoKin: Multi-agent traffic simulation via topology-guided attention and kinematics-constrained tokenization

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.09675`
- **前沿分**：66.4 ｜ **relevance**：79.9
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-06 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.09675) ｜ [PDF](https://arxiv.org/pdf/2612.09675)

## 摘要

Multi-agent traffic simulation (MATS) transforms recorded driving data into interactive closed-loop environments, enabling scalable training and evaluation of autonomous driving systems. Recent methods increasingly adopt tokenized autoregressive generation for MATS, but two limitations still constrain simulation realism: a finite vocabulary optimized for average reconstruction error over-allocates capacity to frequent maneuvers and under-represents rare, safety-critical ones; and inter-agent attention based on Euclidean proximity misses coordination dependencies imposed by road topology. To address these limitations, we propose TopoKin, a unified framework that augments existing autoregressive simulators with two complementary refinements while preserving their backbone architectures and original next-token training objectives. First, the motion-vocabulary refinement redistributes vocabulary capacity from frequent low-error maneuvers toward rare high-error ones through symmetry augmentation, shape-based compression, and kinematic filtering. Second, the topology refinement replaces distance-based agent pairing with conflict-aware attention derived from downstream lane connectivity. By incorporating these two refinements, TopoKin achieves a 1.0% relative gain in the Realism Meta Metric (RMM) and a 10.4% reduction in minimum average displacement error (minADE) over SMART on the Waymo Open Motion Dataset, with a 19.4% reduction in the most challenging scenes. Ablation studies support the complementary benefits of the two refinements, while transfer to CATK and TrafficBots and zero-shot evaluation on four additional datasets provide further evidence of applicability across models and domains.

## 笔记（人工维护，生成器不碰）

1. 
