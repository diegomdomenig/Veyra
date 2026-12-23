"""Realistic execution test: decide at 15:30, trade in the last half hour.

The library and the combiner decide at the close and fill at that same close, which no one can
do. Here every signal is recomputed as of 15:30 ET (12:30 on early closes) and filled after it:

- **Signal panel** (``panel_1530``): the research panel with every session's price taken at
  15:30, as if the market closed then: ``close`` is the last trade before 15:30 (``last_1530``
  from ``veyra.intraday.trades``), ``high``/``low``/``vwap``/``volume`` cover 09:30-15:30, and
  the returns run 15:30 to 15:30 (``r_on`` previous 15:30 -> open, ``r_id`` open -> 15:30).
  Each is the close panel's value times the same-day ratio ``q = price_1530 / close``, so splits
  and dividends carry over exactly (a dividend is scaled by ``q``, a negligible approximation).
  Market capitalisation is rescaled by ``q`` too. Fundamentals and events already follow the
  15:30 ``known`` rule. Every alpha is recomputed on this panel and prepared as in the library.
- **Fills**, two ways: ``moc``, a market-on-close order sent at 15:30 and filled at the close
  (P&L close to close, the library's return series); ``vwap``, the 15:30-16:00 VWAP with the
  closing auction (``vwap_last30_auction``), P&L fill to fill.
- **Combiner**: the same walk-forward ridge forecast and cost-aware optimiser, on the 15:30
  scores, with targets on the fill returns and the coefficients lagged one more session
  (session t's fill return is not known at 15:30 of t). Costs, as in the close runs, come from
  the close panel's cost model.

Where a session has no 15:30 trade feature (before 2007, or a name without trades before
15:30), its close stands in (``q = 1``); ``coverage()`` reports how often. Per-alpha results are
diagnostics of alphas already counted (not recorded); every combiner configuration is recorded
in the trial registry as ``<label>_x1530<fill>``.

Round-2 alphas do not use this panel: their 15:30 snapshot (minute bars before the cutoff, on
the research panel's grid, read through ``Ctx.snap``) lives in ``veyra.research.snapshot`` and
has no close fallback (no bar before 15:30 means NaN, not q = 1, which would leak the close).

Run ``uv run python -m veyra.research.exec1530 --help``.
"""

from __future__ import annotations

import argparse
import logging
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict, replace

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research import combine, costs, evaluate, ops, panel, risk
from veyra.research.alphas import REGISTRY, Ctx, get

log = logging.getLogger(__name__)

OUT_DIR = panel.research_dir() / "exec1530"
SCORES_DIR = OUT_DIR / "scores"
REPORT = config.REPORTS_DIR / "execution_1530.md"
FILLS = ("moc", "vwap")
VERSION = 1

# Alphas that read same-session data the 15:30 panel cannot rebase (whole-session or
# 15:30-16:00 trade features, closing-auction prices, other instruments' closes), or that
# compare the close with the 15:30 price and so vanish on a panel whose close *is* 15:30.
# At 15:30 only the previous session of these is known: they are computed on the close panel
# and used one session later (audit of 2026-12-14).
LAG_FROM_CLOSE = frozenset({
    "ix_ofi_1", "ix_retail_oib_1", "ix_retail_oib_5", "ix_retail_oib_20", "ix_oddlot_lvl",
    "ix_tsize_chg", "ix_trf_chg1", "ix_rkurt_f_21", "ix_rskew_f_21", "ix_vwap_slip_reg",
    "ix_ofi_last30_5", "ix_vwap_slip_last30", "ix_vwap_slip_tr", "ix_rev_last30",
    "ix_rev_last30_5", "dx_geo_segment_mom", "dx_slot_momentum",
    # same-day ETF closes (rates, credit, inflation, macro-release moves): review of 2026-12-16
    "dx_macro_shock_diffusion", "dx_credit_to_equity", "dx_inflation_beta_signed",
    "dx_release_window_catchup",
})  # fmt: skip


def lags_from_close(name: str) -> bool:
    """Whether an alpha, or the idea a grid variant (``name__w5_z``) belongs to, is in
    ``LAG_FROM_CLOSE``."""
    return name.split("__", 1)[0] in LAG_FROM_CLOSE


