"""Fundamental-similarity relationship alphas (family B, area "fund").

Peers are each name's k nearest members in a ranked feature space rebuilt every 21 sessions
from data known at the rebuild (``_fund_build``): point-in-time SEC fundamentals (debt
structure, liquidity, tangibility, margins, profitability, growth, investment, R&D, size,
book-to-market), optionally concatenated with rolling betas of residual returns on rates,
credit spreads, oil and the dollar, or Barra-style exposures. Most fundamental neighbours sit
in a different 2-digit SIC (about 73%), so these graphs are not industry in disguise.

Returns are market-residual log returns (``_fund_build.resid``). Bets: propagation (the
peers' 6- or 12-1-month residual return; slow, "characteristic-peer momentum") and short
reversal of the own-minus-peer residual spread. See ``reports/relations/fund.md``.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops, relations
from veyra.research.alphas.base import alpha
from veyra.research.alphas.rx import _fund_build as fb


def _graph(p, c, kind: str, k: int, scope: str = "all") -> relations.Graph:
    def f():
        if kind == "style":
            return fb.style_graph(p, c, k, scope)
        if kind == "macro":
            return fb.macro_graph(p, c, k, scope)
        if kind == "fund_macro":
            blocks = [("f", fb.fund_block(c)), ("m", fb.macro_block(p, c))]
            return fb.combined_graph(p, c, blocks, k, scope, "fund_macro")
        return fb.fund_graph(p, c, kind, k, scope)

    return c.get(f"rx_fund_g_{kind}_{k}_{scope}", f)


def _pmom(p, c, G, w: int, skip: int = 0) -> np.ndarray:
    x = ops.ts_sum(fb.resid(c), w)
    return relations.peer_mean(G, ops.delay(x, skip) if skip else x)


@alpha("rx_fund_pmom12_1_k50", "B", "B*",
       "Fundamental kNN (k=50, all SICs) peers: propagate their 12-1 month residual return",
       horizon="1m")  # fmt: skip
def rx_fund_pmom12_1_k50(p, c):
    return _pmom(p, c, _graph(p, c, "all", 50), 231, 21)


@alpha("rx_fund_pmom12_1_fm", "B", "B*",
       "Fundamental + macro-beta kNN (k=10) peers: propagate their 12-1 month residual return",
       horizon="1m")  # fmt: skip
def rx_fund_pmom12_1_fm(p, c):
    return _pmom(p, c, _graph(p, c, "fund_macro", 10), 231, 21)


@alpha("rx_fund_rev1_style", "B", "B*",
       "Style-exposure kNN (k=10) peers: revert the 1-day own-minus-peer residual spread",
       horizon="1-5d")  # fmt: skip
def rx_fund_rev1_style(p, c):
    return -relations.peer_spread(fb.resid(c), _graph(p, c, "style", 10), 1)


@alpha("rx_fund_rev1_ops", "B", "B*",
       "Operating-profile kNN (k=10) peers: revert the 1-day own-minus-peer residual spread",
       horizon="1-5d")  # fmt: skip
def rx_fund_rev1_ops(p, c):
    return -relations.peer_spread(fb.resid(c), _graph(p, c, "ops", 10), 1)


@alpha("rx_fund_revmom_k25", "B", "B*",
       "Fundamental kNN (k=25): rank of 2-day peer-spread reversal plus rank of 126-day peer "
       "momentum", horizon="1-4w")  # fmt: skip
def rx_fund_revmom_k25(p, c):
    G = _graph(p, c, "all", 25)
    rev = -relations.peer_spread(fb.resid(c), G, 2)
    return c.rank(rev) + c.rank(_pmom(p, c, G, 126))


def _own_resid(c, x: np.ndarray, own: np.ndarray) -> np.ndarray:
    """Cross-sectional residual of x on the name's own value of the same quantity."""
    return relations.cs_resid(x, [own], c.univ & np.isfinite(own))


@alpha("rx_fund_pmom12_1_fm_xown", "B", "B*",
       "Fundamental + macro-beta kNN (k=10) peers' 12-1 month residual return, residualised on "
       "the name's own 12-1 month residual return", horizon="1m")  # fmt: skip
def rx_fund_pmom12_1_fm_xown(p, c):
    own = ops.delay(ops.ts_sum(fb.resid(c), 231), 21)
    return _own_resid(c, _pmom(p, c, _graph(p, c, "fund_macro", 10), 231, 21), own)


