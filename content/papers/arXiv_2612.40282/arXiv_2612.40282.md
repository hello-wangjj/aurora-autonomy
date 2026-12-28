arXiv:2612.40282v1 [cs.RO] 24 Dec 2026

# Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving

Xin Li$^{1}$ and Changmook Kang$^{1,2}$

Abstract— Vision-Language-Action (VLA) models provide a unified framework for autonomous driving, yet existing approaches often rely on implicit attention to fuse latent world states with ego-motion information, without explicitly modeling their planning-relevant interactions. We propose PolarityAware Interactive Routing (PAIR), an ego-conditioned interaction module that models dynamic–geometry interactions across multiple future horizons and softly routes them through Stable, Conflict, and Fade polarity branches to construct compact planner-facing interaction tokens. We integrate PAIR into a latent-reasoning VLA framework and evaluate it on nuScenes and NAVSIM V2 using paired bootstrap analysis. Relative to exposing latent world states alone, explicit dynamic–geometry interaction modeling recovers most of the trajectory and compliance degradation on nuScenes, and polarity-aware routing adds scene-dependent gains in drivable-area compliance and in Stop-and-Go and risk-sensitive groups, at the cost of reduced motion comfort. On NAVSIM V2, PAIR consistently increases ego progress under both zero-shot and fine-tuned protocols, but trades off safety, compliance, and comfort and does not improve the overall score over generic interaction modeling. Routing and occlusion analyses indicate that the learned branches do not behave as a static mixture: routing mass shifts from Stable toward Conflict as interaction and risk increase, and the branches exhibit different visual sensitivities and spatial support patterns. These results suggest that structured polarity-aware ego–scene interaction is a viable alternative to purely implicit fusion, with benefits that are scene-dependent rather than uniform.

### I. INTRODUCTION

With the emergence of Vision-Language-Action (VLA) models [1], embodied intelligence has made rapid progress in bridging multimodal perception, high-level reasoning, and physical action generation. Autonomous driving is a representative embodied decision-making and control task, where recent research has evolved from vision-language reasoning and hierarchical planning [2], [3] toward end-to-end planning-oriented frameworks [4]–[6]. Meanwhile, multimodal large models [7] further promote unified scene understanding, reasoning, and planning [8]–[10]. Along this direction, many studies introduce Chain-of-Thought (CoT) [11] to improve interpretability and planning, and extend CoT from textual reasoning to visual or dynamics-oriented forms [12], [13], geometry-aware reasoning [14], [15], and latent world-state modeling [16]–[18].

However, most existing methods either focus on future visual or dynamic prediction alone, or rely on implicit attention to fuse different sources of information. A central gap remains: autonomous driving still lacks an explicit mechanism to model how world dynamics, road geometry, and ego motion interact for planning. This is especially important because VLM/VLA planners may over-rely on historical trajectories or textual priors while insufficiently grounding decisions in visual observations [19], [20]. Moreover, task relevance in driving is not equivalent to visual saliency. Unlike robotic manipulation, where task-relevant objects are often targets to approach or interact with, highly relevant dynamic agents in driving may instead be risks to avoid. At the same time, less salient geometric structures, such as lane boundaries and drivable areas, provide stable constraints that the vehicle should continuously follow. Recent analyses also show that vision-centric foundation models struggle to infer ego-motion from visual inputs alone and require explicit kinematic information for physical consistency [20]. These observations suggest that ego states should not be treated as weak auxiliary prompts or simply fused with visual tokens through implicit attention.



To address this problem, we propose Polarity-Aware Interactive Routing (PAIR) for VLA-based autonomous driving. PAIR is a polarity-aware ego-scene interaction module that conditions latent world states on ego motion and driving intention, and routes interaction information through three implicit branches, namely Stable, Conflict, and Fade. The routed features are further compressed into ego-conditioned interaction tokens and injected into the latent CoT, with the goal of improving interaction-aware trajectory planning. Beyond the module itself, our controlled variants isolate which component of ego-conditioned interaction modeling actually contributes to planning, which we report together with the cases where polarity decomposition does not help. We instantiate PAIR within a latent-reasoning VLA framework and conduct scene-stratified evaluation on nuScenes. We further evaluate the model on NAVSIM V2 under both zero-shot transfer and lightweight target-domain fine-tuning, in order to examine the behavior of PAIR under different data distributions and its cross-domain adaptation characteristics. Experimental results show that explicit interaction modeling accounts for most of the improvement over latent world states alone, while polarity-aware routing adds scene-dependent benefits in-domain and shifts behavior toward greater ego progress across domains, without improving the overall NAVSIM score over generic interaction modeling.

 $^{1}$Department of Artificial Intelligence,  $^{2}$Department of Electrical Engineering, Hanyang University, Seoul 04763, Republic of Korea. {fairylove,kcm0728}@hanyang.ac.kr (Corresponding author: Changmook Kang.)

