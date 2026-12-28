# 面向 VLA 自动驾驶的极性感知交互路由

> 原文：Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving（arXiv:2612.40282v1 [cs.RO]，2026-12-24）
> 本文件为英文原文的中文翻译，底本为同目录完整转换底稿 `arXiv_2612.40282.md`；翻译日期 2026-12-28。公式、符号、方法/数据集/指标专有名词保留原文写法，参考文献保持原文不译。

Xin Li$^{1}$，Changmook Kang$^{1,2}$

**摘要** —— 视觉-语言-动作（Vision-Language-Action，VLA）模型为自动驾驶提供了统一的框架，但现有方法通常依赖隐式注意力（implicit attention）来融合潜在世界状态与自车运动（ego-motion）信息，而没有显式地建模它们之间与规划相关的交互。我们提出极性感知交互路由（Polarity-Aware Interactive Routing，PAIR），这是一个以自车状态为条件的交互模块：它建模多个未来时间跨度（horizon）上的动态–几何交互，并通过 Stable、Conflict、Fade 三个极性分支进行软路由，构造紧凑的、面向规划器的交互 token。我们将 PAIR 集成到一个潜推理（latent-reasoning）VLA 框架中，并在 nuScenes 与 NAVSIM V2 上使用配对 bootstrap 分析进行评估。相对于仅暴露潜在世界状态，显式的动态–几何交互建模在 nuScenes 上挽回了大部分轨迹与合规性退化；极性感知路由则在可行驶区域合规性以及 Stop-and-Go 与风险敏感分组上带来依赖场景的增益，代价是运动舒适性下降。在 NAVSIM V2 上，PAIR 在零样本（zero-shot）与微调（fine-tuned）两种协议下都能持续提升自车前进进度（ego progress），但牺牲了安全性、合规性与舒适性，并且相比通用交互建模并未提升总体分数。路由分析与遮挡分析表明，学到的分支并非静态混合：随着交互与风险增加，路由质量从 Stable 向 Conflict 转移，且各分支呈现不同的视觉敏感度与空间支持模式。这些结果表明，结构化的极性感知自车–场景交互是纯隐式融合的一种可行替代方案，其收益是依赖场景的，而不是均匀一致的。

### I. 引言

随着视觉-语言-动作（VLA）模型 [1] 的出现，具身智能在连接多模态感知、高层推理与物理动作生成方面取得了快速进展。自动驾驶是一个具有代表性的具身决策与控制任务，近期研究已从视觉-语言推理与分层规划 [2]、[3] 发展到面向规划的端到端框架 [4]–[6]。与此同时，多模态大模型 [7] 进一步推动了统一的场景理解、推理与规划 [8]–[10]。沿这一方向，许多研究引入思维链（Chain-of-Thought，CoT）[11] 来提升可解释性与规划能力，并将 CoT 从文本推理扩展到视觉或动力学导向的形式 [12]、[13]、几何感知推理 [14]、[15] 以及潜在世界状态建模 [16]–[18]。

然而，现有多数方法要么只关注未来视觉或动力学预测，要么依赖隐式注意力来融合不同来源的信息。仍存在一个核心缺口：自动驾驶仍然缺少一种显式机制，用于建模世界动力学、道路几何与自车运动如何相互作用以服务于规划。这一点尤其重要，因为 VLM/VLA 规划器可能过度依赖历史轨迹或文本先验，而对视觉观测的决策接地不足 [19]、[20]。此外，驾驶中的任务相关性与视觉显著性并不等价。与机器人操作中任务相关物体通常是要接近或交互的目标不同，驾驶中高度相关的动态智能体可能反而是需要规避的风险。与此同时，显著性较低的几何结构（例如车道边界与可行驶区域）提供了车辆应当持续遵循的稳定约束。近期分析还表明，以视觉为中心的基础模型仅凭视觉输入难以推断自车运动，需要显式的运动学信息才能保持物理一致性 [20]。这些观察说明，自车状态不应被当作弱辅助提示，也不应只是通过隐式注意力与视觉 token 融合。

为解决这一问题，我们提出面向 VLA 自动驾驶的极性感知交互路由（PAIR）。PAIR 是一个极性感知的自车–场景交互模块，它使潜在世界状态以自车运动与驾驶意图为条件，并通过三个隐式分支——Stable、Conflict 与 Fade——对交互信息进行路由。路由后的特征进一步被压缩为以自车为条件的交互 token，并注入到潜在 CoT 中，以改进交互感知的轨迹规划。除模块本身外，我们的受控变体还分离出了自车条件交互建模中真正对规划有贡献的组件，并且一并报告了极性分解不起作用的情况。我们将 PAIR 实例化在一个潜推理 VLA 框架中，在 nuScenes 上进行场景分层评估；进一步在 NAVSIM V2 上以零样本迁移与轻量目标域微调两种方式评估模型，以考察 PAIR 在不同数据分布下的行为及其跨域适应特性。实验结果表明，显式交互建模解释了相对于仅使用潜在世界状态的大部分提升，而极性感知路由在域内带来依赖场景的收益，并在跨域时使行为转向更大的自车前进进度，但相比通用交互建模并未提升 NAVSIM 总体分数。

$^{1}$人工智能系， $^{2}$电气工程系，汉阳大学（Hanyang University），首尔 04763，韩国。{fairylove,kcm0728}@hanyang.ac.kr（通讯作者：Changmook Kang。）

本文已投稿至 IEEE，可能被接收发表。版权可能未经通知而转移，届时本版本可能不再可访问。

---

![图 1](imgs/img_in_image_box_111_113_1109_527.jpg)

**图 1.** 所提出 VLA 的整体架构。动态适配器与几何适配器通过特征级对齐，将相应的潜在世界状态 token $H_{dyn}$ 与 $H_{geo}$ 接地。PAIR 以自车状态为条件对这些潜在世界状态进行条件化，生成极性感知的交互 token $H_{int}$，并将其注入潜在 CoT 用于轨迹生成。

### II. 相关工作

### A. 面向自动驾驶的 VLA

