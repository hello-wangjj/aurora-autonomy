# WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.11702`
- **前沿分**：63.9 ｜ **relevance**：49.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-08 ｜ **来源**：hf_daily
- **链接**：[摘要](https://arxiv.org/abs/2612.11702) ｜ [PDF](https://arxiv.org/pdf/2612.11702)
- **信号**：▲ 1

## 摘要

Recent advances in LLM-based 3D modeling have made it possible to pair agent-built coarse proxies with video diffusion renderers, enabling a hybrid generation paradigm for interactive video world models. Scaling this paradigm requires models to handle diverse proxy types and varying levels of detail while maintaining consistent appearance across long trajectories and repeated visits. However, existing datasets are limited in scale and cover a narrow range of proxy fidelities and modalities, with short trajectories that lack sufficient loop closures for learning long-term consistency. To address these limitations, we introduce WorldRender, a comprehensive dataset for proxy-conditioned world modeling. It pairs RGB videos with colored and white-box proxies at three levels of detail, covering diverse local revisits and long traversals in both first- and third-person views. Each sequence also includes aligned ground-truth depth, normals, optical flow, and material buffers. To improve long-horizon consistency, we also develop a geometry-guided memory mechanism that retrieves complementary historical views as references for subsequent generation. Trained on WorldRender, the resulting model produces high-quality videos and surpasses state-of-the-art closed-source models in revisit consistency. Finally, we introduce a benchmark to evaluate appearance memory across scenes and revisit intervals, enabling systematic comparisons of how well models retain generated content under proxy control.

## 笔记（人工维护，生成器不碰）

1. 
