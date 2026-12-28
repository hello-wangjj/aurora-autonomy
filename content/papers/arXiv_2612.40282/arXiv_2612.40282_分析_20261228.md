# Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving 深度分析与实现

## 0. 三分钟读懂

### 0.1 论文解决什么问题

视觉-语言-动作（VLA, Vision-Language-Action）模型把自动驾驶的感知、推理和轨迹规划放进一个大模型里，但现有做法主要依赖隐式注意力（implicit attention）把「世界状态」与「自车运动」（ego-motion）融合。作者认为这有两个缺口：一是世界动力学（dynamic）与道路几何（geometry）之间的**交互关系**没有被显式建模成规划可用的表示；二是在驾驶里「特征显著」不等于「对规划重要」——显著的动态目标可能是要**避开**的冲突，而显著性较低的静态几何约束（车道线、可行驶区域）却是必须持续遵守的约束。EGO 状态不应只是弱提示词或通过注意力顺带融合。

### 0.2 核心思路是什么

论文提出 **PAIR**（Polarity-Aware Interactive Routing，极性感知交互路由）模块，插在一个潜世界状态 VLA 框架（沿用 LaST-VLA）。输入是动态隐 token $H_{dyn}$、几何隐 token $H_{geo}$ 与自车嵌入 $e$；PAIR 先按短/中/长三个预测 horizon 做 dynamic-query × geometry-key/value 的交叉交互，再用一阶/二阶时间差分和标量描述子构造「趋势表示」，然后经三个极性专家（Stable / Conflict / Fade）与 soft 路由门控加权，经残差 + FiLM（自车条件调制）和 token pooling，输出紧凑的交互 token $H_{int}$，拼进 latent CoT 供规划头生成轨迹。训练期用一个**由自身时间描述子算出的、detach 的极性先验** $q$ 与置信度 $\kappa$ 做加权 KL 对齐，把三个专家锚定到可解释的极性语义上。

### 0.3 最重要的结论与证据

- **nuScenes**（开环，受控消融，同数据/同训练/同评测）：相对只暴露 latent world states 的 LWS（0.792 ADE / 0.9960 DAC-P），显式动态-几何交互（Single）显著改善多个轨迹指标（ADE 0.788，FDE 1.758，L2_3 1.757）；PAIR 相对 Single 进一步提升整体 DAC-P（0.9958 → 0.9963）和 Stop-and-Go 的部分轨迹指标，但舒适性出现 15 处显著退化。作者结论是**显式交互建模贡献了主要收益，极性路由的增益是场景依赖的**。
- **NAVSIM V2**（伪闭环，零样本与轻量微调）：PAIR 相对 Single 在两种协议下都显著提升 Ego Progress，但安全/合规/舒适多项下降；**总体分数下降**（ZS 0.1785 vs 0.1895；FT 0.2262 vs 0.2370）。作者如实报告了这一点。
- **机制证据**：路由权重随场景交互/风险升高从 Stable 向 Conflict 转移（Stop-and-Go 下 PAIR-only $\Delta\omega_S=-0.0913$、$\Delta\omega_C=+0.0788$），且分支在遮挡敏感度（Conflict 1.79×、Fade 1.47×）与语义富集上表现出差异（但绝对支持值很小，作者也声明只能读作偏好趋势）。

### 0.4 最终判断

**价值 + 最重要证据 + 最大缺口**：PAIR 是把「epoch 状态 × 场景交互的时间演进」显式写进 VLA 潜世界状态的一次结构化尝试，受控消融与配对 bootstrap 显示了可复现的、但**幅度小且场景依赖**的改进；最大缺口是 NAVSIM V2 上总体分数反而低于通用交互 MLP、极性先验与辅助正则缺少单独消融、且没有闭环/实车验证。

### 0.5 阅读路线

- 只想判断是否值得读：读完本章和第 7 章。
- 想理解方法：继续读第 1-2 章。
- 想判断证据是否可信：继续读第 3 章。
- 想看批判性质疑：直接读第 5 章。
- 想复现、验证或落地：查看第 6 章与附录。

### 0.6 基本信息

- **论文标题**：Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving
- **作者**：Xin Li (1)，Changmook Kang (1,2)（通讯作者）
- **机构**：汉阳大学（Hanyang University），1 人工智能系，2 电气工程系，首尔 04763，韩国
- **来源**：arXiv:2612.40282v1 [cs.RO]；稿件标注"submitted to the IEEE for possible publication"
- **年份**：2026（2026-12-24 提交）
- **论文链接**：https://arxiv.org/abs/2612.40282
- **论文类型判定**：方法论文（主）+ 实证评测（次）
- **本文一句话概括**：在潜世界状态 VLA 中显式建模自车条件下的动态-几何跨 horizon 交互，并用 Stable/Conflict/Fade 三极性软路由与自锚定先验构造面向规划的交互 token。
- **分析日期**：2026-12-28
- **技能版本**：2.5.0
- **输入来源**：arXiv:2612.40282（本地 PDF：`content/papers/arXiv_2612.40282.pdf`）
- **文本提取方式**：PaddleOCR-VL-1.8（8 页，完整底稿见同目录 `arXiv_2612.40282.md`）
- **原文语言**：英文（中文翻译见同目录 `arXiv_2612.40282_中文翻译_20261228.md`，SKILL.md 4.7）

---

## 1. 建立心智模型

### 1.1 用最小问题或具体例子说明研究对象

想象自车在城市道路上以 8 m/s 直行，前方 30 m 有一辆横向偏移的车辆，右侧车道线连续。对 VLA 的 latent 世界状态来说，同一个动态目标在不同自车状态下语义不同：

- 若它保持当前车道、与自车同向且距离稳定 → 属于 **Stable**：与自车运动一致、跨 horizon 持续一致，规划上只需保持跟随；
- 若它正在向自车车道切入，未来 2-3 秒横向重叠增大 → 属于 **Conflict**：跨 horizon 与自车轨迹越来越冲突，需要减速/避让；
- 若它逐渐远去、离开预测视野 → 属于 **Fade**：与当前决策的相关性随 horizon 衰减。

同时，车道线虽然视觉上不显著，却提供了稳定的可行驶区域约束。PAIR 要回答的是：**怎样把（动态 token 与几何 token 的交互）×（随 horizon 的时间演化）×（自车状态）显式编码成规划可读的 token**，而不是让下游 LLM 用隐式注意力自行摸索。

### 1.2 核心结构或论证链

![图 1 整体架构](assets/fig1_architecture.png)

> 读者看什么：输入是前视图像、文本 prompt、自车状态（速度、加速度、maneuver_id、context_id）；视觉/语言编码器 + 自车编码器形成 $e_{ego}\in\mathbb{R}^{64}$；动态适配器（Linear Fusion + Conv）对齐冻结 VLM 的视觉特征，几何适配器（Linear Token Fusion）由外部教师 VGGT 提供特征级监督，得到 latent CoT 的 $H_{dyn}$ 与 $H_{geo}$；PAIR 消费二者与自车嵌入，输出 $H_{int}$，与 $[H_{dyn}; H_{geo}]$ 拼接后送入 LLM 解码轨迹。图说明 PAIR 是一个**旁路交互模块**，不改动主干 VLA 的输入输出接口。

### 1.3 必要术语、定义与符号

| 术语 | 一句话解释 | 为什么必须知道 |
|---|---|---|
| VLA | Vision-Language-Action，视觉-语言-动作一体模型 | 论文的宿主框架 |
| Latent CoT | 用连续隐 token 代替文本链式推理 | $H_{dyn},H_{geo},H_{int}$ 都在这个空间里 |
| $H_{dyn}$ / $H_{geo}$ | 潜动态 / 几何世界状态 token（OCR 版 Fig.2 标注 36 / 12 个 token） | PAIR 的输入 |
| Horizon（s/m/l） | 短/中/长三个未来预测时段 | PAIR 把 $H_{dyn}$ 拆成三组，做时间差分 |
| 极性（Stable/Conflict/Fade） | 交互与自车运动「一致/冲突/衰减」的三种语义 | PAIR 路由的三个专家 |
| $\omega$ | 路由门控权重（softmax 后） | 解释"非静态 mixture"的核心量 |
| $q,\ \kappa$ | 训练期自锚定极性先验及其置信度（detached） | 让专家语义可解释的训练信号 |
| $\mathcal{L}_{pol}$ | 置信度加权 KL 对齐损失 | 极性语义锚定的唯一显式训练项 |
| LWS / Single / PAIR / *-only | 消融变量（见表 I） | 判断收益归因的唯一比较组 |