近期面向自动驾驶的 VLA 研究主要集中在两个方面：一是通过更丰富的语言、反事实、因果或时间监督来改进面向驾驶的推理 [21]–[24]；二是改进动作表示、感知–推理对齐以及基于世界模型的规划 [19]、[25]–[27]。这些工作共同推动了面向驾驶 VLA 的潜在世界状态推理，但它们仍缺少一种显式机制来建模动态与几何世界状态之间、以自车为条件的交互。

### B. VLA 中的潜在推理与世界建模

显式文本 CoT 可以提升推理能力，但会引入延迟，并且对具身决策并不总是有益。因而近期工作研究自适应 CoT 触发 [28]–[30]，或用紧凑的潜在推理 token 替代冗长的文本理由 [16]–[18]、[31]。在 VLA 与自动驾驶中，潜在推理已被连接到未来视觉意图预测、视觉时空 CoT、动力学 token、潜在世界建模、3D 空间先验、以物体为中心的时间建模以及分层认知规划 [12]–[15]、[32]–[36]。然而，这些方法主要关注自适应 CoT 使用、通用潜在思考、未来视觉想象或动力学预测，而较少关注将世界状态与自车状态之间的交互显式建模为与规划相关的推理表示。此外，文本推理在跨模态冲突下可能出现推理漂移 [37]，而可用于决策的潜在世界模型需要结构化几何、稳定的时间动力学、推理对齐以及自适应审议（adaptive deliberation）[38]。我们的方法则学习结构化的潜在动态与几何世界状态 [39]，并将其转换为与规划相关的、以自车为条件的交互 token。

### C. 自动驾驶中的自车条件交互

自车条件推理对自动驾驶至关重要，因为同一场景元素在不同的自车状态与导航意图下可能具有不同的规划语义。经典规划器已经展示了结构化自车–场景关系的优势，包括 VAD [4] 中的自车–智能体/自车–地图交互，以及 SparseAD [8] 中稀疏的以 query 为中心的智能体–地图表示。近期的驾驶 VLA 方法进一步通过因果推理 [23]、以自车/环境为中心的动力学 [13] 以及 FiLM 条件的自车自适应路由 [36] 来引入自车感知推理；同时，EgoDyn-Bench [20] 表明显式运动学信息对于物理一致的自车运动理解非常重要。然而，自动驾驶中的任务相关性并不等价于视觉显著性。Focus-VLA [40] 抑制任务无关的视觉 token，这在相关物体通常是要接近的目标的机器人操作中很有效。而在驾驶中，显著的动态智能体可能是需要规避的冲突，显著性更低的道路几何则提供了需要遵循的稳定约束。因此，top-K 选择或基于显著性的剪枝可能会移除低显著但规划关键的几何线索。PAIR 通过显式建模自车状态如何调制动态与几何潜在世界状态的规划语义，来弥补这一缺口。

### III. 方法

### A. VLA 框架与潜在世界状态

我们 VLA 框架的整体架构如图 1 所示。给定一张前视图像、一段语言提示（prompt）以及自车状态输入，VLA 主干形成一个

---

![图 2](imgs/img_in_image_box_117_106_589_631.jpg)

**图 2.** 所提出的 PAIR 模块总览。

结构化的潜在 CoT，其中包含动态与几何世界状态的隐藏 token，分别记为 Hdyn 与 Hgeo。

沿用 LaST-VLA [39] 的潜在世界状态表述，我们引入外部教师模型 VGGT [41] 来约束 Geo Adapter，从而为 $\mathbf{H}_{\mathrm{geo}}$ 提供特征级监督。对于动态世界状态隐藏 token $\mathbf{H}_{\mathrm{dyn}}$，Dyn Adapter 与从冻结 VLM 主干提取的视觉特征对齐。这种监督促使 $\mathbf{H}_{\mathrm{dyn}}$ 在短、中、长未来时间跨度上编码场景动力学。

PAIR 以 $\mathbf{H}_{\mathrm{dyn}}$、$\mathbf{H}_{\mathrm{geo}}$ 以及编码后的自车状态为输入，生成以自车为条件的交互 token $\mathbf{H}_{\mathrm{int}}$。最终的潜在 CoT 构造为 $[\mathbf{H}_{\mathrm{dyn}};\mathbf{H}_{\mathrm{geo}};\mathbf{H}_{\mathrm{int}}]$，随后用于轨迹生成。

### B. PAIR：极性感知交互路由

尽管潜在 CoT token 提供了驾驶世界状态的紧凑表示，但直接把它们输入语言模型仍在很大程度上依赖隐式注意力来整合自车状态与场景上下文。然而，注意力主要反映特征相关性，并不显式刻画交互相对于自车的时间语义。在驾驶场景中，同样显著的证据在预测时间跨度上可能具有非常不同的含义：它可能与自车运动保持相容、逐渐与预期机动动作发生冲突，或者逐渐失去其规划相关性。

为了显式建模这些差异，我们提出 PAIR，即极性感知交互路由模块。如图 2 所示，PAIR 将潜在世界状态分解为具有不同极性的交互表示，并进一步融合为以自车为条件的规划 token。PAIR 以动态潜在 token $H_{dyn}$、几何潜在 token $H_{geo}$ 以及自车嵌入 $e$ 为输入。自车嵌入由当前速度、加速度、机动意图与驾驶上下文编码得到。

1) 以自车为中心的交互推理：我们将动态潜在 token 拆分为短、中、长三个时间跨度组。对每个时间跨度 $\tau \in \{s, m, l\}$，PAIR 以动态 token 作为 query、几何 token 作为 key 与 value，执行动态–几何交叉交互。通过残差细化，得到各时间跨度特定的交互表示：$\mathbf{I}_{\tau} = \mathbf{H}_{\mathrm{dyn}}^{\tau} + \mathbf{A}_{\tau}$，以及 $\mathbf{I}_{\tau} = \mathbf{H}_{\mathrm{dyn}}^{\tau} + \mathbf{A}_{\tau} + f_{\mathrm{rel}}(\mathbf{I}_{\tau})$，其中 $\mathbf{I}_{\tau}$ 描述了不同未来时间跨度上时间动力学与空间几何之间的交互。

