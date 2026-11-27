# MirrorGuard: Defending LiDAR Perception against Passive Mirror Attacks

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.30292`
- **前沿分**：60.1 ｜ **relevance**：48.0
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-11-23 ｜ **来源**：arxiv
- **链接**：[摘要](https://arxiv.org/abs/2611.30292) ｜ [PDF](https://arxiv.org/pdf/2611.30292)

## 摘要

Mirror-based LiDAR attacks passively redirect automotive LiDAR's beams to create phantom objects in the vehicle perception. Recent work has demonstrated that these attacks may cause vehicles to brake for a phantom where nothing stands. Every phantom return is a genuine time-of-flight measurement, so current spoofing defenses are not able to differentiate phantoms from real objects. We present MirrorGuard, a physics-informed defense that identifies and removes mirror-induced phantom returns before they affect downstream perception. MirrorGuard tests three consequences of the reflected path. Every phantom bearing crosses the mirror's finite aperture, its opaque surface blocks any direct return beyond it, and the two reflections off the mirror dim the phantom. MirrorGuard identifies a phantom by these cues over multiple scans and removes the reflected beams before it reaches any detector or occupancy grid. On real-world recordings of this attack, MirrorGuard removes 96.31% of the phantom's returns at 98.30% precision, with 99.99% of non-phantom returns untouched. In a closed loop with the CARLA driving simulator and the open-source stack (Autoware), a vehicle without the defense halts for an obstacle that is not present and a following car crashes into its rear. With MirrorGuard, no vehicle produces a halt or a crash. MirrorGuard runs at 59 ms mean per scan on a CPU and is a software-only solution that does not require new hardware or environmental training.

## 笔记（人工维护，生成器不碰）

1. 