### 1.4 与最接近工作的本质区别

- **LaST-VLA**（论文引用 [39]，arXiv:2603.01928）：同样用潜时空 CoT 与双特征对齐（3D 基础模型几何约束 + 世界模型动态预见），是本文的宿主框架；PAIR 在其上**额外显式建模动态-几何交互与极性路由**。
- **Latent-CoT-Drive (LCDrive)**（arXiv:2512.10226）：用 action-proposal tokens + world model tokens 的潜空间 CoT 做端到端驾驶；本文的差异在于不是改造 CoT 表示本身，而是显式建模 **ego-conditioned 的跨 horizon 交互 trend** 并做极性分解。
- **FutureSightDrive**（arXiv:2505.17685）：用视觉时空 CoT（生成未来帧）做推理；本文的交互表示不需要生成图像，直接在隐空间算交叉交互与时间差分。
- **FocusVLA**（论文引用 [40]）：通过视觉 token 筛选/聚焦提升 VLA 效率，面向操作中「目标=要接近的物体」的语义；论文指出驾驶中「显著动态体=要避开的冲突」，因此显著度裁剪会丢掉低显著但规划关键的几何线索。这是本文的问题动机，但本次检索**未能独立找到 FocusVLA 的 arXiv 页面**，此处仅按论文引用转述。
- **VAD / 矢量化规划**（arXiv:2303.12077）：显式建模自车-智能体/自车-地图的实例级约束；PAIR 的动机类似，但载体换成了 VLA 的隐世界状态 token。

---

## 2. 核心思路如何成立

### 2.1 研究对象、输入输出与关键前提

**输入**：前视图像、语言 prompt、自车状态（速度、加速度、maneuver intention、context）；训练时另有外部教师 VGGT 对 Geo Adapter 的特征级监督、以及未来图像短/中/长期特征对 Dyn Adapter 的自对齐监督。**输出**：规划轨迹（由 LLM 解码）。**PAIR 的接口**：$H_{dyn}$ (36 tokens) + $H_{geo}$ (12 tokens) + $e_{ego}\in\mathbb{R}^{64}$ → $H_{int}$（长度 $L_{int}$）。

**继承与修正**：沿用 LaST-VLA 的潜世界状态框架与 Dyn/Geo adapter 思路；把「ego 只是弱提示/隐式注意力融合」改为显式条件化交互；把「动态-几何交互」细化为跨 horizon 的趋势与三极性路由。关键建模选择包括：（i）用 query=dynamic、key/value=geometry 的单向交叉注意；（ii）用一阶/二阶时间差分刻画跨 horizon 演化；（iii）用三个 soft 专家而非一个通用 MLP；（iv）用 detached 的自推导先验做软对齐而非硬分类。

### 2.2 核心机制、协议或论证链

![图 2 PAIR 模块总览](assets/fig2_pair_module.png)

> 读者看什么：Step 1 把 $H_{dyn}$ 按 short/mid/long 分成三组（各 12 token），每组与 $H_{geo}$ 做交叉注意力得到 $I_s/I_m/I_l$；Step 2 计算 $\Delta_1,\Delta_2,\Delta_g,\Delta_c$ 与标量特征（ego 对齐、跨 horizon 一致性、交互幅值），分别经 Trend MLP 和 Scalar MLP 得到 $x_{PAIR}$；Step 3 三个极性专家与门控 softmax 加权，Step 4 经残差融合 + Ego-FiLM + Learned Pooling 输出 $H_{int}$。

机制按因果顺序展开：

1. **跨 horizon 交叉交互**：对每个 horizon $\tau\in\{s,m,l\}$，以动态 token 为 query、几何 token 为 key/value 做注意力 $A_\tau$，再加残差与细化网络 $f_{rel}$：
   $$
   I_\tau = H^{\tau}_{dyn} + A_\tau + f_{rel}\!\left(H^{\tau}_{dyn} + A_\tau\right)
   $$
   （原文 OCR 版中该式重复出现两次，按「基础残差 + 细化残差」理解；见 6.1 的假设说明。）
2. **时间差分与标量描述子**：$\Delta_1=I_m-I_s$、$\Delta_2=I_l-I_m$、$\Delta_g=I_l-I_s$、$\Delta_c=\Delta_2-\Delta_1$；标量特征包括 ego-interaction 余弦相似度（各 horizon）、两两跨 horizon 余弦相似度、归一化 $L_2$ 幅值。拼接 $\mathbf{T}=[I_s,I_m,I_l,\Delta_1,\Delta_2,\Delta_g,\Delta_c,\text{scalar}]$ 经 trend MLP 得 $z_t$，标量单独经 scalar MLP 得 $z_{sc}$，$x_{PAIR}=[z_t; z_{sc}]$。
3. **极性专家 + 软路由**：$z_p=f_p(x_{PAIR})$，$p\in\{S,C,F\}$；$\boldsymbol{\omega}=\mathrm{softmax}(\mathrm{gate}(x_{PAIR}))$；$z_{mix}=\omega_S z_S+\omega_C z_C+\omega_F z_F$；$z_{mix}$ 经 $f_{fuse}$ 残差并用 ego embedding 做 FiLM：$\tilde z=\mathrm{FiLM}(z_{mix}+f_{fuse}(z_{mix}),e)$；最后 learned pooling 成 $H_{int}$，拼成 $H_{CoT}=[H_{dyn}; H_{geo}; H_{int}]$。
4. **自锚定极性学习（训练期）**：由标量特征算平均 ego 对齐 $\bar a$、平均时间一致性 $\bar c$、对齐退化 $d_a$、交互幅值衰减 $d_m$，构造三个软极性分数：
   $$
   r_S=\bar a+\bar c-|d_a|-|d_m|,\quad
   r_C=-a_l+\mathrm{ReLU}(d_a)+\tfrac12(1-\bar c),\quad
   r_F=d_m+\tfrac12(c_{sm}-c_{ml})
   $$
   再得 $q=\mathrm{softmax}(\tanh([r_S,r_C,r_F])/T_p)$（detached，不传播梯度），置信度 $\kappa=1-\mathcal{H}(q)/\log 3$，用加权 KL 把学到的 $\omega$ 拉向 $q$：
   $$
   \mathcal{L}_{pol}=\frac{\sum_i \kappa_i D_{KL}(q_i\|\omega_i)}{\sum_i \kappa_i+\epsilon}
   $$
   另加分支利用率平衡、专家分离、路由锐度与交互 token 多样性正则（原文未给公式与权重）。

### 2.3 决定性公式、定理或算法（按需）

**为什么需要 $\mathcal{L}_{pol}$。** 三个独立初始化的专家本身没有语义，softmax 门控可能退化成任意的固定混合。作者用不需要人工标签的「自洽先验」给路由一个弱语义锚。

**先看一个例子。** 假设某交互在 short 处与自车运动高度对齐（$a_s\approx 1$）、到 long 处明显下降（$a_l\approx 0.2$）：则 $d_a=a_l-a_s<0$，$|d_a|$ 较大，$r_S$ 被压低；$r_C$ 含 $\mathrm{ReLU}(d_a)=0$ 但有 $-a_l$ 这一项——按该式，低 $a_l$ 反而使 $r_C$ 更大（更接近"冲突"），与直觉"对齐衰减=冲突"一致。若交互幅值随 horizon 衰减（$d_m>0$），则 $r_F$ 抬高，倾向 Fade。先验的输入量 $d_a,d_m,c_{sm},c_{ml},a_l$ 全部来自交互特征自身的统计量，无需外部极性标注。

**原式与符号**：上式 $r_S,r_C,r_F$ 中 $a_l$ 是 long-horizon 的 ego 对齐相似度，$d_a=a_l-a_s$ 为跨 horizon 的对齐退化，$d_m$ 为交互幅值相对衰减，$c_{sm},c_{ml}$ 为相邻 horizon 的一致性，$\bar a,\bar c$ 为其均值。$T_p$ 控制先验锐度；$\kappa$ 在 $q$ 接近均匀时趋近 0（无信息、不施加监督），接近 one-hot 时趋近 1（强监督）。**作用**：训练期只通过 $\kappa$ 加权 KL 影响路由门控参数 $\omega$，不直接监督专家输出。