为了显式刻画这些交互如何随时间的演化，我们计算一阶与二阶时间差分特征：$\Delta_1 = \mathbf{I}_m - \mathbf{I}_s$、$\Delta_2 = \mathbf{I}_l - \mathbf{I}_m$、$\Delta_g = \mathbf{I}_l - \mathbf{I}_s$ 以及 $\Delta_c = \Delta_2 - \Delta_1$。这些项分别描述短到中、中到长、全局以及二阶时间交互变化。同时，我们由自车–交互余弦相似度、成对的跨时间跨度余弦相似度以及交互特征的归一化 $L_2$ 幅值构造标量特征。这些标量描述子分别显式刻画自车对齐度、跨时间跨度的时间一致性以及交互幅值。

随后我们将这些特征拼接为

$$
\mathbf{T}=[\mathbf{I}_{s},\mathbf{I}_{m},\mathbf{I}_{l},\Delta_{1},\Delta_{2},\Delta_{g},\Delta_{c},\text{ scalar - features }],
$$

并将其映射为高维趋势表示 $\mathbf{z}_t = f_{\text{trend}}(\mathbf{T})$。与此同时，标量特征通过一个轻量分支独立投影为 $\mathbf{z}_{sc} = f_{\text{scalar}}(\text{scalar\_features})$。然后两个表示被拼接，构造共享的极性路由表示 $\mathbf{x}_{\text{PAIR}} = [\mathbf{z}_t; \mathbf{z}_{sc}]$。

基于共享路由表示 $\mathbf{x}_{\text{PAIR}}$，三个极性专家与一个路由门控并行计算：$\mathbf{z}_p = f_p(\mathbf{x}_{\text{PAIR}})$，其中 $p \in \{\text{S(Stable)}, \text{C(Conflict)}, \text{F(Fade)}\}$。路由权重由 Softmax 得到：$\boldsymbol{\omega} = [\omega_{\text{S}}, \omega_{\text{C}}, \omega_{\text{F}}]$。三个极性特定的表示按权重软组合为 $\mathbf{z}_{\text{mix}} = \omega_{\text{S}}\mathbf{z}_{\text{S}} + \omega_{\text{C}}\mathbf{z}_{\text{C}} + \omega_{\text{F}}\mathbf{z}_{\text{F}}$。融合后的表示再经一个残差融合模块与自车条件 FiLM [42] 精炼，得到 $\tilde{\mathbf{z}} = \text{FiLM}(\mathbf{z}_{\text{mix}} + f_{\text{fuse}}(\mathbf{z}_{\text{mix}}), \mathbf{e})$。这使得同一场景–交互趋势在不同自车状态下获得不同的规划语义。

最后，我们使用一个可学习的 token 池化算子，将以自车为条件的交互表示映射为长度为 $L_{\mathrm{int}}$ 的紧凑规划器交互 token 集合 $\mathbf{H}_{\mathrm{int}}$。最终的潜在 CoT 序列构造为 $\mathbf{H}_{\mathrm{CoT}} = [\mathbf{H}_{\mathrm{dyn}}; \mathbf{H}_{\mathrm{geo}}; \mathbf{H}_{\mathrm{int}}]$。

2) 自锚定极性学习：由于独立初始化的专家本身并不天然对应 Stable、Conflict、Fade 语义，我们引入一种仅用于训练的极性先验，它由自车–时间描述子自身推导得到。由 scalar_features，我们得到平均自车对齐度 $\bar{a}$、平均时间一致性 $\bar{c}$、自车对齐度

---

在不同时间跨度上的退化 $d_{a}$，以及交互幅值的相对衰减 $d_{m}$。基于这些量，我们构造三个软极性分数：

$$
r_{\mathrm{S}}\ =\ \bar{a}+\bar{c}-|d_{a}|-|d_{m}|,
$$

$$
r_{\mathrm{C}}=-a_{l}+\operatorname{ReLU}(d_{a})+\frac{1}{2}(1-\bar{c}),
$$

$$
r_{\mathrm{F}}=d_{m}+\frac{1}{2}(c_{sm}-c_{ml}).
$$

由此定义的软极性先验为 $\mathbf{q} = \text{Softmax}(\tanh([r_S, r_C, r_F])/T_p)$，其中 $T_p$ 控制先验分布的锐度。重要的是，$\mathbf{q}$ 与梯度传播分离（detached），因此只作为语义路由锚点，而不是硬的极性分类器。

由于自推导先验本身也可能不确定，我们使用归一化熵估计其置信度：$\kappa = 1 - \mathcal{H}(\mathbf{q}) / \log 3$。学到的路由权重随后通过置信度加权的一致性目标与先验软对齐：$\mathcal{L}_{\mathrm{pol}} = \frac{\sum_{i} \kappa_i D_{\mathrm{KL}}(\mathbf{q}_i \|\boldsymbol{\omega}_i)}{\sum_{i} \kappa_i + \epsilon}$。因此，时间极性更清晰的交互会提供更强的语义监督，而语义不明确的交互仍主要由学到的软路由主导。

为了进一步防止路由坍塌（routing collapse）与专家坍塌（expert collapse），我们引入针对分支利用率、专家分离与路由锐度的辅助正则，同时保留弱的分支平衡目标与交互 token 多样性正则。这鼓励三个专家表示不同的、相对于自车的时间交互极性。Stable 分支表示那些与自车状态保持对齐、且在未来时间跨度上时间一致的交互；Conflict 分支表示那些逐渐变得与自车状态或预期机动动作不相容的交互；Fade 分支表示那些规划相关性随预测时间跨度逐渐下降的交互。

### IV. 实验

### A. 实验设置

1) 数据集与评测协议：我们在 nuScenes 与 NAVSIM V2 上评估规划性能。对于 nuScenes [43]，我们使用官方验证集划分，并进行场景分层评估。每个样本沿三个属性进行标注：主要驾驶类别、交互水平与风险水平。互斥的主要类别包括直行/简单、转弯/弯道、换道/汇入、Stop-and-Go 交通以及其他/复杂；交互水平与风险水平各分为 High 与 Low 两组。我们进一步通过将主要驾驶类别与交互水平相交，构造交叉分层子集，使来自不同分层维度的评估分组可以重叠。我们报告 ADE、FDE、1 s / 2 s / 3 s 的 L2 误差，以及可行驶区域合规性、基于碰撞与 TTC 的安全指标以及运动平滑度。