@alpha("rx_fund_pmom12_1_fm_bar", "B", "B*",
       "Fundamental + macro-beta kNN (k=10) peers' 12-1 month residual return, neutral to "
       "industry and all Barra styles (incl. momentum)", neutral="industry+style:barra",
       horizon="1m")  # fmt: skip
def rx_fund_pmom12_1_fm_bar(p, c):
    return _pmom(p, c, _graph(p, c, "fund_macro", 10), 231, 21)


@alpha("rx_fund_revmom_fm", "B", "B*",
       "Fundamental + macro-beta kNN (k=10): rank of 2-day peer-spread reversal plus rank of "
       "12-1 month peer momentum", horizon="1-4w")  # fmt: skip
def rx_fund_revmom_fm(p, c):
    G = _graph(p, c, "fund_macro", 10)
    rev = -relations.peer_spread(fb.resid(c), G, 2)
    return c.rank(rev) + c.rank(_pmom(p, c, G, 231, 21))


@alpha("rx_fund_revmom_k25_xown", "B", "B*",
       "Fundamental kNN (k=25): 2-day peer-spread reversal rank plus 126-day peer momentum "
       "rank residualised on own 126-day residual return", horizon="1-4w")  # fmt: skip
def rx_fund_revmom_k25_xown(p, c):
    G = _graph(p, c, "all", 25)
    R = fb.resid(c)
    rev = -relations.peer_spread(R, G, 2)
    mom = _own_resid(c, _pmom(p, c, G, 126), ops.ts_sum(R, 126))
    return c.rank(rev) + c.rank(mom)


# ---------------------------------------------------------------- siblings (ric t >= ~2)


def _rev(p, c, kind: str, k: int, w: int, scope: str = "all") -> np.ndarray:
    return -relations.peer_spread(fb.resid(c), _graph(p, c, kind, k, scope), w)


@alpha("rx_fund_rev2_k50", "B", "B*",
       "Fundamental kNN (k=50) peers: revert the 2-day own-minus-peer residual spread",
       horizon="1-5d")  # fmt: skip
def rx_fund_rev2_k50(p, c):
    return _rev(p, c, "all", 50, 2)


@alpha("rx_fund_pmom126_k25", "B", "B*",
       "Fundamental kNN (k=25) peers: propagate their 126-day residual return", horizon="1m")  # fmt: skip
def rx_fund_pmom126_k25(p, c):
    return _pmom(p, c, _graph(p, c, "all", 25), 126)


# ------------------------------------------- orthogonal to the name's own return (the "ric" part)


def _pmom_xown(p, c, G) -> np.ndarray:
    own = ops.delay(ops.ts_sum(fb.resid(c), 231), 21)
    return _own_resid(c, _pmom(p, c, G, 231, 21), own)


@alpha("rx_fund_pmom12_1_k50_xown", "B", "B*",
       "Fundamental kNN (k=50) peers' 12-1 month residual return, residualised on own 12-1",
       horizon="1m")  # fmt: skip
def rx_fund_pmom12_1_k50_xown(p, c):
    return _pmom_xown(p, c, _graph(p, c, "all", 50))


@alpha("rx_fund_revmom_fm_xown", "B", "B*",
       "Fundamental + macro-beta kNN (k=10): 2-day peer-spread reversal rank plus own-"
       "residualised 12-1 month peer momentum rank", horizon="1-4w")  # fmt: skip
def rx_fund_revmom_fm_xown(p, c):
    G = _graph(p, c, "fund_macro", 10)
    rev = -relations.peer_spread(fb.resid(c), G, 2)
    return c.rank(rev) + c.rank(_pmom_xown(p, c, G))


@alpha("rx_fund_rev1_ops_xown", "B", "B*",
       "Operating-profile kNN (k=10): 1-day peer-spread reversal residualised on own 1-day "
       "residual return (the peer part only)", horizon="1-5d")  # fmt: skip
def rx_fund_rev1_ops_xown(p, c):
    R = fb.resid(c)
    return _own_resid(c, _rev(p, c, "ops", 10, 1), -R)


@alpha("rx_fund_rev2_k25_xown", "B", "B*",
       "Fundamental kNN (k=25): 2-day peer-spread reversal residualised on own 2-day residual "
       "return", horizon="1-5d")  # fmt: skip
def rx_fund_rev2_k25_xown(p, c):
    R = fb.resid(c)
    return _own_resid(c, _rev(p, c, "all", 25, 2), -ops.ts_sum(R, 2))