**证据与边界**：原文没有给出 $\mathcal{L}_{pol}$ 的单独消融（去掉 prior 或换成随机 prior 对指标的影响），也没有报告 $\kappa$ 的分布或 $q$ 与人工极性标注的一致率；因此这条损失"帮助专家获得语义"的说法**只有方法设计与定性路由分析支撑**，没有闭环的因果证据（见 C5、5.1）。

### 2.4 假设、训练推理与实现边界

- **输入假设**：只使用前视相机（未用环视/激光雷达/雷达），且 ego embedding 包含 maneuver intention（意图）与 driving context——论文未说明意图在上线时如何获得、是否在真实部署中总是可得（原文未提及）。
- **训练监督**：三阶段 SFT（Stage 1 潜状态，Stage 2 交互模块，Stage 3 轨迹），每阶段 2 epoch，AdamW，lr $10^{-5}$，BF16，自适应损失加权（权重与具体公式未给出）；Stage 1 依赖 VGGT 教师与未来帧特征（只在训练期使用，推理不需要）。
- **推理可见信息**：推理时只用前视图像、prompt、自车状态；$H_{int}$ 由 PAIR 前向生成；prior 分支在推理时不需要（训练期才用 $q,\kappa$）。
- **评测假设**：nuScenes 开环 + NAVSIM V2 伪闭环；nuScenes 开环指标被作者自己承认「部分可由 ego 状态解释」，所以只把统计声明确立在**同协议受控消融**内；NAVSIM V2 是伪闭环（非交互式闭环）。
- **未说明的边界**：未报告模型参数量、FLOPs、推理延迟、显存；未报告多次训练 seed 的方差（bootstrap 只覆盖评测样本，不覆盖训练随机性）；未给出官方代码/权重链接。

---

## 3. 证据是否成立

### 3.1 Claim—Evidence—Verdict 总表

| Claim | 原文位置 | 作者证据 | 支撑强度 | 最大缺口 | 本报告结论 |
|---|---|---|---|---|---|
| C1：显式动态-几何交互 + 时间趋势建模（Single）相对 LWS 带来主要收益，修复大部分轨迹/合规退化 | Abstract; Intro; Sec. IV-B; Table II(a)(b); Conclusion | 受控消融 + 配对场景级 bootstrap（10,000 次） | 部分支撑 | 相对 LWS 的改善成立；但相对 Baseline 仍是负向（Table II(a) 中 Single 的 ADE/FDE/DAC 仍差于 Baseline；Table II(b) PAIR vs Baseline 有 33 项轨迹退化/26 项 DAC 退化） | 仅在"同框架 LWS→Single"内部成立，不能外推为"优于 Baseline" |
| C2：极性路由（PAIR）在 nuScenes 提供 scene-dependent 增益（整体 DAC-P、Stop-and-Go 与 risk-sensitive 组的合规/安全/轨迹），代价是舒适性下降 | Abstract; Sec. IV-B; Table II(a)(b) | 受控消融 + 配对 bootstrap 显著性汇总（Table II(b)） | 部分支撑 | 只报告"显著性计数摘要"，未给每个指标效应量/置信区间原始数值；显著项集中在 DAC 与部分分组；comfort 15 处退化；绝对差很小（DAC-P 0.9958→0.9963） | 方向可信但幅度与稳健性有限，属"场景依赖的小幅增益" |
| C3：NAVSIM V2 上 PAIR 在 ZS 与 FT 都提升 Ego Progress，但牺牲安全/合规/舒适，总体分数不优于通用交互（Single） | Abstract; Sec. IV-C; Table III | NAVSIM V2 伪闭环 + 配对 token 级 bootstrap（ZS/FT 两协议） | 强支撑 | 只覆盖一个跨域基准与伪闭环协议；ZS/FT 差异的具体微调流程与权重未细述 | 该负面结果证据充分且作者如实报告；是本文最重要的边界结论 |
| C4：路由不是静态 mixture——风险/交互增强时质量从 Stable 移向 Conflict；三支路视觉敏感度与空间支持不同 | Abstract; Sec. IV-D; Table IV; Fig. 3; Fig. 4 | 场景条件路由统计 + 遮挡敏感度 + 语义富集分析 | 部分支撑 | 全模型 PAIR 的偏移量很小（Stop-and-Go $\Delta\omega_S=-0.0223$）；Fig.3 的显著度绝对支持值很小（Support 0.0574–0.1025，1.79×/1.47× 是相对比）；语义富集接近 1（0.897–1.087）；遮挡分析是定性可视化 | 机制信号存在但偏弱，作者也将其定位为"偏好趋势"而非严格对齐 |
| C5：自锚定极性先验 + 置信度加权 KL 使三极性专家获得可解释语义 | Sec. III-B2 | 方法设计描述（无单独消融/无人工标注对齐实验） | 证据不足 | 缺 prior 消融、无 $\kappa$ 分布、无专家与人工极性标注一致性评估 | 只能视为合理设计，不能声称已验证其因果作用 |
| C6：结构化极性感知交互是 pure implicit fusion 的可行替代，但效果 scene-/domain-dependent | Abstract; Sec. V | 由 C1-C4 汇总的上位主张 | 部分支撑 | 缺乏 Baseline 对比的正面优势（PAIR vs Baseline 轨迹/DAC 退化）、缺乏闭环仿真与实时性证据 | "可行替代"目前只在受控消融内部、开环/伪闭环下成立 |

### 3.2 主结果与决定性证据

**实验设置合理性（Table II/III 前）**：nuScenes 使用官方 val split + 场景分层（主类别 5 类、交互 High/Low、风险 High/Low、交叉分层），指标覆盖轨迹（ADE/FDE/L2@1/2/3s）、合规（DAC-P/T/E）、安全（Coll.-A/V/VRU、min-TTC）与舒适（Acc/Jerk 均值与最大）；作者明确承认 nuScenes 开环指标部分可由 ego 状态解释，并把统计声明限定在同数据/同训练/同评测代码的受控消融内。统计采用配对 bootstrap（10,000 次重采样，95% CI），nuScenes 用场景级 cluster bootstrap、NAVSIM 用 token 级配对 bootstrap——这一设置比单点均值对比更严谨，但所有模型都在**同一套三阶段 SFT 协议**下比较，没有跨论文对比（作者也明确说明发布协议不同不可直接比）。

**主结果（nuScenes Table II(a)，关键列）**

| Model | ADE↓ | FDE↓ | L2_1↓ | L2_2↓ | L2_3↓ | DAC-P↑ | DAC-T↑ | DAC-E↑ | Coll.-A↓ | min-TTC↑ | Acc μ↓ | Jerk μ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline | 0.774 | 1.722 | 0.273 | 0.813 | 1.721 | 0.9980 | 0.9904 | 0.9904 | 0.0364 | 4.901 | 0.699 | 1.839 |
| LWS | 0.792 | 1.763 | 0.276 | 0.832 | 1.763 | 0.9960 | 0.9839 | 0.9842 | 0.0330 | 4.898 | 0.664 | 1.845 |
| EgoFiLM | 0.795 | 1.777 | 0.277 | 0.832 | 1.776 | 0.9960 | 0.9833 | 0.9837 | 0.0332 | 4.904 | 0.650 | 1.837 |
| Single | 0.788 | 1.758 | 0.274 | 0.827 | 1.757 | 0.9958 | 0.9831 | 0.9833 | 0.0338 | 4.903 | 0.660 | 1.848 |
| Single-only | 0.780 | 1.742 | 0.271 | 0.817 | 1.741 | 0.9965 | 0.9857 | 0.9859 | 0.0321 | 4.906 | 0.674 | 1.852 |
| PAIR† | 0.787 | 1.760 | 0.273 | 0.826 | 1.759 | 0.9963 | 0.9844 | 0.9848 | 0.0338 | 4.896 | 0.669 | 1.843 |
| PAIR-only† | 0.775 | 1.729 | 0.270 | 0.813 | 1.729 | 0.9964 | 0.9844 | 0.9848 | 0.0323 | 4.913 | 0.681 | 1.854 |