我们注意到，nuScenes 开环规划指标已知在某种程度上可仅由自车状态解释。因此，我们用场景分层分析与 NAVSIM V2 上的跨域评估来补充总体开环误差。对于 NAVSIM V2 [44]、[45]，我们遵循

<div style="text-align: center;">表 I</div>

<div style="text-align: center;">我们实验中使用的消融变体。</div>

| 变体 | Ego | D-G Int. | 极性 | 规划器潜变量 |
|---|---|---|---|---|
| Baseline | - | - | - | - |
| LWS | - | - | - | $H_{dyn}, H_{geo}$ |
| EgoFiLM | ✓ | - | - | $H_{dyn}, H_{geo}, H_{int}$ |
| Single | ✓ | ✓ | - | $H_{dyn}, H_{geo}, H_{int}$ |
| Single-only | ✓ | ✓ | - | $H_{int}$ |
| PAIR | ✓ | ✓ | ✓ | $H_{dyn}, H_{geo}, H_{int}$ |
| PAIR-only | ✓ | ✓ | ✓ | $H_{int}$ |

官方伪闭环（pseudo-closed-loop）评测协议，并在零样本迁移与轻量目标域微调两种方式下评估所有变体。

2) 消融变体：表 I 总结了各模型变体。LWS 只暴露动态与几何潜在世界状态；EgoFiLM 引入简单的自车条件调制；Single 进一步引入显式的动态–几何交互与时间趋势建模，同时用参数匹配的通用交互 MLP 替代极性特定专家与路由门控；PAIR 则在此设计上增加极性特定专家与软路由。Single-only 与 PAIR-only 只将得到的交互 token 暴露给规划器，从而在相同交互 token 瓶颈下，对通用交互表示与极性感知交互表示进行受控比较。

3) 训练细节：所有变体使用相同的三阶段监督微调（supervised fine-tuning）协议。阶段 1 学习动态与几何潜在状态；阶段 2 在适用时优化相应的交互模块；阶段 3 专注于轨迹生成。每个阶段训练 2 个 epoch，使用 AdamW，学习率为 $1 \times 10^{-5}$，精度 BF16。使用自适应损失加权来平衡跨阶段的潜在状态、交互与动作生成目标。

4) 统计评估：为评估性能差异的可靠性，我们进行 10,000 次重采样的配对 bootstrap 分析，并报告 95% 置信区间。对于 nuScenes，我们使用配对的场景级聚类 bootstrap（在每个场景内重采样，同时保留不同模型的配对预测）；对于 NAVSIM V2，我们在零样本与微调设置下使用相同评估样本上的匹配 token 级配对 bootstrap。

### B. nuScenes 评估

场景分层的 nuScenes 结果报告在表 II 中。已发表的 nuScenes 开环结果采用不同的评测协议，因此不同论文之间不能直接比较。我们据此将统计结论限制在下方的受控消融中——所有变体共享相同的数据、训练协议与评测代码。如表 II(a) 所示，Baseline 在整体轨迹精度与可行驶区域合规性上仍然很强，而 PAIR 提供了更均衡的性能画像。

---

<div style="text-align: center;">表 II</div>

<div style="text-align: center;">nuScenes 上的整体性能与场景分层 bootstrap 分析。</div>

<div style="text-align: center;">(a) 整体性能</div>

列分组：Trajectory Accuracy（ADE / FDE / L2_1–L2_3）、Compliance（DAC-P/T/E）、Safety（Coll.-A/V/VRU / min-TTC）、Comfort（Acc./Jerk. 的 μ 与 max）。

| Model | ADE $\downarrow$ | FDE $\downarrow$ | $L_{21}$ $\downarrow$ | $L_{22}$ $\downarrow$ | $L_{23}$ $\downarrow$ | DAC-P $\uparrow$ | DAC-T $\uparrow$ | DAC-E $\uparrow$ | Coll.-A $\downarrow$ | Coll.-V $\downarrow$ | Coll.-VRU $\downarrow$ | min-TTC $\uparrow$ | Acc. $\mu$ $\downarrow$ | Acc.max $\downarrow$ | Jerk. $\mu$ $\downarrow$ | Jerk.max $\downarrow$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline | 0.774 | 1.722 | 0.273 | 0.813 | 1.721 | 0.9980 | 0.9904 | 0.9904 | 0.0364 | 0.0268 | 0.0096 | 4.901 | 0.699 | 1.275 | 1.839 | 3.222 |
| LWS | 0.792 | 1.763 | 0.276 | 0.832 | 1.763 | 0.9960 | 0.9839 | 0.9842 | 0.0330 | 0.0233 | 0.0096 | 4.898 | 0.664 | 1.244 | 1.845 | 3.227 |
| EgoFiLM | 0.795 | 1.777 | 0.277 | 0.832 | 1.776 | 0.9960 | 0.9833 | 0.9837 | 0.0332 | 0.0240 | 0.0092 | 4.904 | 0.650 | 1.228 | 1.837 | 3.214 |
| Single | 0.788 | 1.758 | 0.274 | 0.827 | 1.757 | 0.9958 | 0.9831 | 0.9833 | 0.0338 | 0.0242 | 0.0096 | 4.903 | 0.660 | 1.242 | 1.848 | 3.237 |
| Single-only | 0.780 | 1.742 | 0.271 | 0.817 | 1.741 | 0.9965 | 0.9857 | 0.9859 | 0.0321 | 0.0231 | 0.0090 | 4.906 | 0.674 | 1.258 | 1.852 | 3.245 |
| PAIR $^{\dagger}$ | 0.787 | 1.760 | 0.273 | 0.826 | 1.759 | 0.9963 | 0.9844 | 0.9846 | 0.0338 | 0.0244 | 0.0094 | 4.896 | 0.669 | 1.248 | 1.843 | 3.229 |
| PAIR-only $^{\dagger}$ | 0.775 | 1.729 | 0.270 | 0.813 | 1.729 | 0.9964 | 0.9844 | 0.9848 | 0.0323 | 0.0227 | 0.0096 | 4.913 | 0.681 | 1.267 | 1.854 | 3.244 |

