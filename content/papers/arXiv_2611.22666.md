# VSpark: Speculative Decoding for Autoregressive Vision-Language-Action Models

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.22666`
- **前沿分**：63.7 ｜ **relevance**：49.1
- **主题**：端到端 / VLA 自动驾驶
- **发布**：2026-11-20 ｜ **来源**：papers_cool（多源：papers_cool、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2611.22666) ｜ [PDF](https://arxiv.org/pdf/2611.22666)
- **信号**：▲ 8

## 摘要

Our aim is to accelerate autoregressive vision-language-action models (VLAs), which generate robot actions one token at a time. Speculative decoding makes this possible: a lightweight draft model proposes several tokens at once, and the VLA verifies them in a single pass, accepting only those that match its own predictions, so decoding remains lossless. The speedup, however, is limited in robot control, where many different tokens encode nearly the same motion and a draft close to the correct action is still rejected. To address this, our approach, VSpark, is built upon three design choices: (i) rollouts collected with calibrated action noise, which expose the draft to a wider range of robot states; (ii) feature alignment, which trains the draft to match the VLA's hidden features rather than its output tokens alone; and (iii) continuation reuse, which keeps the predictions the VLA has already computed along rejected drafts as candidates for the next verification step, instead of discarding them. On four VLAs with different action tokenizers and four manipulation benchmarks, VSpark achieves 1.28x to 2.10x speedup while keeping the VLA's decoding lossless.

## 笔记（人工维护，生成器不碰）

1. 