> 审稿人提示：这张表直接支撑 C1/C2（所有比较均为同协议受控消融）。但注意 **Baseline 在 ADE/FDE/L2/DAC 上仍是最好**——LWS 引入潜世界状态后轨迹/合规反而退化，Single/PAIR 只是把退化收回一部分，并没有超过 Baseline。PAIR 相对 Single 的差别非常小（ADE 0.788→0.787，DAC-P 0.9958→0.9963，Acc μ 0.660→0.669）；Table II(b) 的"显著"来自配对 bootstrap 的逐指标显著性，不是来自大效应量。表中缺 Coll.-V/VRU、Acc.max、Jerk.max 列，完整值见附录 A。

**主结果（NAVSIM V2 Table III，总体 Score 与方向）**

| Main (Ref.) | 协议 | Score↑ | Sig. | 主要子指标方向（相对 Ref） |
|---|---|---|---|---|
| LWS (Baseline) | ZS / FT | 0.1571 / 0.1665 | ✗ / ✗ | 安全/合规/舒适多项显著退化 |
| EgoFiLM (LWS) | ZS / FT | 0.1708 / 0.2336 | ○ / ○ | 多项显著回升，2F-EC 退化 |
| Single (EgoFiLM) | ZS / FT | 0.1895 / 0.2370 | ○ / - | ZS 整体提升；FT 与 EgoFiLM 可比 |
| **PAIR (Single)** | ZS / FT | **0.1785 / 0.2262** | **✗ / ✗** | **EP 显著↑**；NFC/TTC/HC/2F-EC 等显著↓（ZS、FT） |
| PAIR-only (Single-only) | ZS / FT | 0.1774 / 0.2257 | - / ✗ | EP 显著↑；安全/舒适多项↓ |

> 审稿人提示：直接支撑 C3，而且是**最强的负面证据**：PAIR 相对 Single 在两种协议下 Score 显著下降，仅 Ego Progress 显著提高。图注说明 ○/✗/- 分别表示 95% 配对 bootstrap 置信区间下的显著改善/退化/无显著差异。注意 NAVSIM V2 的 Ego Progress 是"跑得快"指标，安全/合规/舒适被压低意味着这是一种**更激进的进度导向行为**，不是全面改进。

### 3.3 关键消融、证明与补充证据

**消融设计（Table I）**：Baseline → LWS（加 $H_{dyn},H_{geo}$）→ EgoFiLM（加最简单 ego 调制）→ Single（加显式动态-几何交互 + 时间趋势，参数匹配的通用交互 MLP 取代极性专家）→ PAIR（加极性专家 + 软路由）；另有 *-only 版本只把 $H_{int}$ 暴露给规划器，检验交互 token 瓶颈的作用。这个消融确实隔离了「潜世界状态 → ego 调制 → 通用交互 → 极性路由」的层级差异，是本论文最有价值的实验资产。

**Table II(b) 场景分层 bootstrap 显著性要点**（摘要，完整见附录 A）：
- LWS (Baseline)：Stop-and-Go / Interaction-High 有 Coll.-A/V 与 Acc 改善，但轨迹退化 37 处、DAC 退化 25 处；
- EgoFiLM (LWS)：短期精度/舒适改善，轨迹退化 7 处；
- Single (EgoFiLM)：跨分组轨迹显著改善（ADE/FDE/L2_1/L2_3），代价 Comfort 39 处退化、DAC-P 1 处退化；
- **PAIR (Single)**：整体 DAC-P 改善；Stop-and-Go 的 ADE/L2_1,2 改善；代价 Comfort 15 处退化；
- PAIR-only (Single-only)：Stop-and-Go 轨迹改善、Risk-High 的 Coll.-V/min-TTC 改善；Comfort 22 处退化；
- PAIR (Baseline)：Safety/comfort 有收益，但 Trajectory 33 处、DAC 26 处退化——再次说明"相对基线并未整体更好"。

**路由与语义分析（支撑 C4，Fig. 3/4、Table IV）**：

| Model | Scene Shift | $\Delta\omega_S$ | $\Delta\omega_C$ | $\Delta\omega_F$ |
|---|---|---|---|---|
| PAIR | Risk-H − Risk-L | -0.0104 | +0.0119 | -0.0016 |
| PAIR | S&G − Non-S&G | -0.0223 | +0.0255 | -0.0033 |
| PAIR-only | Risk-H − Risk-L | -0.0391 | +0.0342 | +0.0049 |
| PAIR-only | S&G − Non-S&G | -0.0913 | +0.0788 | +0.0125 |

![图 3 PAIR 语义分析](assets/fig3_semantic.png)

> 读者看什么：(a) 语义参考把画面分成 geometry/dynamic/background 三区；(b) 遮挡敏感度：Conflict 1.79×、Fade 1.47× 于 Stable 的均值支持（但绝对支持值 0.0574/0.1025/0.0842 都很小）；(c) 语义富集：Fade 相对偏背景（1.026×）、偏弱于几何（0.959×）与动态（0.897×），数值接近 1——只能读作弱偏好趋势。

![图 4 定性分支归因（patch-wise occlusion）](assets/fig4_attribution.png)

> 读者看什么：上排 PAIR、下排 PAIR-only 的空间证据热图；Stable 响应更广更连续，Conflict/Fade 更局部；fused map 是路由加权组合。这是**定性**可视化，无定量标注协议、无跨场景统计，不能单独支撑强机制结论。

> 审稿人提示：Table IV 与 Fig.3 合起来支持"路由非静态"的方向，但全模型 PAIR 的偏移量（$\Delta\omega\approx0.01$–0.03）明显小于 PAIR-only（最高 0.09）；且作者明确声明语义富集差异"small in magnitude""preference trends rather than one-to-one correspondence"。因此 C4 更适合定为"部分支撑"。

### 3.4 证据没有覆盖什么

- **C5 完全缺少消融**：没有去掉 self-anchored prior（或换成随机 prior / 固定均匀 $q$）的对照，无法知道 $\mathcal{L}_{pol}$ 对指标或对语义分工到底贡献多少；也没有验证 $\omega$ 与人工极性定义的一致性。
- **C2/C4 缺少效应量与逐指标原始 CI**：Table II(b) 用"显著项计数"摘要替代逐指标 $\Delta$ 与 CI 数值，读者无法判断 0.005 的 DAC-P 变化在场景层面的实际经验意义；多分组多指标显著性检验未做多重比较校正（原文未提及）。
- **C3 的负向结果未被进一步分解**：为什么 PAIR 会提高 EP 并压低安全/合规/舒适？原文只有"progress-oriented planning behavior"的解释，没有控制变量实验（例如把极性专家数量、FiLM 强度、训练阶段分别关掉）来定位原因。
- **没有闭环/实车验证**：作者自认只做前视输入 + 开环（nuScenes）+ 伪闭环（NAVSIM V2），"是否在反应式闭环仿真中持续"留作 future work。
- **没有训练随机性方差**：bootstrap 重采样的是评测样本（场景/token），不覆盖不同初始化/训练 seed 的波动；在绝对差 0.001–0.01 量级上，训练方差可能吞没"显著"项（原文未报告多 seed）。

---

## 4. 文献定位与学术版图

> 检索范围：围绕"潜在 CoT 世界建模 / 视觉-时空 CoT / 几何基础模型监督 / 矢量化显式场景约束"四个问题，用网络检索并打开核对了下列来源的 arXiv 页面（详见附录 C）；未能打开的条目明确标注。

### 4.1 与主流路线的关系

本文延续的是 **latent world-state reasoning for driving VLA** 路线：以 LaST-VLA（arXiv:2603.01928）的潜时空 CoT 与双特征对齐为直接宿主——LaST-VLA 用 3D 基础模型几何约束 + 世界模型动态预见把潜 CoT "物理接地"，在 NAVSIM v1/v2 上报告 SOTA；PAIR 在其上补「动态-几何交互 + ego 条件极性路由」。同一路线的 **LCDrive**（arXiv:2512.10226）把 CoT 表达为 action-proposal tokens 与 world-model tokens 并做闭环 RL；**FutureSightDrive**（arXiv:2505.17685）用视觉时空 CoT 生成未来帧；PAIR 的差异在于不生成图像/文本，而是在隐空间里显式算交互 trend 与极性分解。

### 4.2 竞争或反对路线