<div style="text-align: center;">(b) 场景分层 bootstrap 显著性（95% CI）</div>

| 主模型（参考） | 整体 | Stop-and-Go | 高交互 | 高风险 | 其他显著增益 | 显著退化 |
|---|---|---|---|---|---|---|
| LWS (Baseline) | $Acc_{\mu,max}$ | Coll.-A/V | Coll.-A/V $Acc_{\mu,max}$ | $Acc_{\mu}$ | 跨分层安全收益 | 轨迹 (37) DAC (25) |
| EgoFiLM (LWS) | $Acc_{\mu,max}$ $Jerk_{\mu,max}$ | $L2_{1,2}$ $Acc./Jerk_{\mu,max}$ | $Acc./Jerk_{\mu,max}$ | $L2_{2}$, Coll.-A $Acc_{\mu,max}$ | 跨分层短期/舒适收益 | 轨迹 (7) |
| Single (EgoFiLM) | $ADE/FDE$ $L2_{1}/L2_{3}$ | - | $ADE/FDE$ $L2_{1}/L2_{3}$ | - | 其他分层 $ADE/FDE/L2_{3}$ | 舒适性 (39) DAC-P (1) |
| PAIR (Single) | DAC-P | $ADE$ $L2_{1,2}$ | - | - | 跨分层 DAC/L2 收益 | 舒适性 (15) |
| PAIR-only (Single-only) | - | $ADE/FDE$ $L2_{1}/L2_{3}$ | - | Coll.-V min-TTC | 其他分层轨迹收益 | 舒适性 (22) |
| Single-only (Single) | $ADE/FDE$ $L2_{1,2,3}$ $DAC_{P,T,E}$ | - | $L2_{1}$ DAC-P | $L2_{1}$ Coll.-A | 其他分层轨迹/合规收益 | 舒适性 (27) $L2_{1}$ (1) |
| PAIR-only (PAIR) | $ADE/FDE$ $L2_{1,2,3}$ min-TTC | - | $ADE/FDE$ $L2_{1,2,3}$ min-TTC | min-TTC | 其他分层轨迹/TTC 收益 | 舒适性 (36) |
| PAIR $^{\dagger}$ (Baseline) | $Acc_{\mu,max}$ | Coll.-A/V $Acc_{\mu,max}$ | Coll.-A/V $Acc_{\mu,max}$ | $Acc_{\mu}$ | 其他分层安全/舒适收益 | 轨迹 (33) DAC (26) |
| PAIR-only $^{\dagger}$ (Baseline) | Coll.-A/V $Acc_{\mu}$ | Coll.-A/V min-TTC | Coll.-A/V $Acc_{\mu}$ | Coll.-A/V min-TTC | 其他分层安全/轨迹收益 | 轨迹 (15) DAC (29) 舒适性 (10) |

场景特定列报告在 95% bootstrap 置信区间下的代表性显著改善；最后一列汇总显著退化。DAC-P/T/E：逐点/轨迹/端点可行驶区域合规性。Coll.-A/V：任何碰撞/车辆碰撞率。Accμ,max 与 Jerkμ,max：平均/最大加速度与加加速度。

并且 PAIR-only 在短期精度与若干安全指标上显示出优势。

表 II(b) 中的配对场景级 bootstrap 分析揭示了消融之间的清晰递进。LWS 主要在 Stop-and-Go 与高交互场景中改善碰撞指标，但引入了广泛的轨迹与合规性退化。EgoFiLM 在短期精度与运动平滑度上带来有限增益；而 Single 在引入显式动态–几何交互与时间趋势建模后，在多个场景分组中获得显著的轨迹改善，代价是部分舒适性退化。PAIR 相对 Single 进一步提升整体 DAC 与若干 Stop-and-Go 轨迹指标。

在相同的交互 token 瓶颈下，PAIR-only 比 Single-only 提供更广泛的轨迹增益，并额外在高风险场景中改善车辆碰撞与 min-TTC。Single-only 与 Single、以及 PAIR-only 与 PAIR 之间的比较进一步表明，只暴露 $H_{int}$ 通常有益于域内轨迹精度，但会增加加速度与加加速度。总体而言，显式交互建模相对仅使用潜在世界状态提供了主要增益，而极性感知路由贡献了额外的、集中在可行驶区域合规性以及 Stop-and-Go 与风险敏感分组中的增益。

### C. NAVSIM V2 评估

表 III 报告了 NAVSIM V2 在零样本与微调协议下的结果。LWS 在两种协议下都显著降低整体规划分数，安全、合规与舒适指标广泛下降。EgoFiLM 在两种协议下大体上恢复了这些规划指标；Single 在零样本下进一步提升总体分数，并在微调后与 EgoFiLM 在统计上相当，这支持了显式交互建模的收益。

PAIR 呈现出不同的权衡。与 Single 相比，它在两种协议下都显著提升自车前进进度（Ego Progress），同时降低若干安全与舒适指标；微调后还出现额外的合规性退化。这导致总体分数出现温和但显著的下降。PAIR-only 相对 Single-only 也呈现类似倾向：Ego Progress 一致提升，而其他规划指标的影响在微调后变得更明显。这些结果表明，极性感知路由偏好更偏向进度的规划行为，而不是均匀优化所有 NAVSIM 子指标。

---

<div style="text-align: center;">表 III</div>

<div style="text-align: center;">NAVSIM-V2 整体性能与配对 bootstrap 分析。</div>