This work has been submitted to the IEEE for possible publication. Copyright may be transferred without notice, after which this version may no longer be accessible.

---

<div style="text-align: center;"><img src="imgs/img_in_image_box_111_113_1109_527.jpg" alt="Image" width="81%" /></div>


<div style="text-align: center;">Fig. 1. Overall architecture of the proposed VLA. Dynamic and geometric adapters ground the corresponding latent world-state tokens $H_{dyn}$ and $H_{geo}$ through feature-level alignment. PAIR conditions these latent world states on the ego state to produce polarity-aware interaction tokens $H_{int}$, which are injected into the latent CoT for trajectory generation.</div>


### II. RELATED WORK

### A. VLA for Autonomous Driving

Recent VLA studies in autonomous driving mainly improve either driving-oriented reasoning through richer language, counterfactual, causal, or temporal supervision [21]–[24], or action representation, perception-reasoning alignment, and world-model-based planning [19], [25]–[27]. Together, these works motivate latent world-state reasoning for driving VLA, but they still lack an explicit mechanism for ego-conditioned interaction between dynamic and geometric world states.

### B. Latent Reasoning and World Modeling in VLA

Explicit textual CoT can improve reasoning, but it introduces latency and is not always beneficial for embodied decision making. Recent works therefore study adaptive CoT triggering [28]–[30] or replace verbose textual rationales with compact latent reasoning tokens [16]–[18], [31]. In VLA and autonomous driving, latent reasoning has been connected to future visual intent prediction, visual spatio-temporal CoT, dynamics tokens, latent world modeling, 3D spatial priors, object-centric temporal modeling, and hierarchical cognitive planning [12]–[15], [32]–[36]. However, these methods mainly focus on adaptive CoT usage, generic latent thinking, future visual imagination, or dynamics prediction, while giving limited attention to explicitly modeling the interaction between world states and the ego state as a planning-relevant reasoning representation. Moreover, textual reasoning may suffer from reasoning drift under cross-modal conflicts [37], while decision-ready latent world models require structured geometry, stable temporal dynamics, reasoning alignment, and adaptive deliberation [38]. Our method instead learns structured latent dynamic and geometric world states [39] and converts them into planning-relevant ego-conditioned interaction tokens.



### C. Ego-Conditioned Interaction in Autonomous Driving

Ego-conditioned reasoning is essential for autonomous driving, since the same scene element may imply different planning semantics under different ego states and navigation intents. Classical planners have shown the benefit of structured ego-scene relations, including ego-agent/ego-map interactions in VAD [4] and sparse query-centric agent-map representations in SparseAD [8]. Recent driving VLA methods further incorporate ego-aware reasoning through causal reasoning [23], ego/environment-centric dynamics [13], and FiLM-conditioned ego-adaptive routing [36], while EgoDyn-Bench [20] shows that explicit kinematic information is important for physically consistent ego-motion understanding. However, task relevance in autonomous driving is not equivalent to visual saliency. Focus-VLA [40] suppresses task-irrelevant visual tokens, which is effective for manipulation where relevant objects are usually targets to approach. In driving, salient dynamic agents may be conflicts to avoid, while less salient road geometry provides stable constraints to follow. Thus, top-K selection or saliency-based pruning can remove low-saliency but planning-critical geometric cues. PAIR addresses this gap by explicitly modeling how ego states modulate the planning semantics of dynamic and geometric latent world states.

### III. METHOD

### A. VLA Framework and Latent World States

The overall architecture of our VLA framework is illustrated in Fig. 1. Given a front-view image, a language prompt, and ego-state inputs, the VLA backbone forms a

---

<div style="text-align: center;"><img src="imgs/img_in_image_box_117_106_589_631.jpg" alt="Image" width="38%" /></div>