- **视觉显著度/聚焦路线**（论文引用 FocusVLA [40]；本次未检索到其独立 arXiv 页面）：通过筛选/抑制视觉 token 提升效率，隐含假设"任务相关=视觉显著"；本文用驾驶场景中"显著动态体可能是要避开的冲突、低显著几何却是必须遵守的约束"反驳该假设。这是问题动机上的竞争，但缺少同 benchmark 的直接对照实验（本文没有复现 FocusVLA 做对比）。
- **显式实例级规划约束路线**：VAD（arXiv:2303.12077，ICCV 2023）用矢量化智能体/地图约束提升规划安全并提速；PAIR 与之思想同源（显式 ego-scene 关系），但作用对象是 VLA 潜 token，两者没有在同一协议下比较。
- **反对/警示证据**：本文自己的 NAVSIM V2 结果（C3）就是对"极性路由总体更优"这一期待的**内部反证**；外部文献中未检索到直接质疑 PAIR 或对 P AIR 的直接支持（当前未检索到明确反对或支持证据）。

### 4.3 相关论文表

| 文献 | 作者 / 年份 | 直接链接 | 与本文的具体关系 | 在本报告中的用途 |
|---|---|---|---|---|
| LaST-VLA | Y. Luo 等 / 2026 | https://arxiv.org/abs/2603.01928 | 本文宿主框架（潜时空 CoT + 双特征对齐） | 说明 C1/C2 的"LWS 起点"来源与继承关系 |
| Latent-CoT-Drive (LCDrive) | S. Tan 等 / 2025（CVPR 2026） | https://arxiv.org/abs/2512.10226 | 潜 CoT 世界建模 + 闭环 RL 的平行路线 | 定位 C1/C3 的潜推理主线 |
| FutureSightDrive | S. Zeng 等 / 2025（NeurIPS 2025 Spotlight） | https://arxiv.org/abs/2505.17685 | 视觉时空 CoT（生成未来帧）的竞争实现 | 说明"视觉 CoT vs 隐交互 token"的两条路径 |
| VGGT | J. Wang 等 / 2025（CVPR 2025） | https://arxiv.org/abs/2503.11651 | 论文使用的几何外部教师（约束 Geo Adapter） | 核对 2.1/2.4 中几何监督来源与前提 |
| VAD | B. Jiang 等 / 2023（ICCV 2023） | https://arxiv.org/abs/2303.12077 | 矢量化 ego-scene 显式约束的经典路线 | 4.2 路线对照与 4.3 相关表 |

---

## 5. 严肃反驳与系统性质疑

### 5.1 核心假设层面的质疑（绑定 C1/C5/C6）

- **「ego 条件化」依赖的 maneuver intention / context 输入**：Fig. 1 的 Ego State 明确包含 `maneuver_id` 与 `context_id`，$e_{ego}$ 由这些量编码。但论文没有说明：在无高精导航/无人工意图的真实部署中，intention 如何获得？如果 inference 时意图缺失或噪声大，PAIR 的条件化优势是否还存在（原文未提及）。这是会直接改变"工程可用性"结论的假设。
- **「极性」语义的先验是人为设计的**：$r_S,r_C,r_F$ 三个公式由作者手工写定，且只用 detached 的自我一致性做软监督，没有任何人工极性标注或外部验证。若这些公式本身偏离真实规划语义（例如 $r_C=-a_l+\mathrm{ReLU}(d_a)+\frac12(1-\bar c)$ 把"低对齐"直接当高冲突），训练出的"专家分工"可能只是**公式定义的自我循环**，不能证明专家学到了物理上有意义的 Stable/Conflict/Fade（C5、C4）。
- **「结构化交互是 implicit fusion 的可行替代」的上位主张**（C6）：论文的 Baseline 是自身框架内的简单变体，不是强外部方法（如显式闭环规划器、基于占据/矢量地图的 planner），因此"替代 implicit attention"的外部有效性未被检验。

### 5.2 理论推导与理论主张的边界（绑定 C2/C4）

- 没有理论定理或保证；所有"极性路由带来 scene-dependent gains"都是实验归纳。Table II(b) 的显著性依赖配对 bootstrap + 多场景分层，但**没有做多重比较校正**（原文未提及），在 16 指标 × 多分层下，"若干显著改善"存在假阳性风险。
- **相对基线的真实位置被弱化**：摘要与结论强调"relative to exposing latent world states alone，explicit interaction recovers most of the degradation"，但 Table II(a) 与 II(b) 显示相对 Baseline 仍有 Trajectory 33 处 / DAC 26 处显著退化（PAIR），PAIR-only 也有 Trajectory 15 / DAC 29 / Comfort 10 退化。作者在结论中承认"closing this gap remains open"，但摘要的措辞容易被读成"修复了退化"。
- 路由偏移的量级问题：全模型 PAIR 在 Stop-and-Go 的 $\Delta\omega_S=-0.0223$、$\Delta\omega_C=+0.0255$，在 Risk-High 只有 ±0.01——这是否超出训练随机性/场景噪声的波动范围？论文没有报告多次训练 seed 的 $\omega$ 方差，难以排除"浅层统计波动"。

### 5.3 工程实现与实际适用性（绑定 C3/C6）

- **跨域退化**：NAVSIM V2 上 PAIR 让 Score 从 0.1895 降到 0.1785（-0.011，ZS）与 0.2370→0.2262（FT），尽管 EP 显著上升。对工程落地而言，"更激进、更不舒适/更不安全"的 planner 很难接受；且安全指标（NFC/TTC）显著退化，与"驾驶部署"目标直接冲突。
- **计算与实时性**：原文没有报告参数量、FLOPs、延迟、显存。PAIR 在 $H_{dyn}$ 的 36 token 与 $H_{geo}$ 12 token 上做 3 组 cross-attention、trend MLP（展平 7 组 token × 维度）、三专家 MLP 与 FiLM——在车载实时上是否可行未知；且整个 VLA backbone（含 VGGT 教师只在训练期）的部署成本未评估。
- **传感器边界**：只使用前视相机，与现大量多传感器（环视、激光雷达、4D 雷达）的量产方案相比，几何约束依赖 VGGT 教师的伪标签式对齐，在恶劣天气/夜间/强遮挡下是否能稳定提供几何 token——原文没有鲁棒性实验（5.3）。

### 5.4 整体理论体系的稳健性（绑定 C1–C4）

- **更简单的替代解释**：PAIR 的增益会不会主要来自「增加了一个跨 horizon 的残差交互模块 + 参数匹配的 trend MLP」，而不是「极性分解」本身？论文的 Single 变体已经用通用交互 MLP 做了对照：在 nuScenes 上 PAIR 相对 Single 的增益确实显著但幅度很小（DAC-P +0.0005），而 NAVSIM 上 PAIR 明显更差（Score -0.011/-0.0108）。这提示极性三专家在跨域时反而更像一个**不稳定的额外自由度**。
- **分支机制可能是参数化变体**：Fig. 3(c) 的语义富集值在 0.897–1.087 之间，接近均匀；Fig. 3(b) 的相对倍率建立在很小的绝对支持值上（0.0574–0.1025）。结合 Table IV 的微小 $\Delta\omega$，目前更稳妥的解释是「PAIR 学到了弱的三支路分化」而非作者期望的强类型化；作者自己也说只是 preference trend。
- **$H_{int}$ 瓶颈的双刃剑**：Single-only / PAIR-only 相对完整潜状态的比较显示，只暴露 $H_{int}$ 能提升域内轨迹精度但增加加加速度（comfort 退化），在 NAVSIM 上又更偏向 Ego Progress——说明"瓶颈化"本身有系统性的速度-安全权衡，这不是极性模块的专属贡献。

---

## 6. 参考实现

### 6.1 框架选择与实现范围

**框架判定**：核心机制是神经网络模块（cross-attention、时间差分特征、三专家 soft routing、FiLM、token pooling、可微损失），按 §8.1 必须用 **PyTorch 2.x**；不使用深度学习框架无法复现。实现深度：**核心模块 + 接口完整实现**（可前向/反向跑通）。

**复现资产状态**：论文未提供官方代码/权重链接；数据（nuScenes、NAVSIM V2）公开但需要自有训练管线（含 VLA backbone 与 VGGT 教师）；本报告的实现只覆盖 **PAIR 模块自身 + 训练期 prior/L_pol + 辅助正则的最小实现**，不包含 VLA backbone、adapter、数据加载与三阶段 SFT 训练代码。当前状态是**最小实现可跑通**（见 6.3 实测输出），不是"数值对齐论文"。