_FEATURES = (
    "last_1530", "high_1530", "low_1530", "vwap_1530", "volume_1530", "n_trades_1530",
    "vwap_last30_auction", "vwap_last30",
)  # fmt: skip


# --------------------------------------------------------------------------- panels


def _grid(p: panel.Panel) -> dict[str, np.ndarray]:
    """(T, N) float64 arrays of the trade features on the panel's grid, NaN where absent."""
    from veyra.intraday import trades as T

    idx = pl.DataFrame({"security_id": p.ids, "_i": np.arange(p.N, dtype=np.int64)})
    dts = pl.DataFrame({"session_date": p.dates.astype("datetime64[D]"),
                        "_t": np.arange(p.T, dtype=np.int64)})  # fmt: skip
    df = (
        T.scan()
        .select("security_id", "session_date", *_FEATURES)
        .collect()
        .join(idx, on="security_id")
        .join(dts.with_columns(pl.col("session_date").cast(pl.Date)), on="session_date")
    )
    t, i = df["_t"].to_numpy(), df["_i"].to_numpy()
    out = {}
    for c in _FEATURES:
        a = np.full((p.T, p.N), np.nan)
        a[t, i] = df[c].cast(pl.Float64).fill_null(np.nan).to_numpy()
        out[c] = a
    return out


def _ratio(num: np.ndarray, den: np.ndarray | None) -> np.ndarray:
    """num / den where both are positive and finite, else 1 (the close stands in)."""
    if den is None:
        return np.ones_like(num)
    with np.errstate(invalid="ignore", divide="ignore"):
        q = num / den
    return np.where(np.isfinite(q) & (q > 0), q, 1.0)


def _prev(q: np.ndarray, has_bar: np.ndarray) -> np.ndarray:
    """The ratio on each security's previous bar (1 before its first)."""
    x = np.where(has_bar, q, np.nan)
    prev = np.full_like(x, np.nan)
    prev[1:] = ops.ffill(x)[:-1]
    return np.nan_to_num(prev, nan=1.0)


def _rebase(r: np.ndarray | None, q_now: np.ndarray, q_prev: np.ndarray) -> np.ndarray | None:
    """A return from one close to the next restated between the matching snapshot prices."""
    return None if r is None else (1.0 + r) * q_now / q_prev - 1.0


def build_panels(p: panel.Panel) -> tuple[panel.Panel, panel.Panel, np.ndarray]:
    """(signal panel at 15:30, fill panel for VWAP fills, q = price_1530 / close)."""
    g = _grid(p)
    has_bar = np.isfinite(p.ret) | np.isfinite(p.logp)
    close = p.close.astype(np.float64)
    q = _ratio(g["last_1530"], close)
    q_prev = _prev(q, has_bar)
    one = np.ones_like(q)
    vq = _ratio(g["vwap_1530"], p.vwap.astype(np.float64) if p.vwap is not None else None)
    vol = np.where(np.isfinite(g["volume_1530"]), g["volume_1530"], p.volume)
    vw = np.where(np.isfinite(g["vwap_1530"]), g["vwap_1530"], p.vwap)
    with np.errstate(invalid="ignore"):
        dv = np.where(np.isfinite(vol * vw), vol * vw, p.dv)

    def f32(x):
        return x.astype(np.float32)

    p1530 = replace(
        p,
        ret=_rebase(p.ret, q, q_prev),
        logp=p.logp + np.log(q),
        dv=dv,
        close=f32(close * q),
        high=f32(np.where(np.isfinite(g["high_1530"]), g["high_1530"], p.high)),
        low=f32(np.where(np.isfinite(g["low_1530"]), g["low_1530"], p.low)),
        vwap=f32(vw),
        volume=f32(vol),
        trades=f32(np.where(np.isfinite(g["n_trades_1530"]), g["n_trades_1530"], p.trades)),
        r_on=_rebase(p.r_on, one, q_prev),
        r_id=_rebase(p.r_id, q, one),
        r_vwap=_rebase(p.r_vwap, vq, _prev(vq, has_bar)),
    )
    fill = np.where(np.isfinite(g["vwap_last30_auction"]), g["vwap_last30_auction"],
                    g["vwap_last30"])  # fmt: skip
    qf = _ratio(fill, close)
    pfill = replace(p, ret=_rebase(p.ret, qf, _prev(qf, has_bar)), logp=p.logp + np.log(qf))
    return p1530, pfill, q