| 主模型（参考） | 协议 | Score $\uparrow$ | Sig. | EP | NFC | TTC | DAC | DDC | TLC | LK | HC | 2F-EC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baseline | ZS | 0.1979 | - | - | - | - | - | - | - | - | - | - |
| Baseline | FT | 0.2022 | - | - | - | - | - | - | - | - | - | - |
| LWS (Baseline) | ZS | 0.1571 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | - | - | ✗ | ○ |
| LWS (Baseline) | FT | 0.1665 | ✗ | ○ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ○ |
| EgoFiLM (LWS) | ZS | 0.1708 | ○ | ○ | ○ | ○ | ○ | ○ | - | - | ○ | ✗ |
| EgoFiLM (LWS) | FT | 0.2336 | ○ | ○ | ○ | ○ | ○ | ○ | - | - | ○ | ○ |
| Single (EgoFiLM) | ZS | 0.1895 | ○ | ✗ | - | ○ | ○ | - | - | ○ | ○ | ○ |
| Single (EgoFiLM) | FT | 0.2370 | - | ✗ | - | - | - | - | - | - | ✗ | ✗ |
| PAIR (Single) | ZS | 0.1785 | ✗ | ○ | ✗ | ✗ | - | - | - | - | ✗ | ✗ |
| PAIR (Single) | FT | 0.2262 | ✗ | ○ | ✗ | ✗ | ✗ | ✗ | - | - | ✗ | - |
| PAIR-only (Single-only) | ZS | 0.1774 | - | ○ | - | ✗ | - | - | - | - | ✗ | ○ |
| PAIR-only (Single-only) | FT | 0.2257 | ✗ | ○ | ✗ | ✗ | ✗ | ✗ | - | - | ✗ | ✗ |
| Single-only (Single) | ZS | 0.1878 | ✗ | ○ | ✗ | ✗ | ✗ | ✗ | - | - | ✗ | ✗ |
| Single-only (Single) | FT | 0.2331 | - | ○ | ✗ | ✗ | ✗ | - | - | - | - | ○ |
| PAIR-only (PAIR) | ZS | 0.1774 | ✗ | ○ | - | - | ✗ | ✗ | - | ✗ | ✗ | ✗ |
| PAIR-only (PAIR) | FT | 0.2257 | ✗ | ○ | ✗ | - | ✗ | ✗ | - | - | ✗ | - |
| PAIR $^{\dagger}$ (Baseline) | ZS | 0.1785 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | - | - | ○ | ○ |
| PAIR $^{\dagger}$ (Baseline) | FT | 0.2262 | - | ○ | ✗ | - | - | ✗ | ✗ | ✗ | ○ | ○ |
| PAIR-only $^{\dagger}$ (Baseline) | ZS | 0.1774 | ✗ | ○ | ✗ | ✗ | ✗ | ✗ | - | ✗ | ✗ | ✗ |
| PAIR-only $^{\dagger}$ (Baseline) | FT | 0.2257 | - | ○ | ✗ | - | - | ✗ | ✗ | ✗ | ○ | ○ |

ZS 与 FT 分别表示零样本与微调。Score 列报告原始 NAVSIM-v2 分数。○ / ✗ / – 分别表示主模型相对参考模型在 95% 配对 bootstrap 置信区间下的统计显著改善、退化或无显著差异。EP：自车前进进度；NFC：无责任碰撞；TTC：边界内碰撞时间；DAC：可行驶区域合规性；DDC：行驶方向合规性；TLC：交通灯合规性；LK：车道保持；HC：历史舒适性；2F-EC：双帧扩展舒适性。† 表示我们提出的模型。

<div style="text-align: center;">表 IV</div>

<div style="text-align: center;">PAIR 分支的场景条件路由偏移。</div>

| Model | 场景变化 | $\Delta \omega_{S}$ | $\Delta \omega_{C}$ | $\Delta \omega_{F}$ |
|---|---|---|---|---|
| PAIR | Risk-H - Risk-L | -0.0104 | +0.0119 | -0.0016 |
| PAIR | S&G - Non-S&G | -0.0223 | +0.0255 | -0.0033 |
| PAIR-only | Risk-H - Risk-L | -0.0391 | +0.0342 | +0.0049 |
| PAIR-only | S&G - Non-S&G | -0.0913 | +0.0788 | +0.0125 |

表中数值表示平均分支路由权重的变化。粗体数值表示 95% 场景聚类 bootstrap 置信区间不包含零。S/C/F 分别表示 Stable、Conflict 与 Fade 分支。

仅暴露交互 token 的变体进一步强化了这一趋势。Single-only 与 PAIR-only 相对其完整潜变量版本都显著提高 Ego Progress，同时若干规划质量指标下降。结合 nuScenes 结果，这表明只暴露 $H_{int}$ 可以作为域内轨迹精度的有效规划瓶颈，但在跨域伪闭环评估下可能导致更激进、更偏向进度的行为。在基于交互的变体中，Single 与 Single-only 获得最强的 NAVSIM 总体分数，而 PAIR 变体更强调 Ego Progress，代价是适度的规划质量权衡。

### D. PAIR 路由与语义分析

**场景条件路由。** 表 IV 显示 PAIR 并未坍塌为固定的分支分配。在更强的

![图 3 对应的语义参考图](imgs/img_in_image_box_627_804_1112_1080.jpg)

|  | Stable | Conflict | Fade |
|---|---|---|---|
| 几何 | 0.982 | 0.981 | 0.959 |
| 动态 | 1.087 | 1.005 | 0.897 |
| 背景 | 0.999 | 1.008 | 1.026 |

**图 3.** PAIR 的语义分析：(a) 语义参考，(b) PAIR-only 遮挡敏感度，(c) 完整 PAIR 的语义富集。

交互需求下，路由质量持续从 Stable 向 Conflict 移动。在 Stop-and-Go 场景中，PAIR 将 Stable 降低 0.0223，同时将 Conflict 提高 0.0255；PAIR-only 的再分配显著更强（-0.0913/+0.0788），并额外将 Fade 提高 0.0125。从风险低到风险高的场景对 PAIR-only 也呈现类似模式。这些结果表明，极性路由会响应场景级交互与风险，而不是作为静态混合起作用。

**语义分支敏感度。** 语义分析揭示了分支专门化的两种互补形式。首先，在 PAIR-only 下，Conflict 与 Fade 表现出显

<div style="text-align: center;">(a) 语义参考</div>

---

![图 4](imgs/img_in_image_box_107_98_1114_498.jpg)

