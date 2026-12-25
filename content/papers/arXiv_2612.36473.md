# CHIRP: Action-Stream Watermarking for Vision-Language-Action Policy Provenance

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.36473`
- **前沿分**：64.1 ｜ **relevance**：49.2
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-22 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.36473) ｜ [PDF](https://arxiv.org/pdf/2612.36473)

## 摘要

When a robot execution is disputed, an auditor may need to determine which endpoint or device issued its commands. Existing robot watermarks often require access to policy weights or a particular stochastic sampler. We present CHIRP, an action-stream watermark for deterministic and stochastic vision-language-action (VLA) policies. A trusted endpoint or device adds a low-amplitude chirp after action decoding. Closed-loop calibration identifies a frequency band in which embedding preserves task performance but sustained attenuation impairs control. A deployment key and a fresh episode nonce determine the chirp for each execution. An auditor can verify the claimed source from action logs, recorded end-effector motion, or fixed-view video. We evaluate CHIRP on seven policies spanning five action-generation families, with hardware tests on two physical robots. On each arm, the registered key ranked first among 201 candidates on the marked log. In our OpenVLA experiments, the tested causal removal settings that suppressed verification retained at most 4% task success.

## 笔记（人工维护，生成器不碰）

1. 
