# STAR: Seeing Through Any Rig for Camera-to-LiDAR Rectification

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03675`
- **前沿分**：62.0 ｜ **relevance**：48.6
- **主题**：数据集 / 仿真 / 评测、感知与多传感器融合
- **发布**：2026-12-02 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.03675) ｜ [PDF](https://arxiv.org/pdf/2612.03675)

## 摘要

Camera-to-LiDAR generation enables scalable data synthesis for autonomous driving, but generated surfaces may appear geometrically plausible while lying at incorrect ranges. Existing post-generation rectification methods typically rely on local point-cloud geometry alone, without exploiting additional camera observations to resolve such range ambiguities. To address this issue, we propose STAR, Seeing Through Any Rig for Camera-to-LiDAR Rectification, an observation-guided framework that rectifies generated scans without updating the underlying generator. We introduce a Multi-Source Range Proposer to construct complementary range hypotheses along each LiDAR return ray. To assess these hypotheses, we develop a Camera-Adaptive Evidence Verifier that uses temporal image evidence and candidate context to predict independent reliability scores. Based on these scores, a Risk-Aware Range Selector is designed to incorporate local geometric risk into discrete per-ray range selection. Leveraging calibrated camera projections, STAR integrates observations from an arbitrary number of cameras, utilizing additional views and nearby frames beyond the generator's original conditioning inputs. The original return mask and ray directions are preserved throughout rectification. Experiments on the PAI-Confirm test subset of the PhysicalAI-Autonomous-Vehicles (PAI) dataset show a 17.6% reduction in Chamfer distance (CD) compared to single-sample generation. When adapted and evaluated on nuScenes, STAR also reduces CD by 10.4% on held-out scenes. Both evaluations also show improvements in F1-score and ray recall, together with lower Root Mean Squared Error (RMSE).

## 笔记（人工维护，生成器不碰）

1. 
