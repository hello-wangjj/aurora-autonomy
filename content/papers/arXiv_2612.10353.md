# Position Matters in the Overlap: Analyzing Chunk Alignment for Long RGB Sequences

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.10353`
- **前沿分**：64.4 ｜ **relevance**：34.3
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-12-07 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.10353) ｜ [PDF](https://arxiv.org/pdf/2612.10353)

## 摘要

Estimating dense geometry and camera parameters from image sequences has shifted from classical multi-stage pipelines toward feed-forward models. However, scaling such models to long sequences remains challenging as memory and computational costs grow rapidly with sequence length. A common solution partitions the sequence into overlapping chunks, reconstructs each independently, and aligns adjacent chunks over their shared overlap, making chunk alignment critical to global reconstruction quality. Existing methods improve this alignment by selecting or weighting reliable correspondences or favoring context-balanced overlap regions. However, how alignments induced by individual overlap positions differ and relate to the full-overlap alignment has not been quantitatively characterized. We therefore analyze how individual overlap positions relate to the full-overlap alignment. We observe a consistent position-dependent residual pattern and find that residual directions remain informative across the overlap, while reliable magnitude estimates are concentrated in interior positions. Motivated by this, we propose BIRD, which decomposes the overlap into per-position alignments, aggregates directional estimates across the full overlap, and estimates magnitudes from interior positions. These components are combined into a single Sim(3) correction to refine the full-overlap alignment without additional feed-forward inference. Integrated into VGGT-Long and SwiftVGGT, BIRD improves trajectory accuracy on KITTI Odometry, the Waymo Open Dataset, and Virtual KITTI 2, reducing ATE on KITTI by 18.7% for VGGT-Long and 9.7% for SwiftVGGT.

## 笔记（人工维护，生成器不碰）

1. 
