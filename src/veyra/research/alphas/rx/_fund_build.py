"""Builders for the fundamental-similarity relationship alphas (``rx/fund.py``).

Graphs are rebuilt every 21 sessions from data known at the rebuild session t
(``relations.from_rows``) and are kNN graphs in a standardised feature space:

- **fundamental features** (``FEATURES``) from point-in-time SEC fundamentals
  (``ctx.fund``): leverage and debt structure, liquidity, asset tangibility, margins,
  profitability, growth, capex and R&D intensity, size and book-to-market. Each feature is
  ranked across the session's members into [-0.5, 0.5]; a missing feature is set to the
  median (0) and names with fewer than 60% of the set's features known get no edges;
- **macro exposures**: multivariate betas of market-residual returns on daily changes of the
  10-year Treasury yield, the 10y-2y slope, the Baa-Treasury credit spread, WTI oil and the
  broad trade-weighted dollar, over the 252 sessions *before* t (FRED close series as known
  at each session via ``veyra.macro.asof``: the close of day d is known on d+1, so the
  window ends at t-1);
- **style exposures** (``veyra.research.risk.exposure``) at t.

Neighbours are the ``k`` nearest members by Euclidean distance (scaled by sqrt(dim)),
optionally restricted to the same 2-digit SIC (``scope="in"``) or to other SICs
(``scope="out"``); the edge weight is ``exp(-d / median kNN distance)``.
"""

from __future__ import annotations

import warnings

import numpy as np

from veyra.research import ops, relations
from veyra.research.alphas.base import Ctx
from veyra.research.panel import Panel

EVERY = 21

# name -> (numerator items, denominator item / transform)
DEBT = ("lev", "ltd", "cash", "curr", "stl", "tang", "size")
OPS = ("gm", "om", "roa", "cfoa", "growth", "capex", "rnd", "turn")
ALL = (*DEBT, *OPS, "bm", "inv", "rec", "div")
NONPRICE = tuple(x for x in ALL if x not in ("size", "bm"))  # for valuation gaps
FEATURE_SETS = {"debt": DEBT, "ops": OPS, "all": ALL, "np": NONPRICE}

MACRO = ("DGS10", "DGS2", "BAA10Y", "DCOILWTICO", "DTWEXBGS")
STYLE_SET = ("beta", "resvol", "size", "liquidity", "mom", "ltrev", "divyld", "btop", "eyield",
             "leverage", "growth")  # fmt: skip


def _div(a, b, pos=True):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where((b > 0) if pos else (b != 0), a / b, np.nan)


def _log(x):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x > 0, np.log(x), np.nan)


def feature_row(c: Ctx, name: str, t: int, cols: np.ndarray) -> np.ndarray:
    """Raw feature ``name`` at session t for the given columns."""

    def f(item, row=t):
        return c.fund(item)[row, cols]

    assets = f("assets")
    if name == "lev":
        liab = f("liabilities")
        liab = np.where(np.isfinite(liab), liab, assets - f("equity"))
        return _div(liab, assets)
    if name == "ltd":
        return _div(np.nan_to_num(f("lt_debt")), assets)
    if name == "cash":
        return _div(f("cash"), assets)
    if name == "curr":
        return _log(_div(f("current_assets"), f("current_liabilities")))
    if name == "stl":  # short-term share of liabilities
        liab = f("liabilities")
        liab = np.where(np.isfinite(liab), liab, assets - f("equity"))
        return _div(f("current_liabilities"), liab)
    if name == "tang":
        return _div(f("ppe"), assets)
    if name == "size":
        return _log(f("mcap"))
    if name == "bm":
        return _div(f("equity"), f("mcap"))
    rev = f("revenue_ttm")
    if name == "gm":
        return _div(f("gross_profit_ttm"), rev)
    if name == "om":
        return _div(f("op_income_ttm"), rev)
    if name == "roa":
        return _div(f("net_income_ttm"), assets)
    if name == "cfoa":
        return _div(f("cfo_ttm"), assets)
    if name == "growth":
        return _log(_div(rev, f("revenue_ttm", max(t - 252, 0))))
    if name == "capex":
        return _div(np.abs(f("capex_ttm")), assets)
    if name == "rnd":  # no R&D tag: 0 where revenue is known
        r = f("rnd_ttm")
        return _div(np.where(np.isfinite(r), r, np.where(np.isfinite(rev), 0.0, np.nan)), rev)
    if name == "turn":
        return _div(rev, assets)
    if name == "inv":
        return _div(np.nan_to_num(f("inventory")), assets)
    if name == "rec":
        return _div(np.nan_to_num(f("receivables")), assets)
    if name == "div":
        return _div(np.abs(np.nan_to_num(f("dividends_paid_ttm"))), assets)
    raise ValueError(name)


