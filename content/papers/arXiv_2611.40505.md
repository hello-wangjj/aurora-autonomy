# T4CT: Learning to Act from Test-Time Associative Memory

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.40505`
- **前沿分**：62.9 ｜ **relevance**：48.9
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-30 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.40505) ｜ [PDF](https://arxiv.org/pdf/2611.40505)

## 摘要

Vision-language-action policies can retain past cues yet fail to use them when selecting actions. Our analysis identifies one source of this gap: partially noised training actions can reveal the intended choice during flow-matching training, reducing the incentive to learn how action selection depends on memory. We propose T4CT, which trains test-time associative memory through an action readout and uses this readout to initialize flow generation. An action readout predicts a chunk from the current observation and retrieved memory without access to the noised training action. Our analysis demonstrates that direct readout supervision drives cue-guided action selection, while initializing the flow from the readout pairs that choice with continuous refinement to improve over starting from a Gaussian source. Across MIKASA-Robo-VLA and RMBench, T4CT achieves competitive or higher average success than prior memory-augmented baselines, and we further evaluate it on real-world non-Markovian manipulation tasks.

## 笔记（人工维护，生成器不碰）

1. 
