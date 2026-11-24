# Write, Evolve, Read: Streaming Cameras into a Persistent World State for 4D Occupancy Forecasting

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2611.30573`
- **前沿分**：77.0 ｜ **relevance**：53.1
- **主题**：端到端 / VLA 自动驾驶、感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-11-24 ｜ **来源**：papers_cool（多源：papers_cool、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2611.30573) ｜ [PDF](https://arxiv.org/pdf/2611.30573)
- **信号**：▲ 3

## 摘要

4D occupancy forecasting predicts the 3D semantic occupancy of a driving scene seconds ahead. Over a few seconds, the scene changes little while the vehicle moves, so most of the space ahead has already been seen. Sorting the future into unchanged, changed, and unseen space, we find that current camera-based world models fall short on the unchanged part: they fail to hold on to what they have already seen, rather than to forecast what will change. We therefore make what the model has seen its state. PersistWorld streams camera frames into a persistent 3D world state anchored in the scene, writing each frame once instead of rebuilding the state from past frames. The state is learned end to end with the forecast, and an evolver predicts it at any queried time along the ego trajectory. On Occ3D-nuScenes, PersistWorld raises the IoU of the best camera-based world model by 19 points at 1-3 s and by 18 to 24 points up to 8 s, while running more than twice as fast. Code and models: https://github.com/wangzian828/PersistWorld. Project page: https://wangzian828.github.io/PersistWorld

## 笔记（人工维护，生成器不碰）

1. 
