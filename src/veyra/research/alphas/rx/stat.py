"""Price-learned relationship alphas (family B, area "stat"): graphs estimated from returns
alone - rolling return-correlation peers, within-industry lead-lag, lag betas - and the
expressions built on them. Builders live in ``rx/_stat_build.py``; findings and every screen
are in ``reports/relations/stat.md``.

Graphs are rebuilt every 21 sessions from the trailing 252 sessions (data up to the rebuild
row) and applied unchanged until the next rebuild, so every score at row t uses rows <= t.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops, relations
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.alphas.rx import _stat_build as sb
from veyra.research.panel import Panel

EVERY = 21


def _start(c: Ctx, back: int = 300) -> int:
    return max(c.start_row - back, 0)


def _pcares(p: Panel, c: Ctx) -> np.ndarray:
    """Statistical-factor (15 PCs, re-estimated every 21 sessions) residual log returns."""
    return c.get("rx_stat_pcares", lambda: sb.pca_resid(p, c.lr, _start(c, 600)))


def _corr_graph(p: Panel, c: Ctx, k: int = 10) -> relations.Graph:
    key = f"rx_stat_corr_k{k}"
    if key not in c._cache:
        c._cache[key] = relations.corr_graph(p, c.lr, window=252, k=k, every=EVERY,
                                             start_row=_start(c, 30))  # fmt: skip
    return c._cache[key]


def _mom12_1(c: Ctx) -> np.ndarray:
    return c.get("rx_stat_mom12_1", lambda: ops.ts_sum(c.lr, 252) - ops.ts_sum(c.lr, 21))


@alpha("rx_stat_peer_mom", "B", "B4",
       "Correlation peers (top 10 by 252d return corr): corr-weighted mean of the peers' 12-1 "
       "momentum (propagate)", horizon="1m")  # fmt: skip
def rx_stat_peer_mom(p, c):
    return relations.peer_mean(_corr_graph(p, c), _mom12_1(c))


@alpha("rx_stat_lagbeta_ind", "B", "B2,B15",
       "Industry lag beta: gamma of r_i,t on the SIC2 mean return at t-1 (contemporaneous "
       "partialled out, 252d) times today's industry return (propagate)", horizon="1d")  # fmt: skip
def rx_stat_lagbeta_ind(p, c):
    return sb.lag_beta_signal(c.lr, c.ind_lr)


@alpha("rx_stat_ll_sic", "B", "B3",
       "Within-SIC2 lead-lag graph on PCA residuals (top 5 leaders by corr(r_i,t, r_j,t-1)): "
       "mean of the leaders' EWMA(2) log return (propagate)", horizon="1w")  # fmt: skip
def rx_stat_ll_sic(p, c):
    E = _pcares(p, c)
    G = c.get("rx_stat_ll_sic_g", lambda: sb.leadlag_graph(
        p, E, _start(c, 30), k=5, mode="lag", within=c.sic))  # fmt: skip
    return relations.peer_mean(G, ops.ewm(c.lr, 2.0))


def _pc_corr_graph(p: Panel, c: Ctx) -> relations.Graph:
    """Top-10 correlation peers measured on PCA residual returns."""
    key = "rx_stat_pccorr_k10"
    if key not in c._cache:
        c._cache[key] = relations.corr_graph(p, _pcares(p, c), window=252, k=10, every=EVERY,
                                             start_row=_start(c, 30))  # fmt: skip
    return c._cache[key]


@alpha("rx_stat_lagbeta_mkt", "B", "B2",
       "Dimson lag beta on the market: gamma of r_i,t on the EW market at t-1 (252d, "
       "contemporaneous partialled out) times today's market return (propagate)",
       horizon="1d")  # fmt: skip
def rx_stat_lagbeta_mkt(p, c):
    return sb.lag_beta_signal(c.lr, c.mkt)


@alpha("rx_stat_lagbeta_peer", "B", "B2,B4",
       "Lag beta on the correlation-peer basket (top 10 corr peers): gamma of r_i,t on the "
       "peer mean return at t-1 times the peer mean return today (propagate)", horizon="1d")  # fmt: skip
def rx_stat_lagbeta_peer(p, c):
    return sb.lag_beta_signal(c.lr, relations.peer_mean(_corr_graph(p, c), c.lr))


@alpha("rx_stat_pcpeer_rev1", "B", "B*",
       "Residual-correlation peers (top 10 by PCA-residual corr): minus own 1d return minus "
       "the peers' mean 1d return (revert)", horizon="1d")  # fmt: skip
def rx_stat_pcpeer_rev1(p, c):
    return -relations.peer_spread(c.lr, _pc_corr_graph(p, c), 1)


@alpha("rx_stat_attn_rev1", "B", "B2",
       "Correlation peers: own-minus-peer 1d return times the attention gap (mean log peer "
       "63d trade count - log own): names traded more than their peers revert toward them, "
       "less-traded ones continue (revert/propagate)", horizon="1d")  # fmt: skip
def rx_stat_attn_rev1(p, c):
    G = _corr_graph(p, c)
    ltr = np.log(ops.ts_mean(p.trades.astype(np.float64), 63))
    gap = relations.peer_mean(G, ltr) - ltr
    return relations.peer_spread(c.lr, G, 1) * gap


@alpha("rx_stat_pcpeer_ou", "B", "B*",
       "Residual-correlation peers: minus the OU s-score (60d AR(1), half-life <= 10) of the "
       "PCA residual hedged on the peers' mean residual (126d beta) (revert)", horizon="1w")  # fmt: skip
def rx_stat_pcpeer_ou(p, c):
    E = _pcares(p, c)
    h = relations.hedged_residual(E, relations.peer_mean(_pc_corr_graph(p, c), E), 126)
    s, _ = relations.ou_sscore(h, 60, 10)
    return -s


@alpha("rx_stat_peer_mom_xown", "B", "B4",
       "Correlation peers (top 10): peers' corr-weighted 12-1 momentum, residualised each day "
       "on the name's own 12-1 momentum (cross-sectional OLS) (propagate)", horizon="1m")  # fmt: skip
def rx_stat_peer_mom_xown(p, c):
    m = _mom12_1(c)
    pm = relations.peer_mean(_corr_graph(p, c), m)
    univ = c.univ.copy()
    univ[: c.start_row] = False
    return relations.cs_resid(pm, [m], univ)


@alpha("rx_stat_coint", "B", "B*",
       "Cointegrated within-SIC2 pairs (Engle-Granger on 252d log price, ADF t <= -3.34, "
       "half-life 2-20d, up to 3 pairs per name, re-formed every 21d): minus the mean spread "
       "z-score over the name's pairs (revert)", horizon="2w")  # fmt: skip
def rx_stat_coint(p, c):
    from veyra.research.pairs import Params

    prm = Params(adf_max=-3.34, half_life=(2.0, 20.0))
    return -c.get("rx_stat_coint", lambda: sb.coint_signal(p, _start(c, 30), prm, max_pairs=3))
