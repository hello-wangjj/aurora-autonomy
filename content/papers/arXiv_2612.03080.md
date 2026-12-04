# SafeRoute-MoE: Safety-Criticality-Aware Deterministic Routing for Real-Time Driving Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.03080`
- **前沿分**：64.6 ｜ **relevance**：64.4
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-12-02 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.03080) ｜ [PDF](https://arxiv.org/pdf/2612.03080)

## 摘要

Driving vision-language-action (VLA) models increasingly adopt Mixture-of-Experts (MoE) routing to balance representation capacity and computational cost across diverse driving maneuvers. However, real-world driving safety depends on rare sudden hazards near physical braking deadlines, where routine cruising logs dominate router training. Empirical diagnosis on the sudden-hazard benchmark shows that semantic MoE routers misroute 77.6% to 85.3% of sudden hazards to non-emergency experts across compute tiers. Even spatially attentive semantic routers misroute 50.2% to 60.1% of hazards. On Tier M, misrouted hazards suffer more than double the collision rate of correctly routed hazards (26.00% vs. 11.79%). This paper introduces a dual-channel deterministic routing head for real-time driving VLAs across multiple compute budgets. The method decouples a multi-query spatial-attention criticality gate from semantic skill routing and deterministically overrides the skill router to activate an isolated safety expert. Post-hoc validation temperature scaling further calibrates criticality probabilities in float64 precision across shallow and deep backbone exits. We evaluate the method over nine real-time settings (Tiers S through L) across Qwen-Drive, AutoVLA, and Impromptu-VLA. It ranks first in Col@2%FB on seven real-time settings and ranks first in hazard-versus-control AUC on 9 of 12 total tier settings. It lowers collision rates by up to 8.82 percentage points on Impromptu-VLA Tier L and 7.55 percentage points on AutoVLA Tier M. Out of 72 pairwise comparisons on Col@2%FB, 48 achieve Holm-corrected significance (p < 0.05). The routing head adds 1.44 to 1.51 ms latency on routine frames and 0.66 ms on emergency overrides. It also preserves normal-driving trajectory accuracy and generalizes under physical occlusion and fog.

## 笔记（人工维护，生成器不碰）

1. 
