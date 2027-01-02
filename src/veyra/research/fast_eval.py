"""``evaluate.evaluate`` with compiled loops: the same ``Evaluation``, about ten times faster.

``Engine(p, ctx, cost_model, window)`` keeps what every alpha of a window shares in the packed
layout of the universe (industry codes, style exposures, returns, liquidity buckets);
``Engine.evaluate(a, raw)`` then ranks, neutralises, smooths, backtests and attributes one score.
Steps, conventions and precision are those of ``evaluate`` (read its docstring first), and
``tests/test_fast_eval.py`` holds the two together. What is cheap or rare is not written twice:
the statistics of daily series and the factor attributions are the
evaluator's own functions, and a session whose styles are nearly dependent goes to ``lstsq``.

An engine is tied to one panel object, context and window. It is not safe to share between
threads; the loops use ``threads`` of their own.
"""

from __future__ import annotations

import logging
import math
import time
from dataclasses import replace

import numba
import numpy as np
import polars as pl

from veyra.research import backtest, evaluate, fast_kernels, mrfactors, ph, risk, stats, views
from veyra.research import ops as O
from veyra.research.alphas import Alpha, Ctx
from veyra.research.evaluate import ANN, Evaluation, _share
from veyra.research.panel import Panel

K = fast_kernels
log = logging.getLogger(__name__)

NONE = np.zeros((0, 0), dtype=bool)
NO_COST = np.zeros((0, 0), dtype=np.float32)


def order_rows(x: np.ndarray, m: np.ndarray) -> np.ndarray:
    """Columns of each row of ``x`` by value, those of ``m`` first."""
    if x.dtype == np.float32:  # value and column in one integer: one fast sort, no indirection
        key = np.empty(x.shape, dtype=np.uint64)
        K.sort_keys(x.view(np.uint32), m, key)
        key.sort(axis=1)
        out = np.empty(x.shape, dtype=np.uint16)
        K.columns_of(key, out)
        return out
    return np.argsort(np.where(m, x, np.inf), axis=1, kind="stable").astype(np.uint16)