<div style="text-align: center;">Fig. 2. Overview of the proposed PAIR module.</div>


structured latent CoT containing dynamic and geometric world-state hidden tokens, denoted as Hdyn and Hgeo.

Following the latent world-state formulation of LaST-VLA [39], we introduce the external teacher model VGGT [41] to constrain the Geo Adapter, thereby providing feature-level supervision for  $\mathbf{H}_{\mathrm{geo}}$. For the dynamic world-state hidden tokens  $\mathbf{H}_{\mathrm{dyn}}$, the Dyn Adapter is aligned with visual features extracted from the frozen VLM backbone. This supervision encourages  $\mathbf{H}_{\mathrm{dyn}}$ to encode scene dynamics over short-, mid-, and long-term horizons.

PAIR takes  $\mathbf{H}_{\mathrm{dyn}}$,  $\mathbf{H}_{\mathrm{geo}}$, and the encoded ego state as inputs, and produces ego-conditioned interaction tokens  $\mathbf{H}_{\mathrm{int}}$. The final latent CoT is constructed as  $[\mathbf{H}_{\mathrm{dyn}};\mathbf{H}_{\mathrm{geo}};\mathbf{H}_{\mathrm{int}}]$, which is subsequently used for trajectory generation.

### B. PAIR: Polarity-Aware Interactive Routing

Although latent CoT tokens provide compact representa-tions of the driving world state, directly feeding them into the language model still largely relies on implicit attention to integrate the ego state and scene context. However, attention mainly reflects feature relevance and does not explicitly characterize the ego-relative temporal semantics of an in-teraction. In driving scenes, similarly salient evidence may exhibit very different meanings over the prediction horizon: it may remain compatible with the ego motion, progressively conflict with the intended maneuver, or gradually lose its planning relevance.

To explicitly model these differences, we introduce PAIR, a polarity-aware interaction routing module. As shown in Fig. 2, PAIR decomposes latent world states into interaction representations with different polarities and further fuses them into ego-conditioned planning tokens. PAIR takes dynamic latent tokens $H_{dyn}$, geometric latent tokens $H_{geo}$, and an ego embedding e as inputs. The ego embedding is encoded from the current speed, acceleration, maneuver intention, and driving context.



1) Ego-Centric Interaction Reasoning: We split the dynamic latent tokens into short-, mid-, and long-horizon groups. For each horizon  $\tau \in \{s, m, l\}$, PAIR performs dynamic–geometry cross-interaction by using the dynamic tokens as queries and the geometric tokens as keys and values. Through residual refinement, the horizon-specific interaction representation is obtained as  $\mathbf{I}_{\tau} = \mathbf{H}_{\mathrm{dyn}}^{\tau} + \mathbf{A}_{\tau}$ and  $\mathbf{I}_{\tau} = \mathbf{H}_{\mathrm{dyn}}^{\tau} + \mathbf{A}_{\tau} + f_{\mathrm{rel}}(\mathbf{I}_{\tau})$, where  $\mathbf{I}_{\tau}$ describes the interaction between temporal dynamics and spatial geometry at different future horizons.

To explicitly characterize how these interactions evolve over time, we compute first- and second-order temporal difference features:  $\Delta_1 = \mathbf{I}_m - \mathbf{I}_s$,  $\Delta_2 = \mathbf{I}_l - \mathbf{I}_m$,  $\Delta_g = \mathbf{I}_l - \mathbf{I}_s$, and  $\Delta_c = \Delta_2 - \Delta_1$. These terms respectively describe short-to-mid, mid-to-long, global, and second-order temporal interaction changes. Meanwhile, we construct scalar features from ego-interaction cosine similarities, pairwise cross-horizon cosine similarities, and normalized  $L_2$ magnitudes of the interaction features. These scalar descriptors explicitly characterize ego alignment, cross-horizon temporal consistency, and interaction magnitude, respectively.

We then concatenate these features as

$$
\mathbf{T}=[\mathbf{I}_{s},\mathbf{I}_{m},\mathbf{I}_{l},\Delta_{1},\Delta_{2},\Delta_{g},\Delta_{c},\text{ scalar - features }],
$$

