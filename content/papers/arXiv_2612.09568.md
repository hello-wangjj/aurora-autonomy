# Self-Regulated Online Adaptation for End-to-End Driving

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.09568`
- **前沿分**：74.8 ｜ **relevance**：67.4
- **主题**：数据集 / 仿真 / 评测、端到端 / VLA 自动驾驶
- **发布**：2026-12-06 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.09568) ｜ [PDF](https://arxiv.org/pdf/2612.09568)

## 摘要

Real-world driving presents an open-ended range of conditions that challenge the generalization of end-to-end driving models. Offline training can improve performance in targeted conditions, but cannot exhaust this diversity, while repeated condition-specific fine-tuning risks forgetting previously acquired capabilities. Online adaptation can exploit unlabeled deployment observations, but a self-supervised objective alone does not determine either the appropriate magnitude of a parameter update or whether that update should be committed. To address these challenges, this paper proposes Self-Regulated Online Adaptation, which regulates optimizer-proposed updates through two complementary mechanisms. The feedback-calibrated update scaling mechanism selects the update magnitude relative to the ordinary optimizer step using historical feedback, while the evidence-guided update commitment mechanism determines whether to apply the candidate by considering historical trajectory-error increases and the resulting deviation in the current plan. We evaluate the proposed framework on eight nuScenes models and five NAVSIM planners under Gaussian camera noise, achieving mean recovery rates of 46.1% in planning L2 and 6.4% in PDMS, respectively. Further experiments under fog, snow, brightness, and GPS perturbations assess robustness to diverse distribution shifts. A Bench2Drive pilot further evaluates its effectiveness in interactive closed-loop driving using feedback from the policy's own execution.

## 笔记（人工维护，生成器不碰）

1. 
