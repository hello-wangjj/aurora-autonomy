# BitVLA on an Edge FPGA: Ternary Vision-Language-Action Inference End to End

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.23092`
- **前沿分**：61.4 ｜ **relevance**：48.4
- **主题**：端到端 / VLA 自动驾驶、数据集 / 仿真 / 评测
- **发布**：2026-12-14 ｜ **来源**：papers_cool
- **链接**：[摘要](https://arxiv.org/abs/2612.23092) ｜ [PDF](https://arxiv.org/pdf/2612.23092)

## 摘要

Vision-language-action (VLA) models turn camera images and an instruction into robot actions, and are usually served on GPUs. Ternary (1.58-bit) weights make edge FPGAs a plausible target. We run BitVLA, a 2.82-billion-parameter ternary VLA, end to end on an AMD Kria KV260 board. Four fabric engines stream the ternary matrices from DDR, and an integer attention unit of our own serves both the language model and the vision encoder. The method rests on three rules. Every build must return its baseline's output bytes on the board. Every change of arithmetic becomes a new baseline, tied through a PC model and a GPU emulator to closed-loop task success. Every board run is preceded by a frozen prediction of its speed. One 8-action chunk takes 15.24 s and 96 J (module power), 51$\times$ faster than the board's CPU cores alone, and the deployed arithmetic solves 488 of 500 LIBERO-Spatial episodes in emulation, against the float reference's 483. To our knowledge this is the first ternary VLA run end to end on an FPGA.

## 笔记（人工维护，生成器不碰）

1. 