**实现中必须注明的假设（论文未给出细节）**：
1. 原文 OCR 版对 $I_\tau$ 的公式重复出现两次，按「$I_\tau=H^\tau_{dyn}+A_\tau+f_{rel}(H^\tau_{dyn}+A_\tau)$」实现；
2. 标量特征具体来自"ego-interaction 余弦相似度、两两跨 horizon 余弦相似度、归一化 L2 幅值"，但未给维度定义；实现取 3+3+3=9 维，ego 对齐度用 mean-pool 后 $I_\tau$ 与 ego 投影余弦；
3. token pooling 未给结构，实现为 `Linear(d, L_int*d)` + reshape（可按论文替换为 attention pool）；
4. 辅助正则（branch utilization / expert separation / routing sharpness / token diversity）未给公式与权重，实现给出最小合理版本，权重可配置；
5. 总训练损失（轨迹损失的加权方式）与三阶段学习率细节未给，未在本实现中强求。

### 6.2 代码

完整可运行文件：同目录 `pair_reference.py`（约 350 行，含演示入口 `_demo()`）。以下为核心模块节选（完整版含 `HorizonCrossInteraction`、`TrendFeatureBuilder`、`SelfAnchoredPolarityPrior`、`polarity_consistency_loss`、`auxiliary_regularizers`、`PAIRModule`）：

```python
class PolarityRouting(nn.Module):
    """三极性专家 + soft routing gate + residual/FiLM + token pooling。"""
    def __init__(self, cfg: PAIRConfig) -> None:
        super().__init__()
        in_dim = 2 * cfg.d_model
        self.experts = nn.ModuleList([
            nn.Sequential(nn.Linear(in_dim, cfg.hidden), nn.GELU(),
                          nn.Linear(cfg.hidden, cfg.d_model))
            for _ in range(cfg.n_polarities)])
        self.gate = nn.Linear(in_dim, cfg.n_polarities)
        self.fuse = nn.Sequential(nn.Linear(cfg.d_model, cfg.d_model), nn.GELU(),
                                  nn.Linear(cfg.d_model, cfg.d_model))
        self.film = nn.Linear(cfg.d_ego, 2 * cfg.d_model)
        self.pool = nn.Linear(cfg.d_model, cfg.n_int_tokens * cfg.d_model)

    def forward(self, x_pair, ego):
        expert_outs = [expert(x_pair) for expert in self.experts]
        omega = F.softmax(self.gate(x_pair), dim=-1)
        stacked = torch.stack(expert_outs, dim=1)
        z_mix = (omega.unsqueeze(-1) * stacked).sum(dim=1)
        residual = z_mix + self.fuse(z_mix)
        gamma, beta = self.film(ego).chunk(2, dim=-1)
        z_tilde = gamma * residual + beta
        tokens = self.pool(z_tilde).view(
            z_tilde.shape[0], self.cfg.n_int_tokens, self.cfg.d_model)
        return tokens, omega, expert_outs


@torch.no_grad()
def polarity_prior(sf):
    a_bar = (sf["a_s"] + sf["a_m"] + sf["a_l"]) / 3.0
    c_bar = (sf["c_sm"] + sf["c_ml"]) / 2.0
    d_a = sf["a_l"] - sf["a_s"]
    d_m = (sf["m_s"] - sf["m_l"]) / (sf["m_s"].abs() + 1e-6)
    r_s = a_bar + c_bar - d_a.abs() - d_m.abs()
    r_c = -sf["a_l"] + F.relu(d_a) + 0.5 * (1.0 - c_bar)
    r_f = d_m + 0.5 * (sf["c_sm"] - sf["c_ml"])
    q = F.softmax(torch.tanh(torch.stack([r_s, r_c, r_f], -1)) / 0.5, dim=-1)
    entropy = -(q * q.clamp_min(1e-6).log()).sum(dim=-1)
    kappa = (1.0 - entropy / torch.log(torch.tensor(3.0))).clamp(0.0, 1.0)
    return q, kappa


def polarity_consistency_loss(q, omega, kappa, eps=1e-6):
    kl = (q * (q.clamp_min(eps).log() - omega.clamp_min(eps).log())).sum(dim=-1)
    return (kappa * kl).sum() / (kappa.sum() + eps)
```

### 6.3 运行说明

**依赖**：Python 3.12 + PyTorch 2.x（CPU 即可；本机用 `uv run --with torch` 隔离环境，实测 torch 2.16.0+cpu）。

**命令**：

```bash
uv run --with torch python content/papers/arXiv_2612.40282/pair_reference.py
```

**实测结果（2026-12-28 运行）**：`PAIR demo OK`，小尺寸配置（`d_model=32, d_geo=24, d_ego=16, n_dyn=6, n_geo=4, n_int_tokens=4, n_heads=2`）batch=2 前向输出 `h_int (2,4,32)`，`omega`/`q` 归一化到 1、`kappa` 在 (0,1) 内，`loss_pol=0.2914`、`loss_aux=0.0114`；反向传播完成且 `h_dyn.grad` 有限；参数量 53,979（小配置）。这说明**模块接口、prior 计算与损失可微链路可跑通**；它不等于复现论文指标（缺 backbone、数据与训练细节）。

---

## 7. 最终判断与边界

### 7.1 真正的新意

- **实质性机制改变**：把 ego 条件化从"弱提示/隐式注意力"提升为一个**显式的跨 horizon 动态-几何交互 + 极性分解**模块（C1/C2），并且用自锚定先验把路由语义做成可检查的半监督约束（C5）；在"潜世界状态 VLA"这条线上，这个模块化拆分（LWS→EgoFiLM→Single→PAIR）本身是有价值的分析工具。
- **被包装得强于实际的部分**：摘要的 "recovers most of the trajectory and compliance degradation" 容易让读者以为相对 Baseline 也修复了，但 Table II(a) 与 II(b) 显示相对 Baseline 仍有大量轨迹/DAC 退化（C1/C6）；"极性路由"带来的稳态增益在 nuScenes 是小幅且高度场景依赖的，在 NAVSIM V2 则是总体负向（C2/C3）。

### 7.2 决策性问题（只引用 Claim ID）

1. C1 / C6：相对 Baseline 的轨迹与 DAC 退化未修复，这个框架在开环指标上仍不是"更好"，只是"比 LWS 少差一点"。
2. C3：NAVSIM V2 上 Score 显著下降，EP 上升只在"更激进"意义上成立，安全/舒适/合规均受挤压。
3. C4 / C5：极性语义的分化证据偏弱（绝对支持值小、偏移量小），且缺少 prior/KL 的因果消融——目前无法确认"极性"到底是有效机制还是可解释性叙事。
4. C2：小效应量的统计显著性没有多 seed 方差或效应量置信区间支撑，工程意义存疑。

### 7.3 是否值得精读或验证

- **阅读建议**：**值得精读**（方法设计、消融协议与"如实报告负结果"的写作都值得看），但**不值得当作"已验证优于 Baseline 的方案"来读**。
- **复现/验证建议**：**暂不建议完整复现**（缺官方代码、缺 VLA backbone/训练细节、缺三阶段训练与数据管线）；若要做最小验证，先做 C1/C2 的受控消融复刻。
- **最小判别路径**：在同一 nuScenes 分层协议下，复现「LWS / EgoFiLM / Single / PAIR / PAIR-only」五组，固定数据与训练 seed（至少 3 个 seed），只报告 ADE/L2_3/DAC-P 与 Coll.-A 的效应量 + 多 seed 置信区间；同时做一个「去掉 $\mathcal{L}_{pol}$ / 随机 prior」的第六组来判定 C5。
- **最适合的使用场景**：需要显式 ego-scene 交互表示、可解释路由分析的研究型 VLA 规划器；**当前不应外推到**：实时车载部署、闭环交互、多传感器（激光/雷达）场景、需要安全优先的规划（C3 显示安全指标退化）。

### 7.4 下一步建议

1. 用统一实验补 C5 消融（no-prior / random-prior / fixed-uniform），确认极性锚定是否真的起作用；
2. 报告多 seed 方差与逐指标效应量，替代只列"显著项计数"；
3. 在反应式闭环仿真（例如 CARLA/NAVSIM 闭环）验证"progress-oriented tendency"是否持续，并补实时性/复杂度报告；
4. 若把 PAIR 用于多传感器场景，需要重新验证 $H_{geo}$ 的 VGGT 监督在夜间/恶劣天气下的稳定性（当前仅前视）。