and map them into a high-dimensional trend representation  $\mathbf{z}_t = f_{\text{trend}}(\mathbf{T})$. In parallel, scalar-features are independently projected through a lightweight branch as  $\mathbf{z}_{sc} = f_{\text{scalar}}(\text{scalar\_features})$. The two representations are then concatenated to construct the shared polarity-routing representation  $\mathbf{x}_{\text{PAIR}} = [\mathbf{z}_t; \mathbf{z}_{sc}]$.

Based on the shared routing representation  $\mathbf{x}_{\text{PAIR}}$, three polarity experts and a routing gate are evaluated in parallel:  $\mathbf{z}_p = f_p(\mathbf{x}_{\text{PAIR}})$, where  $p \in \{\text{S(Stable)}, \text{C(Conflict)}, \text{F(Fade)}\}$. The routing weights are obtained through Softmax as  $\boldsymbol{\omega} = [\omega_{\text{S}}, \omega_{\text{C}}, \omega_{\text{F}}]$. The three polarity-specific representations are softly combined as  $\mathbf{z}_{\text{mix}} = \omega_{\text{S}}\mathbf{z}_{\text{S}} + \omega_{\text{C}}\mathbf{z}_{\text{C}} + \omega_{\text{F}}\mathbf{z}_{\text{F}}$. The fused representation is further refined by a residual fusion block and ego-conditioned FiLM [42], yielding  $\tilde{\mathbf{z}} = \text{FiLM}(\mathbf{z}_{\text{mix}} + f_{\text{fuse}}(\mathbf{z}_{\text{mix}}), \mathbf{e})$. This allows the same scene-interaction trend to acquire different planning semantics under different ego states.

Finally, we use a learned token-pooling operator to map the ego-conditioned interaction representation into a compact set of planner-facing interaction tokens  $\mathbf{H}_{\mathrm{int}}$ with length  $L_{\mathrm{int}}$. The final latent CoT sequence is constructed as  $\mathbf{H}_{\mathrm{CoT}} = [\mathbf{H}_{\mathrm{dyn}}; \mathbf{H}_{\mathrm{geo}}; \mathbf{H}_{\mathrm{int}}]$.

2) Self-Anchored Polarity Learning: Since independently initialized experts do not inherently correspond to Stable, Conflict, and Fade semantics, we introduce a training-only polarity prior derived from the ego-temporal descriptors themselves. From scalar_features, we obtain the average ego alignment  $\bar{a}$, average temporal consistency  $\bar{c}$, the degradation

---

of ego alignment across horizons  $d_{a}$, and the relative decay of interaction magnitude  $d_{m}$. Based on these quantities, we construct three soft polarity scores:

$$
r_{\mathrm{S}}\ =\ \bar{a}+\bar{c}-|d_{a}|-|d_{m}|,
$$

$$
r_{\mathrm{C}}=-a_{l}+\operatorname{ReLU}(d_{a})+\frac{1}{2}(1-\bar{c}),
$$

$$
r_{\mathrm{F}}=d_{m}+\frac{1}{2}(c_{sm}-c_{ml}).
$$

The resulting soft polarity prior is defined as  $\mathbf{q} = \text{Softmax}(\tanh([r_S, r_C, r_F])/T_p)$, where  $T_p$ controls the sharpness of the prior distribution. Importantly,  $\mathbf{q}$ is detached from gradient propagation and therefore serves only as a semantic routing anchor rather than a hard polarity classifier.

Since the self-derived prior may itself be uncertain, we estimate its confidence using normalized entropy as  $\kappa = 1 - \mathcal{H}(\mathbf{q}) / \log 3$. The learned routing weights are then softly aligned with the prior through a confidence-weighted consistency objective,  $\mathcal{L}_{\mathrm{pol}} = \frac{\sum_{i} \kappa_i D_{\mathrm{KL}}(\mathbf{q}_i \|\boldsymbol{\omega}_i)}{\sum_{i} \kappa_i + \epsilon}$. Consequently, interactions with clearer temporal polarity provide stronger semantic supervision, whereas ambiguous interactions remain primarily governed by the learned soft routing.

To further prevent routing collapse and expert collapse, we introduce auxiliary regularization on branch utilization, expert separation, and routing sharpness, while retaining a weak branch-balancing objective and interaction-token diversity regularization. This encourages the three experts to represent different ego-relative temporal interaction polarities. The Stable branch represents interactions that remain aligned with the ego state and temporally consistent across future horizons. The Conflict branch represents interactions that progressively become incompatible with the ego state or intended maneuver. The Fade branch represents interactions whose planning relevance gradually decreases over the prediction horizon.