def _rank_cols(X: np.ndarray, min_frac: float = 0.6) -> tuple[np.ndarray, np.ndarray]:
    """Rank each column of X (n, d) into [-0.5, 0.5], NaN -> 0; rows with fewer than
    ``min_frac`` finite features are flagged invalid."""
    ok = np.isfinite(X)
    R = np.zeros_like(X)
    for j in range(X.shape[1]):
        m = ok[:, j]
        if m.sum() < 3:
            continue
        r = np.argsort(np.argsort(X[m, j], kind="stable"), kind="stable")
        R[m, j] = r / (m.sum() - 1) - 0.5
    valid = ok.mean(axis=1) >= min_frac
    return R, valid


def knn_edges(F: np.ndarray, valid: np.ndarray, cols: np.ndarray, sic: np.ndarray, k: int,
              scope: str = "all") -> tuple[np.ndarray, np.ndarray, np.ndarray]:  # fmt: skip
    """kNN edges in the feature space F (n, d) over ``cols``; ``scope`` "all", "in" (same
    SIC2) or "out" (other SIC2)."""
    F = F[valid]
    c = cols[valid]
    s = sic[valid]
    if c.size < k + 2:
        return np.empty(0, np.int64), np.empty(0, np.int64), np.empty(0)
    sq = (F * F).sum(axis=1)
    D2 = np.clip(sq[:, None] + sq[None, :] - 2 * F @ F.T, 0, None)
    D = np.sqrt(D2 / F.shape[1])
    if scope == "in":
        D = np.where(s[:, None] == s[None, :], D, np.nan)
    elif scope == "out":
        D = np.where(s[:, None] != s[None, :], D, np.nan)
    src, dst, d = relations.topk_from_matrix(D, c, k, largest=False)
    med = np.median(d) if d.size else 1.0
    return src, dst, np.exp(-d / max(med, 1e-9))


def fund_graph(p: Panel, c: Ctx, fset: str = "all", k: int = 10, scope: str = "all"
               ) -> relations.Graph:  # fmt: skip
    names = FEATURE_SETS[fset]

    def fn(t, cols):
        X = np.column_stack([feature_row(c, n, t, cols) for n in names])
        F, valid = _rank_cols(X)
        return knn_edges(F, valid, cols, c.sic[t, cols], k, scope)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return relations.from_rows(p, f"fund_{fset}_{scope}_k{k}", fn, every=EVERY,
                                   start_row=max(c.start_row - 2 * EVERY, 0))  # fmt: skip


# --------------------------------------------------------------------------- returns


def resid(c: Ctx) -> np.ndarray:
    """Market-residual log return: lr - beta(t-1) * log(1 + equal-weighted market)."""

    def f():
        return c.lr - ops.delay(c.beta, 1) * np.log1p(c.mkt)[:, None]

    return c.get("rx_fund_resid", f)


def macro_changes(p: Panel) -> np.ndarray:
    """(T, 5) daily changes aligned to the day they happen: row d holds the change from the
    close of d-1 to the close of d (known from session d+1): 10y yield, 10y-2y slope, Baa
    credit spread (diffs, pct points), oil and dollar (log changes)."""
    from veyra.macro import asof

    dates = [np.datetime64(d, "D").astype(object) for d in p.dates]
    # value known at session t is the close of the previous market day
    known = asof.panel(MACRO, dates)
    lv = {s: ops.ffill(known[s].to_numpy().astype(np.float64)[:, None])[:, 0] for s in MACRO}
    with np.errstate(divide="ignore", invalid="ignore"):
        ch = np.column_stack([
            np.diff(lv["DGS10"], append=np.nan),
            np.diff(lv["DGS10"] - lv["DGS2"], append=np.nan),
            np.diff(lv["BAA10Y"], append=np.nan),
            np.diff(np.log(lv["DCOILWTICO"].clip(1.0)), append=np.nan),
            np.diff(np.log(lv["DTWEXBGS"]), append=np.nan),
        ])  # fmt: skip
    # np.diff(..., append) puts M[t+1]-M[t] at row t: the change of day t (known at t+1)
    return ch


