"""Polarity-Aware Interactive Routing (PAIR) - 参考实现

论文：Polarity-Aware Interactive Routing for VLA-Based Autonomous Driving
      (arXiv:2612.40282v1, Xin Li & Changmook Kang, Hanyang University)

框架判定：核心机制是神经网络模块（跨 horizon cross-attention、极性专家、
soft routing、FiLM、token pooling、prior-KL 正则），按 paper-analyzer §8.1
使用 PyTorch 2.x。

实现范围：PAIR 模块本身（论文 III-B 节）+ 训练用的 self-anchored polarity
prior 与 L_pol（含 detached 处理）；论文未给出的细节（标量特征的精确定义、
token pooling 结构、辅助正则权重、总损失权重）按论文文字做最小合理假设，
在代码中用 ASSUMPTION 注明，并在分析报告第 6 章列出。

环境：Python 3.12 / PyTorch 2.x（CPU 可跑）
运行：uv run --with torch python pair_reference.py
"""

from __future__ import annotations

from dataclasses import dataclass

import torch
import torch.nn as nn
import torch.nn.functional as F


@dataclass
class PAIRConfig:
    """PAIR 模块配置（维度示例值按论文 Fig. 2 常见规模选取）。"""

    d_model: int = 128
    d_geo: int = 128
    d_ego: int = 64
    n_dyn: int = 36
    n_geo: int = 12
    n_int_tokens: int = 8
    n_heads: int = 4
    hidden: int = 256
    n_polarities: int = 3
    prior_temperature: float = 0.5
    eps: float = 1e-6