### IV. EXPERIMENT

### A. Experimental Setup

1) Datasets and Evaluation Protocol: We evaluate planning performance on nuScenes and NAVSIM V2. For nuScenes [43], we use the official validation split and conduct scene-stratified evaluation. Each sample is labeled along three attributes: primary driving category, interaction level, and risk level. The mutually exclusive primary categories include Straight/Easy, Turn/Curved, Lane Change/Merge, Stop-and-Go Traffic, and Other/Complex, while interaction and risk levels are each divided into High and Low groups. We further construct cross-stratified subsets by intersecting the primary driving categories with the interaction levels, allowing evaluation groups from different stratification dimensions to overlap. We report ADE, FDE, L2 errors at 1 s, 2 s, and 3 s, together with drivable-area compliance, collision-and TTC-based safety metrics, and motion smoothness.

We note that nuScenes open-loop planning metrics are known to be partially explainable by ego status alone. We therefore complement aggregate open-loop errors with scene-stratified analysis and with cross-domain evaluation on NAVSIM V2. For NAVSIM V2 [44], [45], we follow the

<div style="text-align: center;">TABLE I</div>


<div style="text-align: center;">ABLATION VARIANTS USED IN OUR EXPERIMENTS.</div>



| Variant | Ego | D-G Int. | Polarity | Planner Latents |
|---|---|---|---|---|
| Baseline | - | - | - | - |
| LWS | - | - | - | $H_{dyn}, H_{geo}$ |
| EgoFiLM | ✓ | - | - | $H_{dyn}, H_{geo}, H_{int}$ |
| Single | ✓ | ✓ | - | $H_{dyn}, H_{geo}, H_{int}$ |
| Single-only | ✓ | ✓ | - | $H_{int}$ |
| PAIR | ✓ | ✓ | ✓ | $H_{dyn}, H_{geo}, H_{int}$ |
| PAIR-only | ✓ | ✓ | ✓ | $H_{int}$ |

official pseudo-closed-loop evaluation protocol and evaluate all variants under both zero-shot transfer and lightweight target-domain fine-tuning.

2) Ablation Variants: Table I summarizes the model variants. LWS exposes only dynamic and geometric latent world states, while EgoFiLM introduces simple ego-conditioned modulation. Single further introduces explicit dynamic–geometry interaction and temporal trend modeling, while replacing the polarity-specific experts and routing gate with a parameter-matched generic interaction MLP. PAIR extends this design with polarity-specific experts and soft routing. Single-only and PAIR-only expose only the resulting interaction tokens to the planner, enabling a controlled comparison between generic and polarity-aware interaction representations under the same interaction-token bottleneck.

3) Training Details: All variants are trained using the same three-stage supervised fine-tuning protocol. Stage 1 learns the dynamic and geometric latent states, Stage 2 optimizes the corresponding interaction module when applicable, and Stage 3 focuses on trajectory generation. Each stage is trained for two epochs using AdamW with a learning rate of  $1 \times 10^{-5}$ in BF16. Adaptive loss weighting is used to balance the latent-state, interaction, and action-generation objectives across stages.

4) Statistical Evaluation: To assess the reliability of performance differences, we conduct paired bootstrap analysis with 10,000 resamples and report 95% confidence intervals. For nuScenes, we use a paired scene-level cluster bootstrap, where scenes are resampled while preserving the paired predictions of different models within each scene. For NAVSIM V2, we use a matched token-level paired bootstrap over the same evaluation samples for both zero-shot and fine-tuned settings.

### B. nuScenes Evaluation

The scene-stratified nuScenes results are reported in Table II. Published nuScenes open-loop results are reported under different evaluation protocols and are therefore not directly comparable across papers. We accordingly restrict our statistical claims to the controlled ablations below, where all variants share the same data, training protocol, and evaluation code. As shown in Table II(a), the Baseline remains strong in overall trajectory accuracy and drivable-area compliance, while PAIR provides a more balanced performance profile.

---

<div style="text-align: center;">TABLE II</div>


<div style="text-align: center;">OVERALL PERFORMANCE AND SCENE-STRATIFIED BOOTSTRAP ANALYSIS ON NUSCENES.</div>


<div style="text-align: center;">(a) Overall Performance</div>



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