**图 4.** 通过逐块遮挡（patch-wise occlusion）得到的 PAIR 分支定性归因。上排与下排分别显示 PAIR 与 PAIR-only。融合图（fused map）是 Stable、Conflict 与 Fade 按路由权重加权的组合。热图各自独立归一化以便于空间解释。

著强于 Stable 的视觉敏感度，分别达到其平均遮挡支持的 $1.79\times$ 与 $1.47\times$。绝对支持值仍然很小，因此这些比值描述的是相对敏感度，而非大的效应量。其次，完整 PAIR 中的语义富集显示，Fade 优先响应背景上下文（$1.026\times$），而在几何（$0.959\times$）与动态区域（$0.897\times$）上相对贫化。我们强调，这种语义划分仅作为粗粒度的分析参考，而不是一对一的监督目标。Stable、Conflict 与 Fade 编码的是依赖决策的极性角色：同一物体可能根据其距离与交互上下文支持多个分支。因此我们将这些结果解释为偏好趋势，而不是精确的语义对齐。尽管如此，Fade 一致地偏好背景，这与一种弱但系统性的分支偏好相符。

**定性分支归因。** 图 4 采用逐块遮挡分析支持各极性分支的空间证据，其中局部贡献通过遮蔽对应图像区域后对比路由分数的下降来度量。三个分支表现出明显不同的空间响应模式：Stable 响应更广泛、更连续，而 Conflict 与 Fade 的响应更局部。PAIR 与 PAIR-only 也表现出不同的路由质量分配，这与前面的统计分析一致。最终的融合图根据学到的路由权重组合三个分支的支持图，表明 PAIR 是在整合互补的极性证据，而不是简单选择单个分支。

### V. 结论

在这项工作中，我们提出了面向 VLA 自动驾驶的极性感知交互路由（PAIR）。PAIR 建模潜在动态与几何世界状态之间以自车为条件的交互，并在构造面向规划器的交互 token 之前将其分解为 Stable、Conflict 与 Fade 三种极性。

在 nuScenes 上，显式的动态–几何交互建模解释了相对于仅暴露潜在世界状态的大部分提升；极性感知路由则贡献了额外的、但依赖场景的增益，集中在可行驶区域合规性以及 Stop-and-Go 与风险敏感分组中；在交互 token 瓶颈下，PAIR-only 改善若干轨迹与风险敏感安全指标，但始终伴随运动舒适性下降。我们注意到，这些增益是相对于潜在世界状态变体度量的：相对于 Baseline，潜推理变体仍然以牺牲轨迹精度与可行驶区域合规性来换取安全性与舒适性，弥合这一差距仍是未解决的问题。

在 NAVSIM V2 上，极性感知路由并未均匀优化各项规划指标。PAIR 将行为推向更大的自车前进进度，同时降低安全性、合规性或舒适性，而通用交互建模取得了更强的总体分数。然而机制分析表明，学到的路由不是静态混合：更强的交互与风险会诱发从 Stable 向 Conflict 的系统性再分配，且各分支具有不同的视觉敏感度与空间支持。语义富集差异的幅度很小，应当被读作偏好趋势，而不是与预期极性语义的一一对应。

总体而言，极性感知交互为仅依赖隐式注意力的自车–场景融合提供了一种结构化、可检查的替代方案，但其效果依赖场景与域。校准前进进度与安全性之间的平衡，以及降低交互 token 瓶颈带来的舒适性代价，是面向实际部署的主要方向。我们的评估也仅限于前视输入以及开环与伪闭环协议；在反应式闭环仿真中验证观察到的偏进度倾向是否持续，仍属于未来工作。

---

## 参考文献（保持原文）

[1] A. Brohan et al., “Rt-2: Vision-language-action models transfer web knowledge to robotic control,” in arXiv preprint arXiv:2307.15818, 2023.

[2] C. Sima et al., “Drivelm: Driving with graph visual question answering,” in Computer Vision – ECCV 2024, A. Leonardis, E. Ricci, S. Roth, O. Russakovsky, T. Sattler, and G. Varol, Eds. Cham: Springer Nature Switzerland, 2025, pp. 256–274.

[3] X. Tian et al., “Drivevlm: The convergence of autonomous driving and large vision-language models,” arXiv preprint arXiv:2402.12289, 2024.

[4] B. Jiang et al., “Vad: Vectorized scene representation for efficient autonomous driving,” ICCV, 2023.

[5] S. Chen et al., “Vadv2: End-to-end vectorized autonomous driving via probabilistic planning,” arXiv preprint arXiv:2402.13243, 2024.

[6] Y. Hu et al., "Planning-oriented autonomous driving," 2023. [Online]. Available: https://arxiv.org/abs/2212.10156

[7] Gemini Team et al., “Gemini: A family of highly capable multimodal models,” 2025. [Online]. Available: https://arxiv.org/abs/2312.11805

[8] R. Zhu et al., “Sparsead: Sparse query-centric paradigm for efficient end-to-end autonomous driving,” IEEE Transactions on Artificial Intelligence, pp. 1–15, 2025.

[9] J.-J. Hwang et al., “Emma: End-to-end multimodal model for autonomous driving,” 2025. [Online]. Available: https://arxiv.org/abs/2410.23262

[10] Z. Zhou et al., “Autovla: A vision-language-action model for end-to-end autonomous driving with adaptive reasoning and reinforcement fine-tuning,” arXiv preprint arXiv:2506.13757, 2025.

[11] J. Wei et al., “Chain-of-thought prompting elicits reasoning in large language models,” 2023. [Online]. Available: https://arxiv.org/abs/2201.11903

[12] S. Zeng et al., “Futuresightdrive: Thinking visually with spatio-temporal cot for autonomous driving,” 2025. [Online]. Available: https://arxiv.org/abs/2505.17685

[13] S. Shang et al., "Dynvla: Learning world dynamics for action reasoning in autonomous driving," 2026. [Online]. Available: https://arxiv.org/abs/2603.11041

[14] Y. Chen, Y. Ge, H. Zhou, M. Ding, Y. Ge, and X. Liu, “Dial: Decoupling intent and action via latent world modeling for end-to-end vla,” 2026. [Online]. Available: https://arxiv.org/abs/2603.29844

