# Face in the Beam: Exposing and Quantifying Identity Leakage from Automotive LiDAR Scans

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.41205`
- **前沿分**：65.3 ｜ **relevance**：34.6
- **主题**：感知与多传感器融合、工业界产品与量产、数据集 / 仿真 / 评测
- **发布**：2026-11-30 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.41205) ｜ [PDF](https://arxiv.org/pdf/2611.41205)

## 摘要

Vehicle-mounted LiDAR is widely deployed for 3D perception in autonomous driving and ADAS. Although LiDAR does not capture RGB texture, increasing sensing resolution raises an underexplored privacy concern: can sparse facial geometry captured by automotive LiDAR be linked to identity? We study this risk as gallery-based depth-to-RGB linkage, where an adversary associates LiDAR-derived facial observations with identities in an external RGB face gallery. We present \name, a low-barrier measurement pipeline that synthesizes sensor-grounded facial LiDAR observations, reconstructs denser facial depth representations, and performs teacher-guided depth-to-RGB identification by aligning LiDAR-derived embeddings with a frozen RGB face embedding space. We further use ID-aware re-ranking to quantify leakage amplification from multiple observations or gallery images. Experiments on real-person LiDAR captures and controlled synthetic data show that sparse facial geometry enables above-chance identity linkage. \name achieves Rank-1 accuracy up to 30.5\% and Lift@1 up to 156$\times$ over matched random guessing. These results show that raw or lightly processed automotive LiDAR point clouds can expose linkable biometric information, motivating face-region filtering, controlled retention, and access auditing.

## 笔记（人工维护，生成器不碰）

1. 
