# FORGE: Towards Adaptive Symbolic Learning for Multimodal Neuro-Symbolic System with Hierarchical Action

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.22230`
- **前沿分**：73.1 ｜ **relevance**：66.9
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-14 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2612.22230) ｜ [PDF](https://arxiv.org/pdf/2612.22230)

## 摘要

Neuro-symbolic systems have largely focused on deriving symbolic answers from a predefined knowledge base or neural network, leaving open how explicit knowledge can be adaptively acquired from unstructured experience, grounded in multimodal observations, and realized as continuous actions. We present FORGE, an adaptive multimodal neuro-symbolic learning paradigm that uses an expandable production-rule system as a persistent interface between multimodal perception and action generation. A four-stage auto-formalization workflow first converts natural-language experience into a proposition catalog and typed production rules to form a knowledge base, allowing new propositions to be introduced when the existing vocabulary is insufficient. At inference, a vision-language model performs next-token prediction to instantiate rule antecedents. A knowledge base then retrieves compatible rules and arbitrates them using learned utilities, producing symbolic decisions that condition every denoising step of a diffusion-transformer action generator. We instantiate FORGE for autonomous-driving trajectory planning. From the DriveLMM-o1 dataset, the workflow extracts 5,678 template-specific rules to construct a driving knowledge base, while a Qwen3.5-4B model is trained for multimodal proposition grounding. On the nuScenes open-loop planning benchmark, FORGE achieves average collision rates of 0.23% under the UniAD metric and 0.09% under the ST-P3 metric, demonstrating competitive planning performance while retaining an explicit, inspectable, and extensible trace from natural-language knowledge to continuous trajectories.

## 笔记（人工维护，生成器不碰）

1. 