[15] F. Li et al., “Spatial forcing: Implicit spatial representation alignment for vision-language-action model,” 2025. [Online]. Available: https://arxiv.org/abs/2510.12276

[16] S. Hao et al., "Training large language models to reason in a continuous latent space," 2025. [Online]. Available: https://arxiv.org/abs/2412.06769

[17] J. Cheng and B. V. Durme, “Compressed chain of thought: Efficient reasoning through dense representations,” 2024. [Online]. Available: https://arxiv.org/abs/2412.13171

[18] B. Li et al., "Latent visual reasoning," 2025. [Online]. Available: https://arxiv.org/abs/2509.24251

[19] Y. Li et al., "Drive-r1: Bridging reasoning and planning in vlms for autonomous driving with reinforcement learning," Proceedings of the AAAI Conference on Artificial Intelligence, vol. 40, no. 8, p. 6708–6716, Mar. 2026. [Online]. Available: https://ojs.aaai.org/index.php/AAAI/article/view/37602

[20] F. R. Schäfer et al., “Egodyn-bench: Evaluating ego-motion understanding in vision-centric foundation models for autonomous driving,” 2026. [Online]. Available: https://arxiv.org/abs/2604.22851

[21] S. Wang et al., “Omnidrive: A holistic vision-language dataset for autonomous driving with counterfactual reasoning,” 2025. [Online]. Available: https://arxiv.org/abs/2405.01533

[22] Y. Lu, J. Tu, Y. Ma, and X. Zhu, “Real-ad: Towards human-like reasoning in end-to-end autonomous driving,” 2025. [Online]. Available: https://arxiv.org/abs/2507.12499

[23] NVIDIA et al., “Alpamayo-r1: Bridging reasoning and action prediction for generalizable autonomous driving in the long tail,” 2026. [Online]. Available: https://arxiv.org/abs/2511.00088

[24] P. Liu et al., “Cogdriver: Integrating cognitive inertia for temporally coherent planning in autonomous driving,” 2026. [Online]. Available: https://arxiv.org/abs/2509.00789

[25] C. Xie et al., “Flare: Learning future-aware latent representations from vision-language models for autonomous driving,” 2026. [Online]. Available: https://arxiv.org/abs/2601.05611

[26] Y. Li et al., “Unidrivevla: Unifying understanding, perception, and action planning for autonomous driving,” arXiv preprint arXiv:2604.02190, 2026.

[27] Q. Liu et al., “Uni-world vla: Interleaved world modeling and planning for autonomous driving,” 2026. [Online]. Available: https://arxiv.org/abs/2603.27287

[28] C. Lou et al., “Adacot: Pareto-optimal adaptive chain-of-thought triggering via reinforcement learning,” 2025. [Online]. Available: https://arxiv.org/abs/2505.11896

[29] J. Zhang, N. Lin, L. Hou, L. Feng, and J. Li, “Adaptthink: Reasoning models can learn when to think,” 2025. [Online]. Available: https://arxiv.org/abs/2505.13417

[30] Y. Luo et al., “Adathinkdrive: Adaptive thinking via reinforcement learning for autonomous driving,” 2025. [Online]. Available: https://arxiv.org/abs/2509.13769

[31] A. Ray et al., “Mull-tokens: Modality-agnostic latent thinking,” 2025. [Online]. Available: https://arxiv.org/abs/2512.10941

[32] S. Tan et al., “Latent chain-of-thought world modeling for end-to-end driving,” 2026. [Online]. Available: https://arxiv.org/abs/2512.10226

[33] D. Zheng, S. Huang, Y. Li, and L. Wang, “Learning from videos for 3d world: Enhancing mllms with 3d vision geometry priors,” 2025. [Online]. Available: https://arxiv.org/abs/2505.24625

[34] S. Wang, Y. Liu, T. Wang, Y. Li, and X. Zhang, “Exploring object-centric temporal modeling for efficient multi-view 3d object detection,” 2023. [Online]. Available: https://arxiv.org/abs/2303.11926

[35] Y. Wang et al., “Hist-vla: A hierarchical spatio-temporal vision-language-action model for end-to-end autonomous driving,” 2026. [Online]. Available: https://arxiv.org/abs/2602.13329

[36] Q. Peng, X. Chen, C. Yang, S. Shi, and H. Li, “Colavla: Leveraging cognitive latent reasoning for hierarchical parallel trajectory planning in autonomous driving,” 2025. [Online]. Available: https://arxiv.org/abs/2512.22939

[37] Z. Zhu et al., “Analyzing reasoning consistency in large multimodal models under cross-modal conflicts,” 2026. [Online]. Available: https://arxiv.org/abs/2601.04073

[38] R. Zeng and Y. Dong, “Latent world models for automated driving: A unified taxonomy, evaluation framework, and open challenges,” 2026. [Online]. Available: https://arxiv.org/abs/2603.09086

[39] Y. Luo et al., “Last-vla: Thinking in latent spatio-temporal space for vision-language-action in autonomous driving,” 2026. [Online]. Available: https://arxiv.org/abs/2603.01928

[40] Y. Zhang, W. Yuan, Y. Zhang, X. Zhang, and J. Wan, “Focusvla: Focused visual utilization for vision-language-action models,” 2026. [Online]. Available: https://arxiv.org/abs/2603.28740

[41] J. Wang, M. Chen, N. Karaev, A. Vedaldi, C. Rupprecht, and D. Novotny, “Vggt: Visual geometry grounded transformer,” in Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2025.

[42] E. Perez, F. Strub, H. de Vries, V. Dumoulin, and A. C. Courville, "Film: Visual reasoning with a general conditioning layer," in AAAI, 2018.

[43] H. Caesar et al., “nuscenes: A multimodal dataset for autonomous driving,” arXiv preprint arXiv:1903.11027, 2019.

[44] D. Dauner et al., “Navsim: Data-driven non-reactive autonomous vehicle simulation and benchmarking,” in Advances in Neural Information Processing Systems (NeurIPS), 2024.

[45] W. Cao et al., “Pseudo-simulation for autonomous driving,” in Conference on Robot Learning (CoRL), 2025.
