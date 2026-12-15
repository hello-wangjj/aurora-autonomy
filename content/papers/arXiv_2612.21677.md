# ActAlign: Action-Aware Representation Alignment for Generalizable Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.21677`
- **前沿分**：63.9 ｜ **relevance**：49.2
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-14 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.21677) ｜ [PDF](https://arxiv.org/pdf/2612.21677)

## 摘要

Inspired by the success of vision-language models (VLMs), vision-language-action models (VLAs) have been proposed to extend pretrained VLMs to embodied decision-making with action prediction heads by training on robot data. However, generalization remains a key challenge for VLAs, particularly under out-of-domain distribution shifts. Existing methods mainly exploit the inherited visual-language understanding ability of VLMs for object- or semantic-level generalization, but often struggle with action-related generalization, such as variations in robot initial states and camera views. We attribute this limitation to the representation gap between VLM pretraining and VLA requirements: VLMs learn object- and semantic-centric representations, while VLA tasks require action-aware representations that capture discriminative action-related information. To bridge this gap, we propose ActAlign, a method for learning action-aware representations without additional annotations. First, ActAlign leverages action embeddings as dense supervision to explicitly align VLM representations with action-aware structures through a decoder-based reconstruction objective. Second, it shares the action decoder between the alignment module and the diffusion action head, combining representation alignment and action generation within a unified action-aware latent space for better generation. Extensive experiments on simulation and real-robot benchmarks show that ActAlign improves VLA performance and generalization.

## 笔记（人工维护，生成器不碰）

1. 