---

## 附录 A：完整证据与结果

### A.1 nuScenes Table II(a) 全列（原文转录）

| Model | ADE↓ | FDE↓ | L2_1↓ | L2_2↓ | L2_3↓ | DAC-P↑ | DAC-T↑ | DAC-E↑ | Coll.-A↓ | Coll.-V↓ | Coll.-VRU↓ | min-TTC↑ | Acc μ↓ | Acc.max↓ | Jerk μ↓ | Jerk.max↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline | 0.774 | 1.722 | 0.273 | 0.813 | 1.721 | 0.9980 | 0.9904 | 0.9904 | 0.0364 | 0.0268 | 0.0096 | 4.901 | 0.699 | 1.275 | 1.839 | 3.222 |
| LWS | 0.792 | 1.763 | 0.276 | 0.832 | 1.763 | 0.9960 | 0.9839 | 0.9842 | 0.0330 | 0.0233 | 0.0096 | 4.898 | 0.664 | 1.244 | 1.845 | 3.227 |
| EgoFiLM | 0.795 | 1.777 | 0.277 | 0.832 | 1.776 | 0.9960 | 0.9833 | 0.9837 | 0.0332 | 0.0240 | 0.0092 | 4.904 | 0.650 | 1.228 | 1.837 | 3.214 |
| Single | 0.788 | 1.758 | 0.274 | 0.827 | 1.757 | 0.9958 | 0.9831 | 0.9833 | 0.0338 | 0.0242 | 0.0096 | 4.903 | 0.660 | 1.242 | 1.848 | 3.237 |
| Single-only | 0.780 | 1.742 | 0.271 | 0.817 | 1.741 | 0.9965 | 0.9857 | 0.9859 | 0.0321 | 0.0231 | 0.0090 | 4.906 | 0.674 | 1.258 | 1.852 | 3.245 |
| PAIR† | 0.787 | 1.760 | 0.273 | 0.826 | 1.759 | 0.9963 | 0.9844 | 0.9846 | 0.0338 | 0.0244 | 0.0094 | 4.896 | 0.669 | 1.248 | 1.843 | 3.229 |
| PAIR-only† | 0.775 | 1.729 | 0.270 | 0.813 | 1.729 | 0.9964 | 0.9844 | 0.9848 | 0.0323 | 0.0227 | 0.0096 | 4.913 | 0.681 | 1.267 | 1.854 | 3.244 |

### A.2 Table II(b) 场景分层 bootstrap 显著性汇总（原文文字表摘要）

| 对比（Main vs Ref.） | Overall | Stop-and-Go | Interaction-High | Risk-High | 其他显著改善 | 显著退化 |
|---|---|---|---|---|---|---|
| LWS (Baseline) | Acc μ,max | Coll.-A/V | Coll.-A/V, Acc μ,max | Acc μ | 交叉分层安全收益 | 轨迹 (37), DAC (25) |
| EgoFiLM (LWS) | Acc μ,max, Jerk μ,max | L2_1,2, Acc/Jerk μ,max | Acc/Jerk μ,max | L2_2, Coll.-A, Acc μ,max | 短期/舒适收益 | 轨迹 (7) |
| Single (EgoFiLM) | ADE/FDE, L2_1/2/3 | — | ADE/FDE, L2_1/2/3 | — | 其他分层轨迹收益 | Comfort (39), DAC-P (1) |
| PAIR (Single) | DAC-P | ADE, L2_1,2 | — | — | 交叉分层 DAC/L2 收益 | Comfort (15) |
| PAIR-only (Single-only) | — | ADE/FDE, L2_1/2/3 | — | Coll.-V, min-TTC | 其他分层轨迹收益 | Comfort (22) |
| Single-only (Single) | ADE/FDE, L2_1/2/3, DAC P/T/E | — | L2_1, DAC-P | L2_1, Coll.-A | 其他分层轨迹/合规收益 | Comfort (27), L2_1 (1) |
| PAIR-only (PAIR) | ADE/FDE, L2_1/2/3, min-TTC | — | ADE/FDE, L2_1/2/3, min-TTC | min-TTC | 其他分层轨迹/TTC 收益 | Comfort (36) |
| PAIR† (Baseline) | Acc μ,max | Coll.-A/V, Acc μ,max | Coll.-A/V, Acc μ,max | Acc μ | 其他分层安全/舒适收益 | 轨迹 (33), DAC (26) |
| PAIR-only† (Baseline) | Coll.-A/V, Acc μ | Coll.-A/V, min-TTC | Coll.-A/V, Acc μ | Coll.-A/V, min-TTC | 其他分层安全/轨迹收益 | 轨迹 (15), DAC (29), Comfort (10) |

> 注：原文 Table II(b) 用 "sig. gains / sig. degradations + 括号内项数" 表达，未给逐指标数值 CI；以上为忠实转录的摘要结构（具体指标对见原文该表）。

### A.3 NAVSIM V2 Table III（Score 与子指标显著性方向，原文转录摘要）

| Main (Ref.) | 协议 | Score | Sig. | EP | NFC | TTC | DAC | DDC | TLC | LK | HC | 2F-EC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline | ZS / FT | 0.1979 / 0.2022 | - | - | - | - | - | - | - | - | - | - |
| LWS (Baseline) | ZS / FT | 0.1571 / 0.1665 | ✗ / ✗ | ✗ / ○ | ✗ / ✗ | ✗ / ✗ | ✗ / ✗ | ✗ / ✗ | - / ✗ | - / ✗ | ✗ / ✗ | ○ / ○ |
| EgoFiLM (LWS) | ZS / FT | 0.1708 / 0.2336 | ○ / ○ | ○ / ○ | ○ / ○ | ○ / ○ | ○ / ○ | ○ / ○ | - / - | - / - | ○ / ○ | ✗ / ○ |
| Single (EgoFiLM) | ZS / FT | 0.1895 / 0.2370 | ○ / - | ✗ / ✗ | - / - | ○ / - | ○ / - | - / - | - / - | ○ / - | ○ / ✗ | ○ / ✗ |
| PAIR (Single) | ZS / FT | 0.1785 / 0.2262 | ✗ / ✗ | ○ / ○ | ✗ / ✗ | ✗ / ✗ | - / ✗ | - / ✗ | - / - | - / - | ✗ / ✗ | ✗ / - |
| PAIR-only (Single-only) | ZS / FT | 0.1774 / 0.2257 | - / ✗ | ○ / ○ | - / ✗ | ✗ / ✗ | - / ✗ | - / ✗ | - / - | - / ✗ | ✗ / ✗ | ○ / ✗ |
| Single-only (Single) | ZS / FT | 0.1878 / 0.2331 | ✗ / - | ○ / ○ | ✗ / ✗ | ✗ / ✗ | ✗ / ✗ | ✗ / ✗ | - / - | - / - | ✗ / - | ✗ / ○ |
| PAIR-only (PAIR) | ZS / FT | 0.1774 / 0.2257 | ✗ / ✗ | ○ / ○ | - / ✗ | - / - | ✗ / ✗ | ✗ / ✗ | - / - | ✗ / ✗ | ✗ / ✗ | ✗ / - |
| PAIR† (Baseline) | ZS / FT | 0.1785 / 0.2262 | ✗ / - | ✗ / ○ | ✗ / ✗ | ✗ / - | ✗ / - | ✗ / ✗ | - / ✗ | - / ✗ | ○ / ○ | ○ / ○ |
| PAIR-only† (Baseline) | ZS / FT | 0.1774 / 0.2257 | ✗ / - | ○ / ○ | ✗ / ✗ | ✗ / - | ✗ / - | ✗ / ✗ | - / - | ✗ / ✗ | ✗ / ○ | ✗ / ○ |

> 说明：○ = 相对 Ref. 显著改善；✗ = 显著退化；- = 无显著差异（原文图注）；ZS = zero-shot，FT = fine-tuning；† 表示作者提出的模型。Table III 完整子指标数值（原表以方向符号为主）见原文 PDF 第 5 页。

### A.4 表 I 消融变体（原文转录）

