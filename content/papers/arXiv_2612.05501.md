# RadGB: Joint Radar-RGB Driving Video Generation, Rain or Shine

> 由 `src/generate/knowledge.py` 生成的高分论文卡片（frontier ≥ 60），生成后不再更新——实时分数与筛选看 site/papers/。本文件是人工区，流水线永不覆盖。

- **id**：`arxiv:2612.05501`
- **前沿分**：71.6 ｜ **relevance**：51.5
- **主题**：感知与多传感器融合、数据集 / 仿真 / 评测
- **发布**：2026-12-04 ｜ **来源**：arxiv（多源：arxiv、papers_cool、hf_daily）
- **链接**：[摘要](https://arxiv.org/abs/2612.05501) ｜ [PDF](https://arxiv.org/pdf/2612.05501)
- **信号**：▲ 9

## 摘要

Generative simulators for driving produce mostly camera video, leaving out radar, which measures range and radial velocity directly, even in darkness and glare, where cameras degrade. Existing radar generators derive radar from camera or LiDAR data, so a radar scenario can be specified only through that sensor. In poor visibility, the camera carries too little of the scene to specify a safety-critical event such as a truck braking 50 m ahead, and so does the radar derived from it. We present RadGB, to our knowledge the first generative model of joint camera and radar sequences. The user describes a scene with any combination of 3D object boxes over time, ego trajectory, text, and camera frames, and RadGB generates both sensors from it, keeping the radar tied to the scene even when the camera sees little. Building on a pretrained video diffusion model, we find, strikingly, that video pretraining transfers to radar, which the model never saw, halving the Doppler error compared with random initialization. On MAN TruckScenes, a camera-radar detector trained on real data keeps 70% of its real-data mAP on our scenes in poor visibility, versus 29% on scenes from a cascade of existing video and camera-to-radar generators retrained with the same inputs. On nuScenes, with a different vehicle and radar, a camera-radar detector keeps 84% on our scenes, versus 52%. Added to limited real data, our scenes improve fusion detection by 3.6 mAP, and editing the scene description changes both sensors. Together, these results make it practical to train and test radar perception across scenarios and visibilities, specified directly rather than through a camera.

## 笔记（人工维护，生成器不碰）

1. 
