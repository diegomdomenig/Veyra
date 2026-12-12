"""Common-ownership relationship alphas (family B, idea B12 and holder-flow propagation).

Graph: ``press`` from ``rx/_own_build.py``. A stock's peers are its 13F holders' other
positions: A_ij = sum_f (V_fi / MC_i) (V_fj / AUM_f), over active filers (at most 500
positions). Each quarter's graph is known on the second session after the 45-day filing
deadline. Text-era filings cover report quarters up to 2013-Q1 and the XML data sets the
quarters after. The peer mean is the leave-one-out return of the portfolios of the stock's
holders, weighted by how much of the stock each holder owns.

Screens (reports/relations/own.md) found no Antón-Polk reversal on co-holding graphs (fcap,
cosine, common-holder count): those graphs are nearly complete, and their spreads are own
reversal. The holder-portfolio graph carries a propagation effect instead: a stock whose
holders' portfolios rose relative to it tends to rise next.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import alpha

W_PRESS = (1, 21)


def _press(p, c, which: str = "active", exsic: bool = False, src: str = "lr"
           ) -> dict[int, np.ndarray]:  # fmt: skip
    """{w: peer mean of the w-session log return over the press graph}: ``which`` filer set
    (rx/_own_build.FILERS), ``exsic`` drops same-SIC2 peers, ``src`` "rel" uses returns
    relative to the SIC2 mean."""

    def f():
        from veyra.research.alphas.rx import _own_build as b  # lazy: avoids import cycles

        base = c.lr if src == "lr" else c.rel_lr
        cums = [ops.ts_sum(base, w) for w in W_PRESS]
        return np.stack(b.dense_mean(p, cums, kind="press", which=which, exsic=exsic))

    arr = c.get(f"rx_own_press_{which}_{int(exsic)}_{src}", f)
    return dict(zip(W_PRESS, arr, strict=True))


@alpha("rx_own_press_peer21", "B", "B12",
       "13F holder-portfolio graph (active filers): propagate the holders' other stocks' "
       "21-session return (peer mean)", horizon="1-4w")  # fmt: skip
def rx_own_press_peer21(p, c):
    return _press(p, c)[21]


def _orth(c, x: np.ndarray, ws: tuple[int, ...], key: str) -> np.ndarray:
    """Per-session cross-sectional residual of x on own w-session returns (each w in ``ws``)
    and the SIC2 mean return over the longest w."""
    from veyra.research.relations import cs_resid

    def f():
        xs = [ops.ts_sum(c.lr, w) for w in ws] + [ops.ts_sum(c.ind_lr, max(ws))]
        return cs_resid(x, xs, c.univ)

    return c.get(key, f)


@alpha("rx_own_press_peer21_orth", "B", "B12",
       "13F holder-portfolio graph (active filers): holders' 21-session peer return, "
       "cross-sectionally orthogonalised to own 5/21-session and SIC2 21-session returns",
       horizon="1-4w")  # fmt: skip
def rx_own_press_peer21_orth(p, c):
    return _orth(c, _press(p, c)[21], (21, 5), "rx_own_press_peer21_orth")


@alpha("rx_own_press_peer1_orth", "B", "B12",
       "13F holder-portfolio graph (active filers): holders' 1-session peer return, "
       "cross-sectionally orthogonalised to own 1/5-session and SIC2 5-session returns",
       horizon="1-5d")  # fmt: skip
def rx_own_press_peer1_orth(p, c):
    return _orth(c, _press(p, c)[1], (5, 1), "rx_own_press_peer1_orth")


# ---- reversal-like spread: net P&L 0.96 correlated with rev_21d, kept as the one
# representative of the spread family (screen ric5 t 3.7, gross Sharpe 1.10); the plain,
# cross-SIC and 1-day spreads were duplicates of rev_21d / rev_1d / rev_5d and removed


@alpha("rx_own_press_hiturn_spread21", "B", "B12",
       "13F holder-portfolio graph (high-turnover active filers): minus own-minus-peer "
       "21-session return spread", horizon="1-4w")  # fmt: skip
def rx_own_press_hiturn_spread21(p, c):
    return -(ops.ts_sum(c.lr, 21) - _press(p, c, which="hiturn")[21])


# ---- one-day propagation


@alpha("rx_own_press_peer1", "B", "B12",
       "13F holder-portfolio graph (active filers): propagate the holders' other stocks' "
       "1-session return", horizon="1-5d")  # fmt: skip
def rx_own_press_peer1(p, c):
    return _press(p, c)[1]


@alpha("rx_own_press_rel_peer1", "B", "B12",
       "13F holder-portfolio graph (active filers): propagate the holders' other stocks' "
       "1-session return relative to their SIC2 means", horizon="1-5d")  # fmt: skip
def rx_own_press_rel_peer1(p, c):
    return _press(p, c, src="rel")[1]