def macro_betas_row(c: Ctx, M: np.ndarray, t: int, cols: np.ndarray, window: int = 252,
                    min_obs: int = 150) -> tuple[np.ndarray, np.ndarray]:  # fmt: skip
    """Betas (n, 5) of residual returns on the macro changes over rows [t-window, t-1]
    (all known at t), with the market return as a control. Invalid where < min_obs."""
    rows = slice(max(t - window, 0), t)
    R = resid(c)[rows][:, cols]
    X = np.column_stack([np.log1p(c.mkt[rows]), M[rows]])
    okx = np.isfinite(X).all(axis=1)
    R, X = R[okx], X[okx]
    X = X - X.mean(axis=0)
    ok = np.isfinite(R)
    n = ok.sum(axis=0)
    Rz = np.where(ok, R, 0.0)
    Rz = Rz - np.where(ok, Rz.sum(axis=0) / np.maximum(n, 1), 0.0)
    # treat missing days as zero residual (names with >= min_obs days only)
    B = np.linalg.lstsq(X, Rz, rcond=None)[0].T  # (n, 6)
    return B[:, 1:], n >= min_obs


def macro_graph(p: Panel, c: Ctx, k: int = 10, scope: str = "all",
                which: tuple[int, ...] = (0, 1, 2, 3, 4)) -> relations.Graph:  # fmt: skip
    M = c.get("rx_fund_macro", lambda: macro_changes(p))

    def fn(t, cols):
        B, valid = macro_betas_row(c, M, t, cols)
        F, _ = _rank_cols(B[:, list(which)])
        return knn_edges(F, valid, cols, c.sic[t, cols], k, scope)

    tag = "".join(str(i) for i in which)
    return relations.from_rows(p, f"macro{tag}_{scope}_k{k}", fn, every=EVERY,
                               start_row=max(c.start_row - 2 * EVERY, 0), first_row=260)  # fmt: skip


def style_graph(p: Panel, c: Ctx, k: int = 10, scope: str = "all",
                styles: tuple[str, ...] = STYLE_SET) -> relations.Graph:  # fmt: skip
    from veyra.research import risk

    def fn(t, cols):
        X = np.column_stack([risk.exposure(c, s)[t, cols] for s in styles])
        F, valid = _rank_cols(np.where(X == 0, np.nan, X), min_frac=0.6)
        return knn_edges(F, valid, cols, c.sic[t, cols], k, scope)

    return relations.from_rows(p, f"style_{scope}_k{k}", fn, every=EVERY,
                               start_row=max(c.start_row - 2 * EVERY, 0))  # fmt: skip


def combined_graph(p: Panel, c: Ctx, parts: list[tuple[str, np.ndarray]], k: int = 10,
                   scope: str = "all", name: str = "comb") -> relations.Graph:  # fmt: skip
    """kNN on the concatenation of several ranked blocks given as callables fn(t, cols)
    -> (F_block, valid)."""

    def fn(t, cols):
        blocks = [f(t, cols) for _, f in parts]
        F = np.column_stack([b[0] / np.sqrt(b[0].shape[1]) for b in blocks])
        valid = np.logical_and.reduce([b[1] for b in blocks])
        return knn_edges(F * np.sqrt(F.shape[1]), valid, cols, c.sic[t, cols], k, scope)

    return relations.from_rows(p, name, fn, every=EVERY,
                               start_row=max(c.start_row - 2 * EVERY, 0), first_row=260)  # fmt: skip


def fund_block(c: Ctx, fset: str = "all"):
    names = FEATURE_SETS[fset]

    def f(t, cols):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            X = np.column_stack([feature_row(c, n, t, cols) for n in names])
        return _rank_cols(X)

    return f


def macro_block(p: Panel, c: Ctx):
    M = c.get("rx_fund_macro", lambda: macro_changes(p))

    def f(t, cols):
        B, valid = macro_betas_row(c, M, t, cols)
        F, _ = _rank_cols(B)
        return F, valid

    return f