def _paths() -> dict[str, str]:
    """Files of ``cached()``, named like the close panel they are built from
    (``panel.cache_path()``): another panel end or version builds new ones."""
    tag = panel.cache_path().stem.removeprefix("panel_")  # v<panel version>_<last session>
    return {k: str(OUT_DIR / f"panel_{k}_v{VERSION}_{tag}.npz") for k in ("1530", "fill")} | {
        "q": str(OUT_DIR / f"q_v{VERSION}_{tag}.npy")
    }


def cached() -> tuple[panel.Panel, panel.Panel, np.ndarray]:
    """``build_panels`` of the cached close panel, saved under ``OUT_DIR``."""
    paths = _paths()
    if all(os.path.exists(v) for v in paths.values()):
        return (panel.load_file(paths["1530"]), panel.load_file(paths["fill"]),
                np.load(paths["q"]))  # fmt: skip
    p1530, pfill, q = build_panels(panel.cached())
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    # each written to a temporary file renamed over it, the q file last: a killed build
    # leaves no half file that the check above would take as built
    pid = os.getpid()
    for k, pk in (("1530", p1530), ("fill", pfill)):
        tmp = paths[k].removesuffix(".npz") + f".{pid}.tmp.npz"
        panel.save(pk, tmp)
        os.replace(tmp, paths[k])
    tmp = paths["q"].removesuffix(".npy") + f".{pid}.tmp.npy"
    np.save(tmp, q.astype(np.float32))
    os.replace(tmp, paths["q"])
    return p1530, pfill, q


def coverage(p: panel.Panel, q: np.ndarray) -> pl.DataFrame:
    """Share of universe name-sessions with a 15:30 price, by year (q == 1 exactly is a
    fallback; a real 15:30 trade at exactly the close is rare)."""
    years = p.dates.astype("datetime64[Y]").astype(int) + 1970
    u = p.primary
    rows = []
    for y in np.unique(years):
        s = years == y
        n = int(u[s].sum())
        rows.append({"year": int(y), "names": n,
                     "with_1530": float((u[s] & (q[s] != 1.0)).sum() / max(n, 1))})  # fmt: skip
    return pl.DataFrame(rows)


class Ctx1530(Ctx):
    """Alpha context on the 15:30 panel: fundamentals from the close panel's cache (``close``,
    the close panel with the same sessions and securities), with the market capitalisation
    moved to the 15:30 price. Row t of this panel is the 15:30 state, so exposures at row t
    are known when the weight of t is decided (``style_lag`` 0).

    The fundamentals are read from the close panel, never laid on this one: ``mcap`` built
    from the 15:30 closes and then moved by ``q`` again would be off by ``q``, and the cache
    of ``fund`` is keyed on the panel's prices, so this panel has its own folder."""

    style_lag = 0

    def __init__(self, p: panel.Panel, start_row: int, q: np.ndarray, close: panel.Panel):
        super().__init__(p, start_row)
        if close.T != p.T or list(close.ids) != list(p.ids):
            raise ValueError("the close panel must have the 15:30 panel's sessions and ids")
        self._q = q
        self._close = close

    def fund(self, item: str) -> np.ndarray:
        from veyra.research import fund

        x = self.get(f"fund_{item}", lambda: fund.load(self._close, [item])[item])
        if item != "mcap":
            return x
        return self.get("fund_mcap_1530", lambda: x * self._q)


# --------------------------------------------------------------------------- scores


_S: dict | None = None


def _setup() -> dict:
    global _S
    if _S is None:
        p1530, pfill, q = cached()
        pclose = panel.cached()
        start = max(p1530.index(panel.IS_START) - combine.WARMUP, 0)
        _S = {
            "p1530": p1530, "q": q, "ctx": Ctx1530(p1530, start, q.astype(np.float64), pclose),
            "pnl": {"moc": pclose, "vwap": pfill}, "cm": costs.model(pclose),
        }  # fmt: skip
    return _S