class Engine:
    # the alpha lab's own (``lab.trading``): the size its costs are for, and [(row of the backtest,
    # columns)] where nothing trades and the book stays as the day before left it
    aum: float = 100e6
    stuck: list[tuple[int, np.ndarray]] = []  # noqa: RUF012 - replaced, never changed

    def __init__(self, p: Panel, ctx: Ctx, cost_model: dict | None = None, window: str = "ex",
                 threads: int | None = None, whole: bool = False):  # fmt: skip
        """``whole``: prepare the scores on every row of the panel, not only up to the window's
        end, so that ``self.x`` can be stored (``packed_score``). No statistic reads the rows
        after the window."""
        if ctx.p is not p:
            raise ValueError("the engine needs one panel for scores and returns")
        if threads:
            numba.set_num_threads(min(threads, numba.config.NUMBA_NUM_THREADS))
        self.p, self.ctx, self.window = p, ctx, window
        self.lo, self.hi = evaluate.window_rows(p, window)
        ph.guard(p.dates[self.hi], "last session evaluated")
        self.rows = slice(self.lo, self.hi + 1)
        self.b0 = max(self.lo - evaluate.BACKTEST_MARGIN, 0)
        self.bt = slice(self.b0, self.hi + 1)
        self.dates = p.dates[self.rows]
        self.all = slice(0, p.dates.shape[0] if whole else self.hi + 1)
        self.lay = evaluate.univ_packed(ctx).rows(self.all)
        self.n = self.lay.n.astype(np.int64)
        self.cols = self.lay.cols.astype(np.uint16)
        self.W = self.cols.shape[1]
        g = self.lay.gather(risk.by_rows(ctx, "sic")[self.all].astype(np.int32), 0)
        self.grp = (g - min(int(g.min()), 0)).astype(np.int32)
        self.lay_w = self.lay.rows(self.rows)
        self._styles: dict[tuple, np.ndarray] = {}
        self._ivol = None
        ret = p.ret[self.bt]
        rt = backtest.prepare_returns(ret)
        self.r, self.gr = (np.asarray(a, dtype=np.float32) for a in (rt.r, rt.gr))
        self.mkt = ctx.mkt
        self.ex = np.nan_to_num(ret - self.mkt[self.bt, None].astype(ret.dtype)).astype(
            np.float32, order="C")  # fmt: skip
        self.cost = cost_model and {
            k: np.ascontiguousarray(cost_model[k][self.bt], dtype=np.float32)
            for k in ("spread", "impact")
        }
        liq = ctx.liq_rank(63)
        self.liq = self.lay_w.gather(liq[self.rows])
        # liquidity bucket of the session a book was decided, on the rows it is held over
        first = self.lo - 1
        lq = liq[max(first, 0) : self.hi]
        self.bucket = np.full((self.hi + 1 - self.lo, p.N), -1, dtype=np.int8)
        part = self.bucket[self.bucket.shape[0] - lq.shape[0] :]
        for b, (a_, b_) in enumerate(evaluate.SIZE_BUCKETS.values()):
            part[(lq >= a_) & (lq < b_)] = b
        self.fwd = [evaluate._forward_ranked(ctx, k, self.rows, self.hi)
                    for k in range(1, evaluate.DECAY_MAX + 1)]  # fmt: skip
        self.fidx = [np.stack([f._order, f._start, f._end1]) if isinstance(f._order, np.ndarray)
                     and f._order.base is None else self._joined(f) for f in self.fwd]  # fmt: skip
        self.factors = risk.factor_returns(ctx)[self.rows]
        self._mr: dict[str, np.ndarray] = {}
        years = self.dates.astype("datetime64[Y]").astype(int) + 1970
        self.years = [(int(y), years == y) for y in np.unique(years)]
        self._book = np.empty((self.hi + 1 - self.b0, p.N), dtype=np.float32)

    @staticmethod
    def _joined(f: O.RankIndex) -> np.ndarray:
        """The (3, T, W) array a cached index was made from: on disk, shared by all processes."""
        a = f._order.base
        while a is not None and getattr(a, "ndim", 0) != 3:
            a = a.base
        return np.asarray(a) if a is not None and a.shape[1:] == f.ok.shape else f.packed()

    # ------------------------------------------------------------------- the steps

    def styles(self, names: tuple[str, ...]) -> np.ndarray:
        """(T, k, W) exposures the weights are neutralised to, packed."""
        if names not in self._styles:
            T = self.all.stop
            out = np.zeros((T, len(names), self.W), dtype=np.float32)
            for q, s in enumerate(names):
                out[:, q] = self.lay.gather(
                    risk.exposure(self.ctx, s, self.ctx.style_lag)[self.all], 0
                )
            self._styles[names] = out
        return self._styles[names]

    def transformed(self, raw: np.ndarray, transform: str = "rank") -> np.ndarray:
        """``evaluate.transformed``, packed, on the prepared rows (``self.all``)."""
        x = self.lay.gather(raw[self.all])
        x = x.astype(np.float32 if x.dtype == np.float16 else np.float64) if x.dtype not in (
            np.float32, np.float64) else x  # fmt: skip
        m = np.isfinite(x)
        out = np.empty(x.shape, dtype=np.float32)
        if transform == "rank":
            K.rank_rows(order_rows(x, m), x, m, out)
        elif transform == "z":
            K.z_rows(x, m, 0.01, 3.0, out)
        else:
            raise ValueError(f"unknown transform {transform!r}")
        return out

    def neutral(self, x: np.ndarray, neutral: str, rows: slice, gated: bool = False) -> np.ndarray:
        """``evaluate.neutralise`` (``gated``: ``neutralise_gated``) of the packed rows ``x``."""
        base, names = evaluate.parse_neutral(neutral)
        X = self.styles(names)[rows]
        out = np.empty(x.shape, dtype=np.float32)
        bad = np.zeros(x.shape[0], dtype=bool)
        first = max(self.ctx.start_row - rows.start, 0) if names else 0
        K.neutralise(x, self.n[rows], self.grp[rows], X, first, base == "industry", gated, out, bad)
        for t in np.flatnonzero(bad):
            out[t] = self._lstsq(
                x[t], X[t], self.grp[rows.start + t] if base == "industry" else None, gated
            )
        return out

    @staticmethod
    def _lstsq(y, X, g, gated) -> np.ndarray:
        m = np.isfinite(y) & (y != 0) if gated else np.isfinite(y)
        r = risk._xs_regress(
            y[None], [x[None] for x in X], m[None], None if g is None else g[None]
        )[1][0]
        if gated and np.isfinite(r).any():
            r[y == 0] = 0.0
        return r

    def prepare(self, t: np.ndarray, neutral: str, gated: bool = False) -> np.ndarray:
        """``evaluate.prepare`` of a transformed score, packed, on the prepared rows."""
        out = self.neutral(t, neutral, self.all)
        if gated:
            done = np.isfinite(out).any(axis=1, keepdims=True)
            out[done & self.lay.valid & ~np.isfinite(out)] = 0.0
        return out

    def weights(self, x: np.ndarray, neutral: str, halflife: float, scale: str = "rank",
                gated: bool = False) -> np.ndarray:  # fmt: skip
        """``evaluate.weights`` on the backtest's rows, packed."""
        T = self.hi + 1 - self.b0
        if halflife:
            s = np.empty((T, self.W), dtype=np.float32)
            K.ewm(
                x[: self.hi + 1],
                self.cols,
                self.n,
                self.p.N,
                float(halflife),
                evaluate.max_gap(halflife),
                self.b0,
                s,
            )
        else:
            s = x[self.bt]
        if scale == "vol":
            if self._ivol is None:
                self._ivol = (
                    self.lay.rows(self.bt)
                    .gather(evaluate.inverse_vol(self.ctx)[self.bt])
                    .astype(np.float32)
                )
            s = s * self._ivol
        w = self.neutral(s, neutral, self.bt, gated)
        K.scale(w, self.n[self.bt])
        return w

    def book(self, w: np.ndarray) -> np.ndarray:
        """The packed book on all columns (one buffer: valid until the next call)."""
        K.unpack(w, self.cols[self.bt], self.n[self.bt], self._book)
        for t, j in self.stuck:
            self._book[t, j] = self._book[t - 1, j] * self.gr[t, j]
        return self._book

    def run(self, book: np.ndarray, lag: int = 0, model: bool = False) -> dict[str, np.ndarray]:
        """Daily series of ``backtest.run`` on the window."""
        T = book.shape[0]
        pnl, traded, cost, short = (np.zeros(T) for _ in range(4))
        sp, im = (self.cost["spread"], self.cost["impact"]) if model else (NO_COST, NO_COST)
        K.backtest(book, self.r, self.gr, sp, im, self.aum, lag, pnl, traded, cost, short)
        if not model:
            cost = traded * evaluate.COST_BPS / 1e4
        borrow = short * backtest.BORROW_BPS / 1e4 / backtest.TRADING_DAYS
        after = lambda a: np.concatenate([[0.0], a[:-1]])[self.lo - self.b0 :]  # noqa: E731
        c = after(cost)
        g = pnl[self.lo - self.b0 :]
        return {"gross": g, "cost": c, "net": g - c - after(borrow), "turnover": after(traded)}

    def ic(
        self, x, xo, xn, k: int, mask: np.ndarray = NONE, min_names: int = evaluate.MIN_NAMES_IC
    ):
        out = np.empty(x.shape[0])
        K.rank_ic(xo, x, xn, self.fwd[k - 1].ok, self.fidx[k - 1], mask, min_names, out)
        return out

    # ------------------------------------------------------------------- one version

    def _version(self, a: Alpha, raw, t: np.ndarray, halflives) -> tuple[Evaluation, np.ndarray]:
        t0 = time.time()
        x = self.prepare(t, a.neutral, a.gated)
        xw = np.ascontiguousarray(x[self.rows])
        ok = np.isfinite(xw)
        coverage = float(np.nanmean(ok.sum(axis=1) / self.n[self.rows]))
        xo, xn = order_rows(xw, ok), ok.sum(axis=1)
        ics = [self.ic(xw, xo, xn, k) for k in range(1, evaluate.DECAY_MAX + 1)]
        decay, ic1 = [float(np.nanmean(v)) for v in ics], ics[0]
        ic_mean, ic_sd = float(np.nanmean(ic1)), float(np.nanstd(ic1))
        ru = self.lay_w.gather(raw[self.rows])
        rf = np.isfinite(ru)
        n_ok = rf.sum(axis=1)
        with np.errstate(invalid="ignore", divide="ignore"):
            share0 = np.where(n_ok > 0, (ru == 0).sum(axis=1) / n_ok, np.nan)
        ev_ic = self.ic(xw, xo, xn, 1, rf & (ru != 0), evaluate.MIN_NAMES_EVENT_IC)
        sparse = {"sparsity": float(np.nanmean(share0)), "ic_event_mean": _mean(ev_ic),
                  "ic_event_t_nw": stats.newey_west_t(ev_ic, 10),
                  "ic_event_days": float(np.isfinite(ev_ic).mean())}  # fmt: skip
        by_size = {name: _mean(self.ic(xw, xo, xn, 1, (self.liq >= a_) & (self.liq < b_)))
                   for name, (a_, b_) in evaluate.SIZE_BUCKETS.items()}  # fmt: skip

        by_h, res, books = [], {}, {}
        mkt = self.mkt[self.rows]
        pnl_cols = {"date": self.dates}
        for h in halflives:
            w = self.weights(x, a.neutral, h, a.scale, a.gated)
            r = res[h] = self.run(self.book(w))
            books[h] = w
            c = np.cov(r["net"], mkt)
            by_h.append({
                "halflife": h, "sharpe_net": _sharpe0(r["net"]),
                "sharpe_gross": backtest.sharpe(r["gross"]),
                "ann_ret_net": float(r["net"].mean() * ANN), "ann_ret_gross": float(r["gross"].mean() * ANN),
                "cost_ann": float(r["cost"].mean() * ANN), "turnover": float(r["turnover"].mean()),
                "beta": float(c[0, 1] / c[1, 1]),
            })  # fmt: skip
            pnl_cols[f"net_h{h:g}"], pnl_cols[f"gross_h{h:g}"] = r["net"], r["gross"]
        best = max(by_h, key=lambda r: np.nan_to_num(r["sharpe_net"], nan=-9))
        best_g = max(by_h, key=lambda r: np.nan_to_num(r["sharpe_gross"], nan=-9))
        h_best, h_bg = best["halflife"], best_g["halflife"]
        rb = res[h_best]

        book = self.book(books[h_best])
        lag1 = self.run(book, lag=1)
        model = self.run(book, model=True) if self.cost else None
        prev = self._prev(book)
        T = prev.shape[0]
        long_leg, short_leg = np.empty(T), np.empty(T)
        K.legs(prev, self.ex[self.lo - self.b0 :], long_leg, short_leg)

        attrib = {"best_gross": self.attribute(books[h_bg], h_bg)}
        if 0 in books:
            attrib["h0"] = attrib["best_gross"] if h_bg == 0 else self.attribute(books[0], 0)
        if a.neutral not in self._mr:
            self._mr[a.neutral] = mrfactors.returns(self.ctx, a.neutral)[self.rows]
        mr = mrfactors.resid(res[h_bg]["gross"], self._mr[a.neutral])
        mr0 = mrfactors.resid(res[0]["gross"], self._mr[a.neutral]) if 0 in res else {}

        by_year = []
        for y, sel in self.years:
            row = {
                "year": y, "ic": _mean(ic1[sel]),
                "sharpe_net": backtest.sharpe(rb["net"][sel]), "sharpe_gross": backtest.sharpe(rb["gross"][sel]),
                "sharpe_gross_bg": backtest.sharpe(res[h_bg]["gross"][sel]),
                "sharpe_net_bg": backtest.sharpe(res[h_bg]["net"][sel]),
            }  # fmt: skip
            if 0 in res:
                row["sharpe_gross_h0"] = backtest.sharpe(res[0]["gross"][sel])
                row["sharpe_net_h0"] = backtest.sharpe(res[0]["net"][sel])
            by_year.append(row)

        nan = float("nan")
        ab, a0 = attrib["best_gross"], attrib.get("h0", {})
        summary = {
            "sharpe_gross_best": best_g["sharpe_gross"], "halflife_gross": h_bg,
            "sharpe_gross_h0": next((r["sharpe_gross"] for r in by_h if r["halflife"] == 0), nan),
            "mr_resid_sharpe": mr["mr_resid_sharpe"],
            "mr_resid_sharpe_h0": mr0.get("mr_resid_sharpe", nan),
            "mr_beta_mom": mr["mr_beta_mom"], "mr_beta_rev": mr["mr_beta_rev"], "mr_r2": mr["mr_r2"],
            "mr_beta_mom_h0": mr0.get("mr_beta_mom", nan), "mr_beta_rev_h0": mr0.get("mr_beta_rev", nan),
            "mr_r2_h0": mr0.get("mr_r2", nan),
            "sharpe_net_at_gross": best_g["sharpe_net"], "turnover_at_gross": best_g["turnover"],
            "top1pct_share": ab["top1pct_share"], "top1pct_abs_share": ab["top1pct_abs_share"],
            "top10_names_share": ab["top10_names_share"], "long_share": ab["sides"]["long_share"],
            "sharpe_gross_clip30": ab["clipped"]["sharpe_gross"],
            "sharpe_gross_clip30_h0": a0.get("clipped", {}).get("sharpe_gross", nan),
            "ic_mean": ic_mean, "ic_ir_ann": ic_mean / ic_sd * np.sqrt(ANN) if ic_sd > 0 else nan,
            "ic_t_nw": stats.newey_west_t(ic1, 10),
            "ic_pos_years": float(np.mean([r["ic"] > 0 for r in by_year])) if by_year else nan,
            "coverage": coverage, "halflife": h_best,
            "sharpe_net": best["sharpe_net"], "sharpe_gross": best["sharpe_gross"],
            "pnl_t_h0": stats.newey_west_t(res[0]["gross"], 10) if 0 in res else nan,
            **sparse,
            "ann_ret_net": best["ann_ret_net"], "turnover": best["turnover"],
            "sharpe_net_lag1": backtest.sharpe(lag1["net"]),
            "sharpe_net_model": backtest.sharpe(model["net"]) if model else nan,
            "cost_model_ann": float(model["cost"].mean() * ANN) if model else nan,
            "long_leg_ann": float(long_leg.mean() * ANN), "short_leg_ann": float(short_leg.mean() * ANN),
            "beta": best["beta"],
            **risk.attribute(rb["gross"], rb["net"], self.factors),
        }  # fmt: skip
        pnl = pl.DataFrame(pnl_cols).with_columns(pl.col("date").cast(pl.Date))
        pnl = pnl.with_columns(
            pl.Series("net_best", rb["net"]), pl.Series("gross_best", rb["gross"])
        )
        ev = Evaluation(
            alpha=a, window=self.window, start=str(self.dates[0]), end=str(self.dates[-1]), summary=summary,
            by_halflife=by_h, decay=decay, by_year=by_year, by_size=by_size, pnl=pnl,
            meta={"seconds": round(time.time() - t0, 2)}, attribution=attrib,
        )  # fmt: skip
        return ev, x

    def _prev(self, book: np.ndarray) -> np.ndarray:
        """The book held over each session of the window (nothing before the panel starts)."""
        if self.lo > self.b0:
            return book[self.lo - self.b0 - 1 : -1]
        return np.concatenate([np.zeros((1, book.shape[1]), dtype=book.dtype), book[:-1]])

    def attribute(self, w: np.ndarray, halflife: float) -> dict:
        """``evaluate.attribute_pnl`` of a packed book."""
        p, dates = self.p, self.dates
        prev = self._prev(self.book(w))
        r, ex = self.r[self.lo - self.b0 :], self.ex[self.lo - self.b0 :]
        n, N = prev.shape
        d = np.empty((n, 10))
        K.attribute_days(prev, r, self.bucket, evaluate.CLIP_RET, d)
        g, gc = d[:, 0], d[:, 1]
        total = float(g.sum())
        tot, held = np.zeros(N), np.zeros(N, dtype=np.int64)
        room = int(self.n[max(self.lo - 1, 0) : self.hi + 1].sum())
        room += sum(len(j) for _, j in self.stuck)
        at, val = np.empty(room, dtype=np.int64), np.empty(room)
        k = K.attribute_names(prev, r, tot, held, at, val)
        at, val = at[:k], val[:k]

        order = [
            i for i in np.argsort(-np.abs(tot), kind="stable")[: evaluate.ATTR_TOP] if tot[i] != 0
        ]
        last = [int(np.flatnonzero(prev[:, i])[-1]) for i in order]
        tick = tickers([p.ids[i] for i in order], [dates[j] for j in last])
        names = [
            {"id": p.ids[i], "ticker": tk, "pnl_ann": float(tot[i] / n * ANN), "share": _share(tot[i], total),
             "days_held": int(held[i])} for i, tk in zip(order, tick, strict=True)
        ]  # fmt: skip

        absv = np.abs(val)
        m = max(1, math.ceil(evaluate.ATTR_TOP_Q * k)) if k else 0
        top = np.argpartition(-absv, m - 1)[:m] if 0 < m < k else np.arange(k)
        big = top[np.argsort(-absv[top], kind="stable")][: evaluate.ATTR_TOP]
        tt, ii = np.divmod(at[big], N)
        tick = tickers([p.ids[i] for i in ii], [dates[t] for t in tt])
        name_days = [
            {"date": str(dates[t]), "id": p.ids[i], "ticker": tk, "weight": float(prev[t, i]), "ret": float(r[t, i]),
             "pnl": float(prev[t, i] * r[t, i]), "share": _share(prev[t, i] * r[t, i], total),
             "suspect": bool(p.suspect[self.lo + t, i])} for t, i, tk in zip(tt, ii, tick, strict=True)
        ]  # fmt: skip

        long_ex, short_ex = np.empty(n), np.empty(n)
        K.legs(prev, ex, long_ex, short_ex)
        nan = float("nan")
        return {
            "halflife": halflife, "sharpe_gross": backtest.sharpe(g), "names": names,
            "top10_names_share": float(sum(x["share"] for x in names)) if names else nan,
            "name_days": name_days,
            "top1pct_share": _share(val[top].sum(), val.sum()) if k else nan,
            "top1pct_abs_share": _share(absv[top].sum(), absv.sum()) if k else nan,
            "sides": {
                "long_ann": float(long_ex.mean() * ANN), "short_ann": float(short_ex.mean() * ANN),
                "long_share": _share(long_ex.sum(), long_ex.sum() + short_ex.sum()),
                "sharpe_long": backtest.sharpe(long_ex), "sharpe_short": backtest.sharpe(short_ex),
                "long_raw_ann": float(d[:, 2].mean() * ANN), "short_raw_ann": float(d[:, 3].mean() * ANN),
            },
            "size": [
                {"bucket": name, "share": _share(d[:, 4 + b].sum(), total), "ann": float(d[:, 4 + b].mean() * ANN),
                 "sharpe": backtest.sharpe(d[:, 4 + b]), "gross_exposure": float(d[:, 7 + b].mean())}
                for b, name in enumerate(evaluate.SIZE_BUCKETS)
            ],
            "clipped": {"sharpe_gross": backtest.sharpe(gc), "ann_gross": float(gc.mean() * ANN),
                        "ann_gross_unclipped": float(g.mean() * ANN)},
        }  # fmt: skip

    # ------------------------------------------------------------------- an alpha

    def evaluate(self, a: Alpha, raw: np.ndarray | None = None, *, two_way: bool | None = None,
                 halflives: tuple[float, ...] = evaluate.HALFLIVES) -> Evaluation:  # fmt: skip
        """``evaluate.evaluate`` on this engine's panel and window. The headline's prepared score
        stays in ``self.x`` (packed, the rows ``self.all``) until the next call."""
        headline, _ = evaluate.neutral_pair(a)
        if headline != a.neutral:
            a = replace(a, neutral=headline)
        two_way = evaluate.two_way_default(a) if two_way is None else two_way
        views.log_view(
            "evaluate", a.name, self.window, self.dates[0], self.dates[-1], two_way=bool(two_way)
        )
        raw = a.fn(self.p, self.ctx) if raw is None else raw
        t = self.transformed(raw, a.transform)
        ev, self.x = self._version(a, raw, t, halflives)
        if two_way:
            ev.other, _ = self._version(evaluate.other_alpha(a), raw, t, halflives)
            ev.summary.update(evaluate._split(ev))
            ev.meta["seconds"] = round(ev.meta["seconds"] + ev.other.meta["seconds"], 2)
        return ev


def _mean(x: np.ndarray) -> float:
    v = x[np.isfinite(x)]
    return float(v.mean()) if len(v) else float("nan")


def _sharpe0(r: np.ndarray) -> float:
    """The net Sharpe of ``backtest.stats``: annualised mean over annualised deviation."""
    mean, sd = r.mean() * ANN, r.std(ddof=1) * np.sqrt(ANN)
    return float(mean / sd) if sd > 0 else float("nan")


_SPANS: dict[str, list] = {}


def tickers(ids: list[str], on: list) -> list[str | None]:
    """``evaluate.tickers`` from a dictionary built once."""
    if not _SPANS:
        evaluate.tickers([], [])
        tm = evaluate._TICKERS.get("map")
        _SPANS[""] = []
        for sid, tk, a, b in tm.iter_rows() if tm is not None else ():
            _SPANS.setdefault(sid, []).append((tk, a, b))
    out = []
    for sid, d in zip(ids, on, strict=True):
        d = np.datetime64(d, "D").astype(object)
        hit = [tk for tk, a, b in _SPANS.get(sid, ()) if a <= d and (b is None or b >= d)]
        out.append(hit[-1] if hit else None)
    return out