<div style="text-align: center;">(b) Scene-Stratified Bootstrap Significance (95% CI)</div>



| Main (Ref.) | Overall | Stop-and-Go | Interaction-High | Risk-High | Other Sig. Gains | Sig. Degradations |
|---|---|---|---|---|---|---|
| LWS (Baseline) | $Acc_{\mu,max}$ | Coll.-A/V | Coll.-A/V $Acc_{\mu,max}$ | $Acc_{\mu}$ | Safety gains in cross-strata | Trajectory (37) DAC (25) |
| EgoFiLM (LWS) | $Acc_{\mu,max}$ $Jerk_{\mu,max}$ | $L2_{1,2}$ $Acc./Jerk_{\mu,max}$ | $Acc./Jerk_{\mu,max}$ | $L2_{2}$, Coll.-A $Acc_{\mu,max}$ | Short-horizon/comfort gains in cross-strata | Trajectory (7) |
| Single (EgoFiLM) | $ADE/FDE$ $L2_{1}/L2_{3}$ | - | $ADE/FDE$ $L2_{1}/L2_{3}$ | - | $ADE/FDE/L2_{3}$ in other strata | Comfort (39) DAC-P (1) |
| PAIR (Single) | DAC-P | $ADE$ $L2_{1,2}$ | - | - | DAC/L2 gains in cross-strata | Comfort (15) |
| PAIR-only (Single-only) | - | $ADE/FDE$ $L2_{1}/L2_{3}$ | - | Coll.-V min-TTC | Trajectory gains in other strata | Comfort (22) |
| Single-only (Single) | $ADE/FDE$ $L2_{1,2,3}$ $DAC_{P,T,E}$ | - | $L2_{1}$ DAC-P | $L2_{1}$ Coll.-A | Trajectory/DAC gains in other strata | Comfort (27) $L2_{1}$ (1) |
| PAIR-only (PAIR) | $ADE/FDE$ $L2_{1,2,3}$ min-TTC | - | $ADE/FDE$ $L2_{1,2,3}$ min-TTC | min-TTC | Trajectory/TTC gains in other strata | Comfort (36) |
| PAIR $^{\dagger}$ (Baseline) | $Acc_{\mu,max}$ | Coll.-A/V $Acc_{\mu,max}$ | Coll.-A/V $Acc_{\mu,max}$ | $Acc_{\mu}$ | Safety/comfort gains in other strata | Trajectory (33) DAC (26) |
| PAIR-only $^{\dagger}$ (Baseline) | Coll.-A/V $Acc_{\mu}$ | Coll.-A/V min-TTC | Coll.-A/V $Acc_{\mu}$ | Coll.-A/V min-TTC | Safety/trajectory gains in other strata | Trajectory (15) DAC (29) Comfort (10) |

Scene-specific columns report representative significant improvements under the 95% bootstrap confidence interval; the last column summarizes significant degradations. DAC-P/T/E: pointwise/trajectory/endpoint drivable-area compliance. Coll.-A/V: any/vehicle collision rate. Accμ,max and Jerkμ,max: mean/maximum acceleration and jerk.

and PAIR-only shows advantages in short-horizon accuracy and several safety metrics.

The paired scene-level bootstrap analysis in Table II(b) reveals a clear progression across the ablations. LWS improves collision metrics mainly in Stop-and-Go and Interaction-High scenes, but introduces broad trajectory and compliance degradation. EgoFiLM yields limited gains in short-horizon accuracy and motion smoothness, whereas Single achieves significant trajectory improvements across multiple scene groups after introducing explicit dynamic–geometry interaction and temporal trend modeling, at the cost of some comfort degradation. PAIR further improves overall DAC and several Stop-and-Go trajectory metrics over Single.

Under the same interaction-token bottleneck, PAIR-only provides broader trajectory gains than Single-only and additionally improves vehicle collision and min-TTC in Risk-High scenes. Comparisons between Single-only and Single, as well as PAIR-only and PAIR, further show that exposing only  $H_{int}$ generally benefits in-domain trajectory accuracy, although with increased acceleration and jerk. Overall, explicit interaction modeling provides the major gains over latent world states alone, while polarity-aware routing contributes additional gains that are concentrated in drivable-area compliance and in Stop-and-Go and risk-sensitive groups.



### C. NAVSIM V2 Evaluation