def _score(name: str, window: str) -> dict:
    """Worker: one alpha on the 15:30 panel; stores its prepared score and evaluates it under
    both fills (not recorded: robustness of an alpha already counted)."""
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
    t0 = time.time()
    s = _setup()
    a, ctx = get(name), s["ctx"]
    if lags_from_close(name):
        pc = s["pnl"]["moc"]  # the close panel
        if "ctx_close" not in s:
            s["ctx_close"] = Ctx(pc, start_row=ctx.start_row)
        raw = ops.delay(a.fn(pc, s["ctx_close"]), 1)
    else:
        raw = a.fn(s["p1530"], ctx)
    SCORES_DIR.mkdir(parents=True, exist_ok=True)
    tmp = SCORES_DIR / f"{name}.{os.getpid()}.tmp.npy"  # renamed over the score when whole
    x = evaluate.prepare(raw, ctx, a.neutral, a.transform, gated=a.gated)
    np.save(tmp, x.astype(np.float32))
    os.replace(tmp, SCORES_DIR / f"{name}.npy")
    out = {"alpha": name}
    for fill in FILLS:
        ev = evaluate.evaluate(a, s["pnl"][fill], ctx, window, cost_model=s["cm"], raw=raw,
                               two_way=False)  # fmt: skip
        sm = ev.summary
        for k in ("sharpe_net", "sharpe_gross", "sharpe_net_model", "turnover", "halflife",
                  "ic_mean"):  # fmt: skip
            out[f"{k}_{fill}"] = sm.get(k)
    out["seconds"] = round(time.time() - t0, 1)
    return out


def score_all(names: list[str] | None = None, window: str = "is", workers: int = 4) -> pl.DataFrame:
    if window != "is":
        raise PermissionError("in-sample only")
    names = names or sorted(REGISTRY)
    from veyra.research import fund

    fund.build(panel.cached())  # the close panel's fundamentals cache, before the workers
    cached()
    rows = []
    with ProcessPoolExecutor(max_workers=min(workers, len(names))) as ex:
        futs = {ex.submit(_score, n, window): n for n in names}
        for f in as_completed(futs):
            r = f.result()
            log.info(
                "%s: net %.2f (moc) %.2f (vwap)",
                r["alpha"],
                np.nan_to_num(r["sharpe_net_moc"]),
                np.nan_to_num(r["sharpe_net_vwap"]),
            )
            rows.append(r)
    df = pl.DataFrame(rows).sort("alpha")
    write_parquet_atomic(df, OUT_DIR / f"alphas_{window}.parquet")
    return df


# --------------------------------------------------------------------------- combiner


def load_scores(names: list[str], univ: np.ndarray, lo: int, hi: int) -> np.ndarray:
    """``combine.load_scores`` from the 15:30 scores."""
    return combine.load_scores(names, univ, lo, hi, SCORES_DIR)


def _label(cfg: combine.Config, fill: str) -> str:
    return f"{cfg.label()}_x1530{fill}"


def inputs(f: np.ndarray, fill: str, lo: int, hi: int) -> combine.Inputs:
    """Optimiser inputs on rows lo..hi: the 15:30 risk and universe, the fill's returns and
    the close cost model."""
    s = _setup()
    ctx, pe, cm = s["ctx"], s["pnl"][fill], s["cm"]
    sl = slice(lo, hi + 1)
    return combine.Inputs(
        lo=lo, f=f, s2=combine.variance(ctx)[sl], hs=cm["spread"][sl],
        im=cm["impact"][sl], ret=pe.ret[sl], univ=ctx.univ[sl], sic=ctx.sic[sl],
        X=np.stack([risk.exposure(ctx, st, ctx.style_lag)[sl] for st in combine.NEUTRAL_STYLES]),
    )  # fmt: skip