class HorizonCrossInteraction(nn.Module):
    """III-B1 第一步：每个 horizon 内 dynamic(query)-geometry(key/value) 交叉注意。

    对应原文 I_tau = H_dyn^tau + A_tau，再经 f_rel 做残差细化：
        I_tau = base + f_rel(base),  base = H_dyn^tau + A_tau
    ASSUMPTION：OCR 原文该式出现两次（疑似排版重复），按「基础残差 + 细化残差」实现。
    """

    def __init__(self, cfg: PAIRConfig) -> None:
        super().__init__()
        self.geo_proj = nn.Linear(cfg.d_geo, cfg.d_model)
        self.attn = nn.MultiheadAttention(
            cfg.d_model, cfg.n_heads, batch_first=True, dropout=0.0
        )
        self.norm = nn.LayerNorm(cfg.d_model)
        self.rel_refine = nn.Sequential(
            nn.Linear(cfg.d_model, cfg.d_model),
            nn.GELU(),
            nn.Linear(cfg.d_model, cfg.d_model),
        )

    def forward(self, dyn_h: torch.Tensor, geo: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        """dyn_h: (B, T_h, D)；geo: (B, N_geo, D_geo) → (I_tau, A_tau) 均为 (B, T_h, D)。"""
        kv = self.geo_proj(geo)
        attn_out, _ = self.attn(dyn_h, kv, kv, need_weights=False)
        base = dyn_h + attn_out
        i_tau = base + self.rel_refine(self.norm(base))
        return i_tau, attn_out


class TrendFeatureBuilder(nn.Module):
    """III-B1 第二步：时间差分特征 + 标量描述子 → z_t, z_sc。

    ASSUMPTION（论文只给文字描述）：
    - 标量特征 9 维：3 个 horizon 的 ego-interaction 余弦相似度 a_tau、
      3 个两两跨 horizon 余弦相似度 (c_sm, c_ml, c_sl)、3 个 horizon 归一化 L2 幅值 m_tau；
    - trend MLP 输入为 [I_s, I_m, I_l, Δ1, Δ2, Δg, Δc] 展平后的向量；
    - scalar MLP 为轻量两层 MLP。
    """

    def __init__(self, cfg: PAIRConfig) -> None:
        super().__init__()
        self.cfg = cfg
        self.horizons_per = cfg.n_dyn // 3
        flat_dim = 7 * self.horizons_per * cfg.d_model  # I_s,I_m,I_l,Δ1,Δ2,Δg,Δc（每个 horizon 组 T_h 个 token）
        self.trend_mlp = nn.Sequential(
            nn.LayerNorm(flat_dim),
            nn.Linear(flat_dim, cfg.hidden),
            nn.GELU(),
            nn.Linear(cfg.hidden, cfg.d_model),
        )
        self.ego_proj = nn.Linear(cfg.d_ego, cfg.d_model)
        self.scalar_mlp = nn.Sequential(
            nn.Linear(9, cfg.hidden // 4),
            nn.GELU(),
            nn.Linear(cfg.hidden // 4, cfg.d_model),
        )

    def _pool(self, x: torch.Tensor) -> torch.Tensor:
        return x.mean(dim=1)

    def scalar_features(
        self, i_s: torch.Tensor, i_m: torch.Tensor, i_l: torch.Tensor, ego: torch.Tensor
    ) -> dict[str, torch.Tensor]:
        e = F.normalize(self.ego_proj(ego), dim=-1, eps=self.cfg.eps)
        ps, pm, pl = (F.normalize(self._pool(t), dim=-1, eps=self.cfg.eps) for t in (i_s, i_m, i_l))
        a_s, a_m, a_l = (F.cosine_similarity(e, p, dim=-1) for p in (ps, pm, pl))
        c_sm = F.cosine_similarity(ps, pm, dim=-1)
        c_ml = F.cosine_similarity(pm, pl, dim=-1)
        c_sl = F.cosine_similarity(ps, pl, dim=-1)
        m_s = self._pool(i_s).norm(dim=-1) / (self.cfg.d_model ** 0.5)
        m_m = self._pool(i_m).norm(dim=-1) / (self.cfg.d_model ** 0.5)
        m_l = self._pool(i_l).norm(dim=-1) / (self.cfg.d_model ** 0.5)
        scalars = torch.stack(
            [a_s, a_m, a_l, c_sm, c_ml, c_sl, m_s, m_m, m_l], dim=-1
        )
        return {
            "scalars": scalars,
            "a_s": a_s, "a_m": a_m, "a_l": a_l,
            "c_sm": c_sm, "c_ml": c_ml, "c_sl": c_sl,
            "m_s": m_s, "m_m": m_m, "m_l": m_l,
        }

    def forward(
        self, i_s: torch.Tensor, i_m: torch.Tensor, i_l: torch.Tensor, ego: torch.Tensor
    ) -> tuple[torch.Tensor, dict[str, torch.Tensor]]:
        d1 = i_m - i_s
        d2 = i_l - i_m
        dg = i_l - i_s
        dc = d2 - d1
        flat = torch.cat([i_s, i_m, i_l, d1, d2, dg, dc], dim=-1).flatten(1)
        z_trend = self.trend_mlp(flat)
        sf = self.scalar_features(i_s, i_m, i_l, ego)
        # 梯度不进入标量特征的 prior 计算不影响此处：z_sc 保留梯度
        z_scalar = self.scalar_mlp(sf["scalars"])
        return torch.cat([z_trend, z_scalar], dim=-1), sf  # (B, 2*D)


class PolarityRouting(nn.Module):
    """III-B1 第三/四步：三极性专家 + soft routing gate + residual/FiLM + token pooling。

    对应原文：
      z_p = f_p(x_PAIR), omega = softmax(gate(x_PAIR)), z_mix = sum omega_p z_p
      z_tilde = FiLM(z_mix + f_fuse(z_mix), e)
      H_int = TokenPool(z_tilde)   （长度 L_int）
    ASSUMPTION：token pooling 用一层线性映射到 L_int × D（原文未给结构）。
    """

    def __init__(self, cfg: PAIRConfig) -> None:
        super().__init__()
        self.cfg = cfg
        in_dim = 2 * cfg.d_model
        self.experts = nn.ModuleList(
            [
                nn.Sequential(
                    nn.Linear(in_dim, cfg.hidden),
                    nn.GELU(),
                    nn.Linear(cfg.hidden, cfg.d_model),
                )
                for _ in range(cfg.n_polarities)
            ]
        )
        self.gate = nn.Linear(in_dim, cfg.n_polarities)
        self.fuse = nn.Sequential(
            nn.Linear(cfg.d_model, cfg.d_model),
            nn.GELU(),
            nn.Linear(cfg.d_model, cfg.d_model),
        )
        self.film = nn.Linear(cfg.d_ego, 2 * cfg.d_model)
        self.pool = nn.Linear(cfg.d_model, cfg.n_int_tokens * cfg.d_model)

    def forward(
        self, x_pair: torch.Tensor, ego: torch.Tensor
    ) -> tuple[torch.Tensor, torch.Tensor, list[torch.Tensor]]:
        expert_outs = [expert(x_pair) for expert in self.experts]  # list of (B, D)
        logits = self.gate(x_pair)
        omega = F.softmax(logits, dim=-1)  # (B, 3)
        stacked = torch.stack(expert_outs, dim=1)  # (B, 3, D)
        z_mix = (omega.unsqueeze(-1) * stacked).sum(dim=1)
        residual = z_mix + self.fuse(z_mix)
        gamma_beta = self.film(ego)
        gamma, beta = gamma_beta.chunk(2, dim=-1)
        z_tilde = gamma * residual + beta
        tokens = self.pool(z_tilde).view(
            z_tilde.shape[0], self.cfg.n_int_tokens, self.cfg.d_model
        )
        return tokens, omega, expert_outs


class SelfAnchoredPolarityPrior(nn.Module):
    """III-B2：训练期自锚定极性先验与置信度（无参数，detached 使用）。

    r_S = a_bar + c_bar - |d_a| - |d_m|
    r_C = -a_l + ReLU(d_a) + 0.5 * (1 - c_bar)
    r_F = d_m + 0.5 * (c_sm - c_ml)
    q = softmax(tanh([r_S, r_C, r_F]) / T_p)
    kappa = 1 - H(q) / log 3
    """

    def __init__(self, temperature: float = 0.5, eps: float = 1e-6) -> None:
        super().__init__()
        self.temperature = temperature
        self.eps = eps

    @torch.no_grad()
    def forward(self, sf: dict[str, torch.Tensor]) -> tuple[torch.Tensor, torch.Tensor]:
        a_bar = (sf["a_s"] + sf["a_m"] + sf["a_l"]) / 3.0
        c_bar = (sf["c_sm"] + sf["c_ml"]) / 2.0
        d_a = sf["a_l"] - sf["a_s"]
        d_m = (sf["m_s"] - sf["m_l"]) / (sf["m_s"].abs() + self.eps)
        r_s = a_bar + c_bar - d_a.abs() - d_m.abs()
        r_c = -sf["a_l"] + F.relu(d_a) + 0.5 * (1.0 - c_bar)
        r_f = d_m + 0.5 * (sf["c_sm"] - sf["c_ml"])
        logits = torch.stack([r_s, r_c, r_f], dim=-1)
        q = F.softmax(torch.tanh(logits) / max(self.temperature, self.eps), dim=-1)
        entropy = -(q * (q.clamp_min(self.eps).log())).sum(dim=-1)
        kappa = (1.0 - entropy / torch.log(torch.tensor(3.0, device=q.device))).clamp(0.0, 1.0)
        return q, kappa


def polarity_consistency_loss(
    q: torch.Tensor, omega: torch.Tensor, kappa: torch.Tensor, eps: float = 1e-6
) -> torch.Tensor:
    """置信度加权 KL 对齐损失：L_pol = sum_i kappa_i KL(q_i || omega_i) / (sum_i kappa_i + eps)。"""
    kl = (q * (q.clamp_min(eps).log() - omega.clamp_min(eps).log())).sum(dim=-1)
    return (kappa * kl).sum() / (kappa.sum() + eps)


def auxiliary_regularizers(
    omega: torch.Tensor,
    expert_outs: list[torch.Tensor],
    h_int: torch.Tensor,
    *,
    w_balance: float = 1e-2,
    w_separation: float = 1e-2,
    w_sharpness: float = 1e-2,
    w_diversity: float = 1e-2,
) -> torch.Tensor:
    """III-B2 提到的辅助正则（论文未给具体形式/权重；以下为最小合理实现）。

    - balance：batch 平均路由权重的均匀性（弱平衡目标）
    - separation：三专家输出的两两余弦相似度惩罚
    - sharpness：路由熵惩罚（鼓励清晰路由）
    - diversity：interaction token 在 token 维度上的多样性
    """
    mean_omega = omega.mean(dim=0)
    balance = ((mean_omega - 1.0 / omega.shape[-1]) ** 2).sum()
    ex = torch.stack(expert_outs, dim=1)  # (B, 3, D)
    ex_n = F.normalize(ex, dim=-1, eps=1e-6)
    sim = ex_n @ ex_n.transpose(1, 2)  # (B, 3, 3)
    separation = (sim.sum(dim=(1, 2)) - 3.0).mean() / 6.0
    entropy = -(omega.clamp_min(1e-6).log() * omega).sum(dim=-1).mean()
    sharpness = entropy / torch.log(torch.tensor(float(omega.shape[-1]), device=omega.device))
    tok_n = F.normalize(h_int, dim=-1, eps=1e-6)
    gram = tok_n @ tok_n.transpose(1, 2)
    n = h_int.shape[1]
    diversity = (gram.sum(dim=(1, 2)) - n).mean() / max(n * (n - 1), 1)
    return (
        w_balance * balance
        + w_separation * separation
        + w_sharpness * sharpness
        + w_diversity * diversity
    )


class PAIRModule(nn.Module):
    """PAIR 主干：H_dyn (36) + H_geo (12) + ego (64) → H_int (L_int × D)。"""

    def __init__(self, cfg: PAIRConfig | None = None) -> None:
        super().__init__()
        self.cfg = cfg or PAIRConfig()
        if self.cfg.n_dyn % 3 != 0:
            raise ValueError("cfg.n_dyn 必须能被 3 整除（short/mid/long 三个 horizon）")
        self.cross = HorizonCrossInteraction(self.cfg)
        self.trend = TrendFeatureBuilder(self.cfg)
        self.routing = PolarityRouting(self.cfg)
        self.prior = SelfAnchoredPolarityPrior(self.cfg.prior_temperature, self.cfg.eps)

    def forward(
        self,
        h_dyn: torch.Tensor,
        h_geo: torch.Tensor,
        ego: torch.Tensor,
        *,
        compute_prior: bool = True,
    ) -> dict[str, object]:
        per = self.cfg.n_dyn // 3
        dyn_groups = h_dyn.split(per, dim=1)
        i_list = [self.cross(g, h_geo)[0] for g in dyn_groups]
        i_s, i_m, i_l = i_list
        x_pair, sf = self.trend(i_s, i_m, i_l, ego)
        h_int, omega, expert_outs = self.routing(x_pair, ego)
        out: dict[str, object] = {
            "h_int": h_int,
            "omega": omega,
            "expert_outs": expert_outs,
            "scalar_features": sf["scalars"],
        }
        if compute_prior:
            q, kappa = self.prior(sf)
            out["q"] = q
            out["kappa"] = kappa
        return out


def _demo() -> None:
    """最小可跑验证：小尺寸随机张量前向 + 损失 + 反向传播。"""
    torch.manual_seed(0)
    cfg = PAIRConfig(d_model=32, d_geo=24, d_ego=16, n_dyn=6, n_geo=4,
                     n_int_tokens=4, n_heads=2, hidden=48, prior_temperature=0.5)
    model = PAIRModule(cfg)
    b = 2
    h_dyn = torch.randn(b, cfg.n_dyn, cfg.d_model, requires_grad=True)
    h_geo = torch.randn(b, cfg.n_geo, cfg.d_geo)
    ego = torch.randn(b, cfg.d_ego)
    out = model(h_dyn, h_geo, ego)
    h_int = out["h_int"]
    omega = out["omega"]
    q = out["q"]
    kappa = out["kappa"]
    loss_pol = polarity_consistency_loss(q, omega, kappa)
    loss_aux = auxiliary_regularizers(omega, out["expert_outs"], h_int)
    loss = loss_pol + loss_aux + h_int.pow(2).mean() * 0.01
    loss.backward()
    assert h_int.shape == (b, cfg.n_int_tokens, cfg.d_model)
    assert omega.shape == (b, 3) and q.shape == (b, 3) and kappa.shape == (b,)
    assert h_dyn.grad is not None and torch.isfinite(h_dyn.grad).all()
    print("PAIR demo OK:")
    print("  h_int:", tuple(h_int.shape))
    r3 = lambda t: (torch.round(t.detach() * 1000) / 1000).tolist()
    print("  omega:", r3(omega))
    print("  q    :", r3(q))
    print("  kappa:", r3(kappa))
    print("  loss_pol:", round(float(loss_pol.detach()), 4), "loss_aux:", round(float(loss_aux.detach()), 4))
    print("  params:", sum(p.numel() for p in model.parameters()))


if __name__ == "__main__":
    _demo()