| Variant | Ego | D-G Int. | Polarity | Planner Latents |
|---|---|---|---|---|
| Baseline | - | - | - | - |
| LWS | - | - | - | $H_{dyn}, H_{geo}$ |
| EgoFiLM | ✓ | - | - | $H_{dyn}, H_{geo}, H_{int}$ |
| Single | ✓ | ✓ | - | $H_{dyn}, H_{geo}, H_{int}$ |
| Single-only | ✓ | ✓ | - | $H_{int}$ |
| PAIR | ✓ | ✓ | ✓ | $H_{dyn}, H_{geo}, H_{int}$ |
| PAIR-only | ✓ | ✓ | ✓ | $H_{int}$ |

### A.5 Fig. 3 语义分析数值（原文转录）

Visual sensitivity：Support（Stable 0.0574 / Conflict 0.1025 / Fade 0.0842），Relative（1.00× / 1.79× / 1.47×）。
Semantic enrichment：Geometry（0.982 / 0.981 / 0.959）、Dynamic（1.087 / 1.005 / 0.897）、Background（0.999 / 1.008 / 1.026）。

## 附录 B：推导、算法、协议与实现细节

### B.1 训练与评测协议（原文 Sec. IV-A）

- 三阶段 SFT：Stage 1 学动态/几何潜状态；Stage 2 优化交互模块（适用时）；Stage 3 轨迹生成；每阶段 2 epoch，AdamW lr $1\times10^{-5}$，BF16，自适应损失加权。
- nuScenes：官方 val split，按主类别（Straight/Easy、Turn/Curved、Lane Change/Merge、Stop-and-Go Traffic、Other/Complex）+ interaction High/Low + risk High/Low 分层，并有交叉分层子集。
- NAVSIM V2：官方 pseudo-closed-loop protocol，zero-shot 与轻量目标域微调（FT）两协议。
- 统计：配对 bootstrap 10,000 次重采样 + 95% CI；nuScenes 为 scene-level cluster bootstrap（同场景内保留模型配对预测）；NAVSIM 为 matched token-level paired bootstrap。

### B.2 算法流程（PAIR 前向）

1. 输入 $H_{dyn}\in\mathbb{R}^{36\times d}$ 拆成 short/mid/long 各 12 token，$H_{geo}\in\mathbb{R}^{12\times d}$，$e_{ego}\in\mathbb{R}^{64}$；
2. 对每个 horizon：$A_\tau=\mathrm{MHA}(Q=H^\tau_{dyn}, K=V=H_{geo})$，$I_\tau = H^\tau_{dyn}+A_\tau + f_{rel}(H^\tau_{dyn}+A_\tau)$；
3. $\Delta_1=I_m-I_s,\ \Delta_2=I_l-I_m,\ \Delta_g=I_l-I_s,\ \Delta_c=\Delta_2-\Delta_1$；标量特征（9 维，按本文实现假设）；
4. $z_t=f_{trend}([I_s,I_m,I_l,\Delta_1,\Delta_2,\Delta_g,\Delta_c,\mathrm{scalar}])$，$z_{sc}=f_{scalar}(\mathrm{scalar})$，$x_{PAIR}=[z_t; z_{sc}]$；
5. $z_p=f_p(x_{PAIR})$（3 个专家），$\omega=\mathrm{softmax}(\mathrm{gate}(x_{PAIR}))$，$z_{mix}=\sum_p \omega_p z_p$；
6. $\tilde z=\mathrm{FiLM}(z_{mix}+f_{fuse}(z_{mix}),e_{ego})$，$H_{int}=\mathrm{TokenPool}(\tilde z)$（长度 $L_{int}$）；
7. 训练期（detach）：$q=\mathrm{softmax}(\tanh([r_S,r_C,r_F])/T_p)$，$\kappa=1-\mathcal{H}(q)/\log3$，$\mathcal{L}_{pol}=\sum \kappa D_{KL}(q\|\omega)/(\sum\kappa+\epsilon)$；另加辅助正则（权重原文未给）。

### B.3 实现假设与对照（对应 `pair_reference.py`）

- `HorizonCrossInteraction`：$f_{rel}$ 实现为 `LayerNorm → Linear → GELU → Linear` 残差细化；`n_heads=4` 可配；
- `TrendFeatureBuilder`：标量 9 维 = 3 个 ego 余弦（$a_s,a_m,a_l$）+ 3 个两两跨 horizon 余弦（$c_{sm},c_{ml},c_{sl}$）+ 3 个 mean-pool 后的归一化 $L_2$ 幅值（$m_s,m_m,m_l$）；
- `SelfAnchoredPolarityPrior`：严格按原文 $r_S,r_C,r_F$ 三式；$d_m=(m_s-m_l)/(|m_s|+\epsilon)$，$\bar c=(c_{sm}+c_{ml})/2$（原文未明确 $\bar c$ 是否含 $c_{sl}$，本实现取相邻两项均值并在 6.1 标注）；
- 辅助正则：平衡（mean omega 与均匀分布的平方误差）、专家分离（专家输出两两余弦和）、路由锐度（归一化熵）、token 多样性（归一化 $H_{int}$ Gram 矩阵非对角均值）；权重默认 $10^{-2}$ 可配——**这些权重只影响本实现 demo，不是论文数值**；
- 验证边界：只验证了前向/反向可跑通与形状/数值有限性，未做论文数据上的训练对齐。

## 附录 C：本报告实际使用的外部文献

| 文献 | 直接链接 | 与本文的具体关系 | 在本报告中的用途 |
|---|---|---|---|
| LaST-VLA: Thinking in Latent Spatio-Temporal Space for Vision-Language-Action in Autonomous Driving (Y. Luo et al., 2026) | https://arxiv.org/abs/2603.01928 | 本文宿主框架（潜时空 CoT + 双特征对齐），论文引用 [39] | 说明 LWS/Single 的起点与继承；定位第 4 章主线 |
| Latent Chain-of-Thought World Modeling for End-to-End Driving (S. Tan et al., 2025; CVPR 2026) | https://arxiv.org/abs/2512.10226 | 潜 CoT 世界建模 + 闭环 RL 的平行工作（论文引用 [32]） | 第 1.4/4.1 节定位潜推理路线 |
| FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving (S. Zeng et al., 2025; NeurIPS 2025 Spotlight) | https://arxiv.org/abs/2505.17685 | 视觉时空 CoT（生成未来帧）的竞争实现（论文引用 [12]） | 第 1.4/4.1 节说明"视觉 CoT vs 隐交互 token"路线 |
| VGGT: Visual Geometry Grounded Transformer (J. Wang et al., 2025; CVPR 2025) | https://arxiv.org/abs/2503.11651 | 论文使用的几何外部教师（约束 Geo Adapter，论文引用 [41]） | 第 2.1 节与 2.4 节核对几何监督来源 |
| VAD: Vectorized Scene Representation for Efficient Autonomous Driving (B. Jiang et al., 2023; ICCV 2023) | https://arxiv.org/abs/2303.12077 | 矢量化 ego-scene 显式约束的经典工作（论文引用 [4]） | 第 4.2 节路线对照 |

> 未列入：FocusVLA（论文引用 [40]）在当前检索中未找到可核对的 arXiv 页面，正文 1.4/4.2 只按论文引用转述，不进入本表；EgoDyn-Bench [20] 等其余引用仅作为论文原文引述，未在本报告中作为独立外部证据使用。

## 附录 D：证据定位

| Claim | 原文位置 | 证据类型 | 报告使用位置 |
|---|---|---|---|
| C1 | Sec. III-A/III-B, Sec. IV-B；Table II(a)(b) | 受控消融 + 配对 bootstrap | 3.1/3.2/3.3；7.1/7.2 |
| C2 | Sec. IV-B；Table II(a)(b) | 受控消融 + 场景分层显著性摘要 | 3.1/3.2/3.3；5.2 |
| C3 | Sec. IV-C；Table III | 跨域伪闭环评测（ZS/FT）+ paired bootstrap | 3.1/3.2；5.3 |
| C4 | Sec. IV-D；Table IV；Fig. 3；Fig. 4 | 路由统计 + 遮挡敏感度 + 语义富集 | 3.1/3.3；5.2/5.4 |
| C5 | Sec. III-B2（公式 $r_S/r_C/r_F$, $q$, $\kappa$, $\mathcal{L}_{pol}$） | 方法设计（无消融/无标注对齐） | 3.1；5.1；7.3 |
| C6 | Abstract；Sec. V Conclusion | 上位总结主张 | 3.1；5.1/5.3；7.1 |