def _run_config(cfg: combine.Config, fill: str, window: str, fpath: str) -> dict:
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    t0 = time.time()
    s = _setup()
    p1530, ctx, pe, cm = s["p1530"], s["ctx"], s["pnl"][fill], s["cm"]
    lo, a, b = combine._window_rows(p1530, window)
    inp = inputs(np.load(fpath), fill, lo, b)
    rows = slice(a - lo, b - lo + 1)
    lam, W = combine.calibrate(inp, cfg, rows)
    expo = (risk.exposure(ctx, "beta")[a : b + 1], ctx.sic[a : b + 1],
            risk.exposure(ctx, "size")[a : b + 1])  # fmt: skip
    out = combine.assess(W, pe, lo, rows, cm, expo, aum=cfg.aum)
    out.update(lam=lam, seconds=round(time.time() - t0, 1), cfg=asdict(cfg),
               label=_label(cfg, fill), fill=fill)  # fmt: skip
    np.save(OUT_DIR / f"weights_{_label(cfg, fill)}.npy", W.astype(np.float32))
    return out


def combine_all(
    window: str = "is",
    horizons: tuple[int, ...] = (1, 5),
    kappas: tuple[float, ...] = (0.2, 0.5, 1.0),
    fills: tuple[str, ...] = FILLS,
    workers: int = 4,
) -> list[dict]:
    if window != "is":
        raise PermissionError("in-sample only")
    names = combine.default_names()
    s = _setup()
    p1530, ctx = s["p1530"], s["ctx"]
    lo, a, b = combine._window_rows(p1530, window)
    univ, sic = ctx.univ[lo : b + 1], ctx.sic[lo : b + 1]
    Z = load_scores(names, ctx.univ, lo, b)
    fpaths = {}
    for fill in fills:
        pe = s["pnl"][fill]
        for H in horizons:
            y = combine.target(pe.ret[lo : b + 1], pe.suspect[lo : b + 1], univ, sic, H, b - lo)
            # combine.forecast lags the coefficients one session more than the horizon: the
            # fill return of session t is not known at 15:30 of t
            f, _ = combine.forecast(Z, y, univ, replace(combine.Config(), horizon=H))
            fpaths[(fill, H)] = str(OUT_DIR / f"forecast_{fill}_h{H}.npy")
            np.save(fpaths[(fill, H)], f)
    del Z
    jobs = [(replace(combine.Config(), horizon=H, kappa=k), fill)
            for fill in fills for H in horizons for k in kappas]  # fmt: skip
    results = []
    with ProcessPoolExecutor(max_workers=min(workers, len(jobs))) as ex:
        futs = {ex.submit(_run_config, c, fl, window, fpaths[(fl, c.horizon)]): (c, fl)
                for c, fl in jobs}  # fmt: skip
        for fut in as_completed(futs):
            r = fut.result()
            log.info(
                "%s: net %.2f (model) %.2f (5 bps), turnover %.1f%%",
                r["label"],
                r["sharpe_net_model"],
                r["sharpe_net_flat"],
                100 * r["turnover"],
            )
            results.append(r)
    for r in results:
        combine._record(r["label"], r["cfg"] | {"execution": f"1530_{r['fill']}"}, window, r)
    write_parquet_atomic(
        pl.DataFrame([{k: v for k, v in r.items() if not k.startswith("_") and k != "cfg"}
                      | {"horizon": r["cfg"]["horizon"], "kappa": r["cfg"]["kappa"]}
                      for r in results]),
        OUT_DIR / f"combiner_{window}.parquet",
    )  # fmt: skip
    return results


# --------------------------------------------------------------------------- report


_f = combine._f


def _close_reference(window: str) -> pl.DataFrame:
    """Latest same-close result of every alpha and combiner configuration in the registry."""
    runs = pl.read_parquet(evaluate.RUNS_PATH).filter(
        (pl.col("window") == window) & pl.col("headline")
    )
    return (
        runs.sort("created")
        .group_by("alpha")
        .agg(
            pl.col("sharpe_net").last(), pl.col("sharpe_gross").last(), pl.col("turnover").last()
        )  # fmt: skip
    )


