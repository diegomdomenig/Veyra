"""Similarity-peer relationship alphas (family B: B5 text peers, B9 technology-paragraph
proxy, B10 pseudo-conglomerates). Builders in ``_sim_build``; findings, the full screen log
and the variants that were evaluated and dropped as duplicates are in
``reports/relations/sim.md``.

Peer returns are market-residual log returns (``lr - beta * mkt``). Text graphs are rebuilt
monthly from each firm's latest 10-K known at the month end (point in time)."""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research import relations as R
from veyra.research.alphas.base import alpha
from veyra.research.alphas.rx import _sim_build as B

# ---------------------------------------------------------------------------- helpers


def _res(c) -> np.ndarray:
    return c.get("rx_sim_res", lambda: c.lr - c.beta * c.mkt[:, None])


def _vol(c) -> np.ndarray:
    return c.get("rx_sim_vol", lambda: ops.ts_std(_res(c), 63, 30))


def _cum(c, w: int, skip: int = 0) -> np.ndarray:
    def f():
        x = ops.ts_sum(_res(c), w)
        return x - ops.ts_sum(_res(c), skip) if skip else x

    return c.get(f"rx_sim_cum_{w}_{skip}", f)


def _text(p, c, kind: str, k: int, outside: str | None = None) -> R.Graph:
    key = f"rx_sim_g_{kind}_{k}_{outside}"
    if key not in c._cache:
        c._cache[key] = B.text_graph(p, kind, k=k, outside=outside)
    return c._cache[key]


def _peer(p, c, kind: str, k: int, x_key: str, x_fn, outside: str | None = None) -> np.ndarray:
    return c.get(f"rx_sim_pm_{kind}_{k}_{outside}_{x_key}",
                 lambda: R.peer_mean(_text(p, c, kind, k, outside), x_fn()))  # fmt: skip


def _zmean(c, parts: list[np.ndarray]) -> np.ndarray:
    with np.errstate(invalid="ignore"):
        return np.nanmean(np.stack([ops.cs_zscore(x, c.univ) for x in parts]), axis=0)


def _leadlag(p, c) -> np.ndarray:
    """Vol-scaled peer residual return of the day over the top-5 business-text peers."""
    return _peer(p, c, "bus", 5, "res_vs", lambda: _res(c) / _vol(c))


def _txt_mom126(p, c) -> np.ndarray:
    return _peer(p, c, "bus", 10, "cum126", lambda: _cum(c, 126))


def _txt_mom12_1(p, c) -> np.ndarray:
    return _peer(p, c, "bus", 10, "cum252_21", lambda: _cum(c, 252, 21))


def _risk_mom126(p, c) -> np.ndarray:
    return _peer(p, c, "risk", 10, "cum126", lambda: _cum(c, 126))


def _xown(c, x: np.ndarray) -> np.ndarray:
    """Cross-sectional residual on own 6-month and 12-1 month residual return."""
    return R.cs_resid(x, [_cum(c, 126), _cum(c, 252, 21)], c.univ)


def _pc(p, c) -> dict[str, np.ndarray]:
    if "rx_sim_pc" not in c._cache:
        start = max(0, c.start_row - 300)
        c._cache["rx_sim_pc"] = B.pseudo_conglomerate(p, _res(c), start)
    return c._cache["rx_sim_pc"]


# ---------------------------------------------------------------------------- short horizon


@alpha("rx_sim_txt_leadlag_xown", "B", "B5",
       "10-K business-text peers (top 5): vol-scaled peer residual return of the day, "
       "residualised on the own vol-scaled return (pure lead-lag, propagation)",
       horizon="1d")  # fmt: skip
def rx_sim_txt_leadlag_xown(p, c):
    return R.cs_resid(_leadlag(p, c), [_res(c) / _vol(c)], c.univ)


@alpha("rx_sim_txt_rev1_vs", "B", "B5",
       "10-K business-text peers (top 10): minus the vol-scaled own-minus-peer residual return "
       "of the day (peer-spread reversal)", horizon="1d")  # fmt: skip
def rx_sim_txt_rev1_vs(p, c):
    x = _res(c)
    return -(x - _peer(p, c, "bus", 10, "res", lambda: x)) / _vol(c)


@alpha("rx_sim_txt_rev10_o3", "B", "B5",
       "10-K business-text peers outside own SIC3 (top 10): minus 10-day own-minus-peer "
       "residual return (peer-spread reversal)", horizon="1w")  # fmt: skip
def rx_sim_txt_rev10_o3(p, c):
    x10 = _cum(c, 10)
    return -(x10 - _peer(p, c, "bus", 10, "cum10", lambda: x10, outside="sic3"))


# ---------------------------------------------------------------------------- slow propagation


@alpha("rx_sim_txt_mom_combo", "B", "B5,B9",
       "Average z of text-peer momentum: business-text peer 6m and 12-1m, risk-text peer 6m, "
       "R&D-text peer 12-1m residual returns (propagation)", horizon="1-3m")  # fmt: skip
def rx_sim_txt_mom_combo(p, c):
    return _zmean(c, [_txt_mom126(p, c), _txt_mom12_1(p, c), _risk_mom126(p, c),
                      rx_sim_rd_mom12_1(p, c)])  # fmt: skip


@alpha("rx_sim_txt_mom_combo_xown", "B", "B5,B9",
       "Text-peer momentum composite (rx_sim_txt_mom_combo) residualised on own 6-month and "
       "12-1 month residual return (pure propagation)", horizon="1-3m")  # fmt: skip
def rx_sim_txt_mom_combo_xown(p, c):
    return _xown(c, rx_sim_txt_mom_combo(p, c))


@alpha("rx_sim_rd_mom12_1", "B", "B9",
       "R&D/technology-paragraph text peers (top 10, B9 proxy): peer 12-1 month residual "
       "return (propagation)", horizon="1-3m")  # fmt: skip
def rx_sim_rd_mom12_1(p, c):
    return _peer(p, c, "rd", 10, "cum252_21", lambda: _cum(c, 252, 21))


@alpha("rx_sim_pc_other126", "B", "B10",
       "Pseudo-conglomerate (NNLS style weights on leave-one-out SIC2 portfolios): 6-month "
       "return of the firm's other industries (propagation)", horizon="1-3m")  # fmt: skip
def rx_sim_pc_other126(p, c):
    return ops.ts_sum(_pc(p, c)["other"], 126)
