# StealthDrift: Stealthy Physical Mislocation Attack against Vision-based Autonomous Driving Systems

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.00358`
- **前沿分**：65.7 ｜ **relevance**：64.7
- **主题**：数据集 / 仿真 / 评测、工业界产品与量产
- **发布**：2026-11-30 ｜ **来源**：arxiv（多源：arxiv、papers_cool）
- **链接**：[摘要](https://arxiv.org/abs/2612.00358) ｜ [PDF](https://arxiv.org/pdf/2612.00358)

## 摘要

Spatiotemporal consistency defenses aim to detect physical adversarial attacks on vision-based autonomous driving systems using reconstructed object components, triangulated scene geometry, or ego-vehicle kinematics. These defenses report high detection rates, but each calibrates its alarm threshold on benign driving data, implicitly assuming that an attack will cause an abrupt change in the perceived scene. We present StealthDrift, an attack that uses dynamic adversarial patches to gradually shift an object's detected location. Its optimization limits both the magnitude and rate of the target shift and accounts for the defenses' alarm criteria. We evaluate StealthDrift against four defenses across YOLO-based and bird's-eye-view perception systems. Average attack success rates are 73.2% on nuScenes, 89.8% in closed-loop CARLA-Apollo simulation, and 70% in physical driving experiments involving two vehicles. The closed-loop trials show that object mislocalization can lead to unsafe control actions. Our analysis shows that detection continuity and bounding-box stability are important for sustained evasion. However, controlled directional drift transfers less readily across the tested models than object hiding does. Guided by these observations, we develop a prototype defense that uses model diversification to disrupt cross-model transfer and monitors the resulting temporal inconsistencies to detect and mitigate the attack. The prototype detects 100% of attacks at a 3% false-positive rate in the evaluated setting. These results extend the study of adversarial attacks on object detection to stealthy drift and identify a way to mitigate it.

## 笔记（人工维护，生成器不碰）

1. 