Table III reports the NAVSIM V2 results under both zero-shot and fine-tuning protocols. LWS substantially degrades the overall planning score under both protocols, with broad reductions in safety, compliance, and comfort metrics. EgoFiLM broadly recovers these planning metrics under both protocols, while Single further improves the overall score under zero-shot and remains statistically comparable to EgoFiLM after fine-tuning, supporting the benefit of explicit interaction modeling.

PAIR exhibits a different trade-off. Compared with Single, it significantly increases Ego Progress under both protocols, while reducing several safety and comfort metrics; additional compliance degradation appears after fine-tuning. This results in a modest but significant decrease in the overall score. PAIR-only shows a similar tendency relative to Single-only: Ego Progress consistently increases, whereas the effects on other planning metrics become more pronounced after fine-tuning. These results suggest that polarity-aware routing favors a more progress-oriented planning behavior rather than uniformly optimizing all NAVSIM submetrics.

---

<div style="text-align: center;">TABLE III</div>


<div style="text-align: center;">NAVSIM-V2 OVERALL PERFORMANCE AND PAIRED BOOTSTRAP ANALYSIS.</div>



| Main (Ref.) | Protocol | Score $\uparrow$ | Sig. | EP | NFC | TTC | DAC | DDC | TLC | LK | HC | 2F-EC |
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

ZS and FT denote zero-shot and fine-tuning, respectively. Raw NAVSIM-v2 scores are reported in the Score column.  $\circ / \times /$ – denote statistically significant improvement, degradation, or no significant difference of the main model relative to the reference model under the 95% paired bootstrap confidence interval. EP: ego progress; NFC: no-at-fault collisions; TTC: time-to-collision within bound; DAC: drivable-area compliance; DDC: driving-direction compliance; TLC: traffic-light compliance; LK: lane keeping; HC: history comfort; 2F-EC: two-frame extended comfort. † denotes our proposed models.

<div style="text-align: center;">TABLE IV</div>


<div style="text-align: center;">SCENE-CONDITIONED ROUTING SHIFTS OF PAIR BRANCHES.</div>



| Model | Scene Shift | $\Delta \omega_{S}$ | $\Delta \omega_{C}$ | $\Delta \omega_{F}$ |
|---|---|---|---|---|
| PAIR | Risk-H - Risk-L | -0.0104 | +0.0119 | -0.0016 |
| PAIR | S&G - Non-S&G | -0.0223 | +0.0255 | -0.0033 |
| PAIR-only | Risk-H - Risk-L | -0.0391 | +0.0342 | +0.0049 |
| PAIR-only | S&G - Non-S&G | -0.0913 | +0.0788 | +0.0125 |

Entries denote changes in mean branch routing weight. Bold values indicate that the 95% scene-cluster bootstrap confidence interval excludes zero. S/C/F denote Stable, Conflict, and Fade branches, respectively.

The interaction-token-only variants further strengthen this tendency. Both Single-only and PAIR-only significantly increase Ego Progress relative to their full-latent counterparts, while several planning-quality metrics decrease. Together with the nuScenes results, this suggests that exposing only  $H_{int}$ can serve as an effective in-domain planning bottleneck for trajectory accuracy, but may lead to more aggressive, progress-oriented behavior under cross-domain pseudo-closed-loop evaluation. Among the interaction-based variants, Single and Single-only achieve the strongest overall NAVSIM scores, whereas the PAIR variants place greater emphasis on Ego Progress at the cost of a modest planning-quality trade-off.

### D. PAIR Routing and Semantic Analysis

Scene-conditioned routing. Table IV shows that PAIR does not collapse to a fixed branch allocation. Under stronger

<div style="text-align: center;"><img src="imgs/img_in_image_box_627_804_1112_1080.jpg" alt="Image" width="39%" /></div>



|  | Stable | Conflict | Fade |
|---|---|---|---|
| Geometry | 0.982 | 0.981 | 0.959 |
| Dynamic | 1.087 | 1.005 | 0.897 |
| Background | 0.999 | 1.008 | 1.026 |

<div style="text-align: center;">Fig. 3. Semantic analysis of PAIR: (a) semantic reference, (b) PAIR-only occlusion sensitivity, and (c) full-PAIR semantic enrichment.</div>