def write_report(window: str = "is") -> str:
    p1530, _, q = cached()
    cov = coverage(p1530, q)
    al = pl.read_parquet(OUT_DIR / f"alphas_{window}.parquet")
    cb = pl.read_parquet(OUT_DIR / f"combiner_{window}.parquet")
    ref = _close_reference(window)
    lo, hi = panel.WINDOWS[window]
    L = [
        "# Execution at 15:30: decide before the close, trade in the last half hour",
        "",
        f"Window **{window}** ({lo} to {hi}). Method in `veyra/research/exec1530.py`: every "
        "signal is recomputed on a panel whose prices are taken at 15:30 ET, then filled either "
        "at the close by a market-on-close order (**moc**) or at the 15:30-16:00 VWAP including "
        "the closing auction (**vwap**). The close columns are the library and combiner as "
        "they stand (decided and filled at the same close). Sharpe ratios are annualised and "
        "net of 5 bps per side (alphas) or of the cost model (combiner), both with 50 bps a "
        "year borrow.",
        "",
        "Share of universe name-sessions with a 15:30 price (else the close stands in): "
        + ", ".join(
            f"{r['year']} {100 * r['with_1530']:.1f}%"
            for r in cov.filter(pl.col("year") >= 2010).iter_rows(named=True)
        )
        + ".",  # fmt: skip
        "",
        "## Combiner",
        "",
        "| horizon | kappa | SR net close | SR net moc | SR net vwap | SR gross close | "
        "SR gross moc | SR gross vwap | turnover vwap |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    refd = {r["alpha"]: r for r in ref.iter_rows(named=True)}
    for (H, k), g in cb.group_by(["horizon", "kappa"], maintain_order=True):
        by = {r["fill"]: r for r in g.iter_rows(named=True)}
        c = refd.get(f"combiner_opt_h{H}_k{k:g}", {})
        m, v = by.get("moc", {}), by.get("vwap", {})
        L.append(
            f"| {H} | {k:g} | {_f(c.get('sharpe_net'))} | {_f(m.get('sharpe_net_model'))} | "
            f"{_f(v.get('sharpe_net_model'))} | {_f(c.get('sharpe_gross'))} | "
            f"{_f(m.get('sharpe_gross'))} | {_f(v.get('sharpe_gross'))} | "
            f"{100 * v.get('turnover', float('nan')):.1f}% |"
        )
    L += [
        "",
        "## Alphas",
        "",
        "Best-smoothing net Sharpe at 5 bps per side (the library's headline), and gross.",
        "",
        "| alpha | SR net close | SR net moc | SR net vwap | SR gross close | SR gross moc | "
        "SR gross vwap |",
        "|---|---|---|---|---|---|---|",
    ]
    rows = []
    for r in al.iter_rows(named=True):
        c = refd.get(r["alpha"], {})
        rows.append((r, c))
    rows.sort(key=lambda rc: -np.nan_to_num(rc[1].get("sharpe_net", np.nan), nan=-9))
    for r, c in rows:
        L.append(
            f"| {r['alpha']} | {_f(c.get('sharpe_net'))} | {_f(r['sharpe_net_moc'])} | "
            f"{_f(r['sharpe_net_vwap'])} | {_f(c.get('sharpe_gross'))} | "
            f"{_f(r['sharpe_gross_moc'])} | {_f(r['sharpe_gross_vwap'])} |"
        )
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    return str(REPORT)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(
        prog="python -m veyra.research.exec1530",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("panels", help="build the 15:30 and fill panels and print coverage")
    s = sub.add_parser("alphas", help="recompute and evaluate every alpha at 15:30")
    s.add_argument("names", nargs="*")
    s.add_argument("--workers", type=int, default=4)
    c = sub.add_parser("combine", help="run the combiner on the 15:30 scores")
    c.add_argument("--horizons", type=int, nargs="+", default=[1, 5])
    c.add_argument("--kappas", type=float, nargs="+", default=[0.2, 0.5, 1.0])
    c.add_argument("--workers", type=int, default=4)
    sub.add_parser("report", help="write reports/execution_1530.md")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.cmd == "panels":
        p1530, _, q = cached()
        with pl.Config(tbl_rows=30):
            print(coverage(p1530, q))
    elif args.cmd == "alphas":
        print(score_all(args.names or None, workers=args.workers))
    elif args.cmd == "combine":
        combine_all(horizons=tuple(args.horizons), kappas=tuple(args.kappas),
                    workers=args.workers)  # fmt: skip
        print(f"wrote {write_report()}")
    else:
        print(f"wrote {write_report()}")


if __name__ == "__main__":
    main()