interaction demands, routing mass consistently shifts from Stable toward Conflict. In Stop-and-Go scenes, PAIR decreases Stable by 0.0223 while increasing Conflict by 0.0255. The redistribution is substantially stronger for PAIR-only (-0.0913/+0.0788), which additionally increases Fade by 0.0125. A similar pattern appears from Risk-Low to Risk-High scenes for PAIR-only. These results indicate that the polarity routing responds to scene-level interaction and risk rather than behaving as a static mixture.

Semantic branch sensitivity. The semantic analysis reveals two complementary forms of branch specialization. First, under PAIR-only, Conflict and Fade exhibit substan-

<div style="text-align: center;">(a) Semantic reference</div>


---

<div style="text-align: center;"><img src="imgs/img_in_image_box_107_98_1114_498.jpg" alt="Image" width="82%" /></div>


<div style="text-align: center;">Fig. 4. Qualitative PAIR branch attribution via patch-wise occlusion. Top and bottom rows show PAIR and PAIR-only, respectively. The fused map is the routing-weighted combination of Stable, Conflict, and Fade. Heatmaps are independently normalized for spatial interpretation.</div>


tially stronger visual sensitivity than Stable, reaching  $1.79\times$ and  $1.47\times$ its mean occlusion support, respectively. The absolute support values remain small, so these ratios describe relative sensitivity rather than large effect sizes. Second, semantic enrichment in full PAIR shows that Fade preferentially responds to background context ( $1.026\times$), while being relatively depleted over geometry ( $0.959\times$) and dynamic regions ( $0.897\times$). We emphasize that this semantic partition serves only as a coarse analysis reference rather than a one-to-one supervision target. Stable, Conflict, and Fade encode decision-dependent polarity roles: the same object may support multiple branches depending on its distance and interaction context. We therefore interpret these results as preference trends rather than exact semantic alignment. Nevertheless, the consistent background preference of Fade is consistent with a weak but systematic branch preference.

Qualitative branch attribution. Fig. 4 employs patchwise occlusion to analyze the spatial evidence supporting each polarity branch, where the local contribution is measured by the decrease in the contrastive routing score after masking the corresponding image region. The three branches exhibit clearly distinct spatial response patterns: Stable responds more broadly and continuously, whereas Conflict and Fade show more localized responses. PAIR and PAIR-only also exhibit different routing-mass allocations, consistent with the preceding statistical analysis. The final fused map combines the three branch-support maps according to their learned routing weights, indicating that PAIR integrates complementary polarity evidence rather than simply selecting a single branch.

### V. CONCLUSION

In this work, we introduced Polarity-Aware Interactive Routing (PAIR) for VLA-based autonomous driving. PAIR models ego-conditioned interactions between latent dynamic and geometric world states and decomposes them into Stable, Conflict, and Fade polarities before constructing planner-facing interaction tokens.



On nuScenes, explicit dynamic–geometry interaction modeling accounts for most of the improvement over exposing latent world states alone, while polarity-aware routing contributes additional but scene-dependent gains in drivable-area compliance and in Stop-and-Go and risk-sensitive groups; under the interaction-token bottleneck, PAIR-only improves several trajectory and risk-sensitive safety metrics, consistently accompanied by reduced motion comfort. We note that these gains are measured against the latent-world-state variants: relative to the baseline, the latent-reasoning variants still trade trajectory accuracy and drivable-area compliance for safety and comfort, and closing this gap remains open.

On NAVSIM V2, polarity-aware routing does not uniformly optimize planning metrics. PAIR shifts behavior toward greater ego progress while degrading safety, compliance, or comfort, and generic interaction modeling attains the stronger overall score. Mechanism analysis nevertheless shows that the learned routing is not a static mixture: stronger interaction and risk induce a systematic redistribution from Stable toward Conflict, and the branches show non-identical visual sensitivities and spatial support. The semantic enrichment differences are small in magnitude and should be read as preference trends rather than a one-to-one correspondence to the intended polarity semantics.

Overall, polarity-aware interaction offers a structured and inspectable alternative to ego-scene fusion based solely on implicit attention, but its effect is scene- and domain-dependent. Calibrating the progress-safety balance, and reducing the comfort cost of the interaction-token bottleneck, are the main directions for practical deployment. Our evaluation is also limited to front-view input and to open-loop and pseudo-closed-loop protocols; verifying whether the observed progress-oriented tendency persists under reactive closed-loop simulation remains future work.

---

## REFERENCES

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
