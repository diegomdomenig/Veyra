"""Run alphas through the evaluation harness and write the reports.

- ``run(names, window)`` evaluates alphas in parallel worker processes, records every
  evaluation in the trial registry and writes a tear sheet per alpha to ``reports/alphas/``.
  Each alpha's prepared (ranked, neutralised) score is saved to ``data/research/scores/`` so
  combinations can be built without recomputing.
- ``report(window)`` writes ``reports/alpha_library.md``: every alpha side by side, deflated
  Sharpe against the number of trials, style attribution, P&L correlations, and equal-weight
  combinations (of P&L streams, and of the signals themselves so that trades net out).
- Alphas are style-neutral by default (beta, volatility and size regressed out, see
  ``veyra.research.risk``). ``variant`` evaluates and reports another version of every alpha
  instead: ``"plain"`` (named ``<alpha>.plain``, industry or market neutral only) or a factor
  set such as ``"barra"`` (``<alpha>.barra``, neutral to every style factor) or an explicit
  list such as ``"beta,size"``. Each variant gets its own ``reports/alpha_library_<v>.md``,
  comparing every alpha with its default version; the main report compares the default with
  the plain variant.
- Combinations leave out alphas listed in ``REDUNDANT_OF`` (near-copies of momentum).

The pseudo-holdout window ("ph") may only be evaluated with ``allow_ph=True``, once per
alpha (``veyra.research.ph``): each alpha's smoothing half-life is frozen to the one chosen
in-sample (``summary_is.parquet``), reported next to h = 0, and never chosen on PH data; the
tear sheets go to ``reports/pseudo_holdout/alphas/`` (in-sample ones are never touched), and
each run is appended to ``reports/pseudo_holdout_log.md``.
"""

from __future__ import annotations

import dataclasses
import json
import logging
import os
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
import polars as pl

from veyra import config
from veyra.research import evaluate, ops, panel, ph, risk, stats
from veyra.research.alphas import REDUNDANT_OF, REGISTRY, Alpha, Ctx, get

log = logging.getLogger(__name__)

SCORES_DIR = config.DATA_DIR / "research" / "scores"
ALPHA_REPORTS = config.REPORTS_DIR / "alphas"
PH_ALPHA_REPORTS = config.REPORTS_DIR / "pseudo_holdout" / "alphas"
LIBRARY_REPORT = config.REPORTS_DIR / "alpha_library.md"
WARMUP = 300  # sessions of look-back computed before the first evaluated session
PLAIN = "plain"
VOL = "vol"  # variant: default neutralisation, volatility-scaled positions

_P: panel.Panel | None = None
_CTX: Ctx | None = None
_CM: dict | None = None


def _setup() -> tuple[panel.Panel, Ctx, dict]:
    global _P, _CTX, _CM
    if _P is None:
        from veyra.research import costs, slots

        slots.acquire_slot()  # bounds the number of panel-holding processes on the machine

        _P = panel.cached()
        _CTX = Ctx(_P, start_row=max(_P.index(panel.IS_START) - WARMUP, 0), persist=True)
        model: dict = {}

        def part(k):  # the cost model, built once and kept on disk with the other panels
            if not model:
                model.update(costs.model(_P))
            return model[k]

        _CM = {k: _CTX.get(f"cost_{k}", lambda k=k: part(k)) for k in ("spread", "impact")}
    return _P, _CTX, _CM


def suffix(v: str | None) -> str:
    """Name suffix of a variant: "" for the default, ".plain", ".barra", ".beta-size"."""
    return "." + v.replace(",", "-").replace(" ", "") if v else ""


def _neutral(base: str, v: str | None) -> str:
    if not v or v == VOL:
        return f"{base}+style"
    if v == PLAIN:
        return base
    risk.factor_set(v)  # validates
    return f"{base}+style:{v}"


def variant(a: Alpha, v: str | None) -> Alpha:
    """The alpha itself (``v`` None), its plain variant (``"plain"``) or its variant
    neutral to the factor set ``v``."""
    if not v:
        return a
    if v == VOL:
        return dataclasses.replace(a, name=a.name + suffix(v), scale="vol")
    base = a.neutral.partition("+")[0]
    return dataclasses.replace(a, name=a.name + suffix(v), neutral=_neutral(base, v))


def frozen_halflife(name: str) -> dict:
    """The in-sample headline of alpha ``name`` (variant suffix included), which a PH run
    must reuse: ``{"halflife", "config", "created", "git"}`` from ``summary_is.parquet``.
    Raises if the alpha was never evaluated in-sample (``_work`` then checks that its
    definition, ``config``, has not changed since)."""
    path = evaluate.REGISTRY_DIR / "summary_is.parquet"
    rows = (
        pl.read_parquet(path).filter(pl.col("alpha") == name) if path.exists() else pl.DataFrame()
    )
    if rows.is_empty():
        raise LookupError(f"{name}: no in-sample evaluation to freeze the half-life from")
    r = rows.row(-1, named=True)
    return {"halflife": float(r["halflife"]), "config": r["config"], "created": r["created"],
            "git": r["git"]}  # fmt: skip


def _ph_halflives(h: float) -> tuple[float, ...]:
    """Half-lives evaluated on the PH: unsmoothed and the frozen in-sample one, nothing to
    choose between (the headline is always the frozen one)."""
    return (0.0,) if h == 0 else (0.0, h)


def _work(
    name: str, window: str, v: str | None = None, frozen: dict | None = None
) -> evaluate.Evaluation:
    """Evaluate one alpha. ``frozen`` (PH only): the in-sample headline (``frozen_halflife``)
    whose half-life is used as the headline instead of choosing one."""
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
    p, ctx, cm = _setup()
    a = variant(get(name), v)
    raw = a.fn(p, ctx)
    x = evaluate.prepare(raw, ctx, a.neutral, a.transform)
    if window == "ph":
        if frozen is None:
            raise ValueError("a PH evaluation needs the frozen in-sample half-life")
        ph.guard(p.dates[-1], "panel")  # the panel itself ends before the sealed years
        cfg = evaluate.config_hash(a, evaluate.HALFLIVES)
        if cfg != frozen["config"]:
            raise RuntimeError(
                f"{a.name}: definition changed since its in-sample run "
                f"(config {cfg} != {frozen['config']}); the PH run must use the frozen alpha"
            )
        h = frozen["halflife"]
        ev = evaluate.evaluate(a, p, ctx, window, cost_model=cm, x=x,
                               halflives=_ph_halflives(h), headline=h)  # fmt: skip
        ev.meta.update(frozen_halflife=h, is_config=frozen["config"], is_git=frozen["git"],
                       is_created=frozen["created"])  # fmt: skip
        return ev  # PH scores are not saved: the in-sample score cache stays as it was
    ev = evaluate.evaluate(a, p, ctx, window, cost_model=cm, raw=raw, x=x)
    SCORES_DIR.mkdir(parents=True, exist_ok=True)
    np.save(SCORES_DIR / f"{a.name}.npy", x.astype(np.float32))
    return ev


def _work_detached(
    name: str, window: str, v: str | None = None, frozen: dict | None = None
) -> evaluate.Evaluation:
    """``_work`` for a pool worker: the result goes back without its alpha, whose function
    may be a closure (the ix alphas) that cannot be pickled; the parent re-attaches it."""
    return dataclasses.replace(_work(name, window, v, frozen), alpha=None)


def _work_batch(
    names: list[str], window: str, v: str | None, frozen: dict
) -> list[evaluate.Evaluation]:
    """One pool worker's whole share of a run, so that it loads the panel once and exits."""
    return [_work_detached(n, window, v, frozen[n]) for n in names]


def run(
    names: list[str] | None,
    window: str = "is",
    workers: int = 6,
    allow_ph: bool = False,
    v: str | None = None,
    rerun_reason: str | None = None,
):
    """Evaluate ``names`` (all alphas when empty) on ``window`` and record them.

    ``window="ph"`` needs ``allow_ph=True`` and runs each alpha once: an alpha already in
    ``reports/pseudo_holdout_log.md`` is refused (before anything is computed) unless
    ``rerun_reason`` is given. Its half-life is the in-sample one, its tear sheet goes to
    ``reports/pseudo_holdout/alphas/`` and its run is logged with ``ph.log_ph_run``."""
    ph.require(window, allow_ph)
    names = names if names else sorted(REGISTRY)
    for n in names:
        get(n)
    frozen: dict[str, dict | None] = dict.fromkeys(names)
    if window == "ph":
        for n in names:
            full = n + suffix(v)
            ph.check_not_run(full, rerun_reason)
            frozen[n] = frozen_halflife(full)
    from veyra.research import fund, slots

    # A worker holds its evaluation slot until it exits. A pool worker that sat idle with its
    # slot after finishing would block other runs' workers (and its own siblings) forever, so
    # each worker gets one batch of names and exits when it is done (max_tasks_per_child=1).
    workers = min(workers, slots.slots())
    in_process = workers <= 1 or len(names) == 1
    if in_process:
        slots.acquire_slot()  # this process evaluates: hold a slot before loading the panel
    # lay fundamentals on the panel once, before any worker starts
    fund.build(_setup()[0] if in_process else panel.cached())
    out = []
    if in_process:
        for n in names:
            out.append(_work(n, window, v, frozen[n]))
    else:
        os.environ["OPENBLAS_NUM_THREADS"] = "2"
        k = min(workers, len(names))
        batches = [names[i::k] for i in range(k)]
        with ProcessPoolExecutor(max_workers=k, max_tasks_per_child=1) as ex:
            futs = [
                ex.submit(_work_batch, b, window, v, {n: frozen[n] for n in b}) for b in batches
            ]
            for f in as_completed(futs):
                for ev, n in zip(f.result(), batches[futs.index(f)], strict=True):
                    out.append(dataclasses.replace(ev, alpha=variant(get(n), v)))
    for ev in sorted(out, key=lambda e: e.alpha.name):
        evaluate.record(ev)
        write_tearsheet(ev)
        if window == "ph":
            _log_ph(ev, rerun_reason)
    return out


def _ph_year(ev: evaluate.Evaluation, y: int) -> dict:
    r = next((r for r in ev.by_year if r["year"] == y), None)
    if r is None:
        return {"sharpe_gross": float("nan"), "sharpe_net": float("nan"), "ic": float("nan")}
    return {"sharpe_gross": r["sharpe_gross"], "sharpe_net": r["sharpe_net"], "ic": r["ic"]}


def _log_ph(ev: evaluate.Evaluation, rerun_reason: str | None = None) -> str:
    """One line in the PH log: headline at the frozen in-sample half-life, and h0."""
    s, a = ev.summary, ev.alpha
    h0 = next(r for r in ev.by_halflife if r["halflife"] == 0)
    return ph.log_ph_run(
        a.name,
        family=f"daily {a.family}",
        gross={"sharpe": s["sharpe_gross"], "sharpe_h0": s["sharpe_gross_h0"],
               "ic_mean": s["ic_mean"], "ic_t": s["ic_t_nw"]},
        net={"sharpe_5bps": s["sharpe_net"], "sharpe_h0": h0["sharpe_net"],
             "sharpe_model": s["sharpe_net_model"], "turnover": s["turnover"]},
        by_year={y: _ph_year(ev, y) for y in ph.PH_YEARS},
        frozen={"halflife": ev.meta.get("frozen_halflife"), "neutral": a.neutral,
                "scale": a.scale, "cost_bps_side": evaluate.COST_BPS,
                "config": ev.meta.get("is_config"), "is_run_git": ev.meta.get("is_git"),
                "is_run_created": ev.meta.get("is_created")},
        variants=[f"h{s['halflife']:g} (in-sample half-life, headline)", "h0 (unsmoothed)"],
        note=f"window {ev.start}..{ev.end}; same-close execution",
        rerun_reason=rerun_reason,
    )  # fmt: skip


# --------------------------------------------------------------------------- tear sheet


def _f(x, nd=2, pct=False) -> str:
    if x is None or not np.isfinite(x):
        return "n/a"
    return f"{x * 100:.{nd}f}%" if pct else f"{x:.{nd}f}"


def write_tearsheet(ev: evaluate.Evaluation) -> None:
    """``reports/alphas/<name>.md`` for in-sample runs; PH runs go to
    ``reports/pseudo_holdout/alphas/<name>.md`` and never overwrite an in-sample sheet."""
    a, s = ev.alpha, ev.summary
    is_ph = ev.window == "ph"
    out_dir = PH_ALPHA_REPORTS if is_ph else ALPHA_REPORTS
    out_dir.mkdir(parents=True, exist_ok=True)
    h_label = "smoothing half-life, frozen from in-sample" if is_ph else "best smoothing half-life"
    best = "frozen half-life" if is_ph else "best half-life"
    L = [
        f"# {a.name}",
        "",
        f"{a.description}.",
        "",
        f"Family {a.family}, catalogue idea {a.idea}; neutralisation: {a.neutral}; "
        f"window {ev.window} ({ev.start} to {ev.end}); traded at the same close; "
        f"gross exposure 1 (half long, half short).",
        "",
        "## Summary",
        "",
        "| metric | value |",
        "|---|---|",
        f"| rank IC (1 session ahead), mean | {_f(s['ic_mean'], 4)} |",
        f"| IC information ratio, annualised | {_f(s['ic_ir_ann'])} |",
        f"| IC t-stat (Newey-West, 10 lags) | {_f(s['ic_t_nw'])} |",
        f"| years with positive IC | {_f(s['ic_pos_years'], 0, True)} |",
        f"| share of names scored exactly 0 (sparse above {evaluate.SPARSE:.0%}) | "
        f"{_f(s.get('sparsity'), 0, True)} |",
        f"| event IC (scored names only), mean / t-stat | {_f(s.get('ic_event_mean'), 4)} / "
        f"{_f(s.get('ic_event_t_nw'))} |",
        f"| P&L t-stat, gross, unsmoothed (Newey-West) | {_f(s.get('pnl_t_h0'))} |",
        f"| {h_label} (sessions) | {s['halflife']:g} |",
        f"| Sharpe, gross, unsmoothed | {_f(s['sharpe_gross_h0'])} |",
        f"| Sharpe, gross, {best} | {_f(s['sharpe_gross'])} |",
        f"| **Sharpe, net of 5 bps/side** | **{_f(s['sharpe_net'])}** |",
        f"| Sharpe, net, traded one session later | {_f(s['sharpe_net_lag1'])} |",
        f"| Sharpe, net of the cost model ($100M) | {_f(s['sharpe_net_model'])} |",
        f"| annual return, net of 5 bps | {_f(s['ann_ret_net'], 2, True)} |",
        f"| daily turnover | {_f(s['turnover'], 1, True)} |",
        f"| cost-model cost a year | {_f(s['cost_model_ann'], 2, True)} |",
        f"| long leg / short leg excess return a year | {_f(s['long_leg_ann'], 2, True)} / {_f(s['short_leg_ann'], 2, True)} |",
        f"| beta to the equal-weighted market | {_f(s['beta'])} |",
        f"| universe coverage | {_f(s['coverage'], 0, True)} |",
        "",
        f"## Style attribution (daily gross P&L of the {best})",
        "",
        "Correlation of the P&L with each factor's daily return (market = equal-weighted "
        "members; styles = within-industry cross-sectional regression returns), the share of "
        "P&L variance the factors explain, and the net Sharpe of what they do not explain.",
        "",
        "| " + " | ".join(risk.FACTORS) + " | R² | Sharpe net, residual |",
        "|---|" + "---|" * (len(risk.FACTORS) + 1),
        "| "
        + " | ".join(_f(s.get(f"corr_{k}")) for k in risk.FACTORS)
        + f" | {_f(s.get('style_r2'))} | {_f(s.get('sharpe_resid_net'))} |",
        "",
        "## Smoothing (EWMA half-life of the score)",
        "",
        "| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |",
        "|---|---|---|---|---|---|",
    ]
    for r in ev.by_halflife:
        L.append(
            f"| {r['halflife']:g} | {_f(r['sharpe_net'])} | {_f(r['sharpe_gross'])} | "
            f"{_f(r['ann_ret_net'], 2, True)} | {_f(r['cost_ann'], 2, True)} | {_f(r['turnover'], 1, True)} |"
        )
    L += [
        "",
        "## IC decay (rank IC against the return k sessions ahead)",
        "",
        "| k | " + " | ".join(str(k) for k in range(1, len(ev.decay) + 1)) + " |",
        "|---|" + "---|" * len(ev.decay),
        "| IC x 100 | " + " | ".join(f"{d * 100:.2f}" for d in ev.decay) + " |",
        "",
        f"## By year ({best})",
        "",
        "| year | IC x 100 | Sharpe gross | Sharpe net |",
        "|---|---|---|---|",
    ]
    for r in ev.by_year:
        L.append(
            f"| {r['year']} | {r['ic'] * 100:.2f} | {_f(r['sharpe_gross'])} | {_f(r['sharpe_net'])} |"
        )
    L += [
        "",
        "## IC by liquidity tercile (63-session dollar volume)",
        "",
        "| low | mid | high |",
        "|---|---|---|",
        "| " + " | ".join(f"{ev.by_size[k] * 100:.2f}" for k in ("low", "mid", "high")) + " |",
        "",
    ]
    if is_ph:
        L[1:1] = [
            "",
            f"**Pseudo-holdout run** (one frozen run): the half-life is the in-sample one "
            f"(h = {s['halflife']:g}), not chosen on this window; the in-sample tear sheet is "
            f"[reports/alphas/{a.name}.md](../../alphas/{a.name}.md).",
        ]
    (out_dir / f"{a.name}.md").write_text("\n".join(L), encoding="utf-8")


# --------------------------------------------------------------------------- library report


def _load_pnl(window: str, names: list[str], col: str) -> pl.DataFrame:
    frames = []
    for n in names:
        path = evaluate.REGISTRY_DIR / "pnl" / window / f"{n}.parquet"
        if path.exists():
            frames.append(pl.read_parquet(path).select("date", pl.col(col).alias(n)))
    out = frames[0]
    for f in frames[1:]:
        out = out.join(f, on="date", how="full", coalesce=True)
    return out.sort("date").fill_null(0.0)


def _combo_sharpe(M: np.ndarray) -> float:
    """Sharpe of an equal-risk average of the columns of M (each scaled to unit vol)."""
    sd = M.std(axis=0, ddof=1)
    Z = M / np.where(sd > 0, sd, 1.0)
    c = Z.mean(axis=1)
    return float(c.mean() / c.std(ddof=1) * np.sqrt(evaluate.ANN))


def signal_combo(
    names: list[str],
    window: str = "is",
    neutral: str = "industry+style",
    suffix: str = "",
    scale: str = "rank",
) -> evaluate.Evaluation:
    """Equal-weight combination of the prepared scores (z-scored per session), evaluated as
    one alpha: trades of different signals net out before costs."""
    p, ctx, cm = _setup()
    acc = np.zeros((p.T, p.N))
    n = np.zeros((p.T, p.N))
    for name in names:
        x = np.load(SCORES_DIR / f"{name}.npy").astype(np.float64)
        z = ops.cs_zscore(x, ctx.univ)
        ok = np.isfinite(z)
        acc += np.where(ok, z, 0)
        n += ok
    raw = np.where(n > 0, acc / np.maximum(n, 1), np.nan)
    a = Alpha(
        name=f"combo_{len(names)}{suffix}", family="combo", idea="-",
        description="Equal-weight combination of: " + ", ".join(names),
        fn=lambda p_, c_: raw, neutral=neutral, scale=scale,
    )  # fmt: skip
    return evaluate.evaluate(a, p, ctx, window, cost_model=cm, raw=raw)


def report(window: str = "is", v: str | None = None) -> str:
    if window != "is":
        # the library report overwrites reports/alpha_library.md, selects combinations on
        # the window's IC and records new trials: none of that may happen on the PH
        raise PermissionError("the library report is in-sample only; PH results are in "
                              "reports/pseudo_holdout/")  # fmt: skip
    summ_path = evaluate.REGISTRY_DIR / f"summary_{window}.parquet"
    if not summ_path.exists():
        raise FileNotFoundError("no evaluations yet: run `veyra alpha eval` first")
    all_summ = pl.read_parquet(summ_path)
    sfx = suffix(v)
    # the daily-idea builds (dx_*, about 1,400 grid cells) have their own reports
    # (reports/daily_ideas/); this report covers the library proper
    wanted = {a + sfx for a in REGISTRY if not a.startswith("dx_")}
    summ = all_summ.filter(pl.col("alpha").is_in(list(wanted)))
    if summ.is_empty():
        raise FileNotFoundError(f"no evaluations of the {v or 'default'} variants yet")
    names = summ.sort("family", "alpha")["alpha"].to_list()

    tr = evaluate.trials(window)
    n_trials = tr.height
    sr_daily = (tr["sharpe_net"] / np.sqrt(evaluate.ANN)).to_numpy()
    sr_var = float(np.nanvar(sr_daily)) if n_trials > 1 else 0.0

    net = _load_pnl(window, names, "net_best")
    gross = _load_pnl(window, names, "gross_best")
    G = gross.select(names).to_numpy()
    N = net.select(names).to_numpy()
    dsr = {n: stats.deflated_sharpe(N[:, i], n_trials, sr_var) for i, n in enumerate(names)}

    rows = summ.sort("sharpe_gross_h0", descending=True, nulls_last=True)
    title = f"Alpha library, {v} variants" if v else "Alpha library"
    L = [
        f"# {title}",
        "",
        f"Window: **{window}** ({net['date'].min()} to {net['date'].max()}). Same-close "
        "execution, gross exposure 1, ranked and neutralised within the top-1000 universe "
        "(one line per company). Net Sharpe is at 5 bps per side plus 50 bps a year borrow on "
        "the short book, using the best of the EWMA smoothing half-lives "
        f"{', '.join(f'{h:g}' for h in evaluate.HALFLIVES)} (that choice is counted as trials). "
        "The cost-model column uses name-level spread and square-root impact at $100M "
        "(see `research/costs.py`; spreads are provisional until calibrated on quotes).",
        "",
    ]
    if v == PLAIN:
        L += [
            "Each alpha here is only industry- (or market-) neutral, without the style "
            "neutralisation the library uses by default.",
            "",
        ]
    elif v == VOL:
        L += [
            "Each alpha keeps its default neutralisation, but positions are the neutralised "
            "score divided by the name's 63-session volatility (floored at the 10th "
            "percentile), neutralised again: every name contributes similar risk.",
            "",
        ]
    elif v:
        L += [
            "Each alpha's score is industry- (or market-) neutral with these style factors "
            f"regressed out every session: {', '.join(risk.factor_set(v))} "
            "(`veyra.research.risk`).",
            "",
        ]
    else:
        L += [
            "Each alpha's score is industry- (or market-) neutral with beta, volatility and "
            "size (log market cap from EDGAR share counts) also regressed out every session "
            "(`veyra.research.risk`). Momentum and reversal are left in on purpose.",
            "",
        ]
    L += [
        f"Trials so far in this window: **{n_trials}** (alpha configurations x half-lives). "
        "DSR is the deflated Sharpe: the probability that the alpha's net Sharpe beats the "
        "best of that many zero-skill trials; the protocol asks for > 0.95. R² is the share "
        "of daily gross P&L variance explained by the market and all the style factors; SR "
        "resid is the net Sharpe of what they leave unexplained.",
        "",
        "| alpha | idea | IC x100 | IC t | IC+ yrs | h | turnover | SR gross h0 | SR gross | **SR net** | SR lag1 | SR model | R² | SR resid | DSR |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows.iter_rows(named=True):
        L.append(
            f"| [{r['alpha']}](alphas/{r['alpha']}.md) | {r['idea']} | {r['ic_mean'] * 100:.2f} | "
            f"{_f(r['ic_t_nw'], 1)} | {_f(r['ic_pos_years'], 0, True)} | {r['halflife']:g} | "
            f"{_f(r['turnover'], 1, True)} | {_f(r['sharpe_gross_h0'])} | {_f(r['sharpe_gross'])} | "
            f"**{_f(r['sharpe_net'])}** | {_f(r['sharpe_net_lag1'])} | {_f(r['sharpe_net_model'])} | "
            f"{_f(r.get('style_r2'))} | {_f(r.get('sharpe_resid_net'))} | {_f(dsr[r['alpha']])} |"
        )

    # style attribution
    L += [
        "",
        "## Style attribution",
        "",
        "Correlation of each alpha's daily gross P&L with the factor returns.",
        "",
        "| alpha | " + " | ".join(risk.FACTORS) + " | R² |",
        "|---|" + "---|" * (len(risk.FACTORS) + 1),
    ]
    for r in summ.sort("family", "alpha").iter_rows(named=True):
        L.append(
            f"| {r['alpha']} | "
            + " | ".join(_f(r.get(f"corr_{k}")) for k in risk.FACTORS)
            + f" | {_f(r.get('style_r2'))} |"
        )

    # correlations of gross P&L
    C = np.corrcoef(G.T)
    L += [
        "",
        "## Correlation of daily gross P&L",
        "",
        "| | " + " | ".join(names) + " |",
        "|---|" + "---|" * len(names),
    ]
    for i, n in enumerate(names):
        L.append(f"| {n} | " + " | ".join(f"{C[i, j]:.2f}" for j in range(len(names))) + " |")
    off = C[np.triu_indices(len(names), 1)]
    L += [
        "",
        f"Mean pairwise correlation: {off.mean():.2f}; median |corr|: {np.median(np.abs(off)):.2f}.",
    ]

    if not v:
        L += _comparison(all_summ, window, names, PLAIN, "plain", "default")
    else:
        default = [n.removesuffix(sfx) for n in names]
        L += _comparison(all_summ, window, default, v, "default", v, swap=True)

    # combinations: one representative per redundant cluster
    names = [n for n in names if n.removesuffix(sfx) not in REDUNDANT_OF]
    keep = [i for i, n in enumerate(gross.select(pl.exclude("date")).columns) if n in names]
    G, N = G[:, keep], N[:, keep]
    pos = [n for n in names if summ.filter(pl.col("alpha") == n)["ic_t_nw"][0] > 2]
    L += [
        "",
        "## Combinations (equal weight, in-sample selection where noted)",
        "",
        f"Momentum near-copies are left out ({', '.join(sorted(REDUNDANT_OF))}); "
        f"{sorted(set(REDUNDANT_OF.values()))[0]} represents them.",
        "",
        "| combination | names | Sharpe gross | Sharpe net |",
        "|---|---|---|---|",
        f"| P&L streams, all alphas | {len(names)} | {_combo_sharpe(G):.2f} | {_combo_sharpe(N):.2f} |",
    ]
    if len(pos) >= 2:
        idx = [names.index(n) for n in pos]
        L.append(
            f"| P&L streams, IC t > 2 (selected in-sample) | {len(pos)} | "
            f"{_combo_sharpe(G[:, idx]):.2f} | {_combo_sharpe(N[:, idx]):.2f} |"
        )
    combos = {"all alphas": names}
    if len(pos) >= 2:
        combos["IC t > 2 (selected in-sample)"] = pos
    neutral = _neutral("industry", v)
    for label, members in combos.items():
        ev = signal_combo(members, window, neutral, sfx, "vol" if v == VOL else "rank")
        evaluate.record(ev)
        s = ev.summary
        L.append(
            f"| Signals averaged, {label} | {len(members)} | {_f(s['sharpe_gross'])} | "
            f"{_f(s['sharpe_net'])} (h={s['halflife']:g}, turnover {_f(s['turnover'], 1, True)}, "
            f"model {_f(s['sharpe_net_model'])}, R² {_f(s.get('style_r2'))}, "
            f"resid {_f(s.get('sharpe_resid_net'))}) |"
        )
    L += [
        "",
        "Signal combinations are where trades of different alphas net out, so they show what "
        "breadth buys after costs. Selection by in-sample IC t makes the second rows optimistic.",
        "",
    ]
    out = config.REPORTS_DIR / f"alpha_library_{sfx[1:]}.md" if v else LIBRARY_REPORT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    return str(out)


def _comparison(
    all_summ: pl.DataFrame,
    window: str,
    names: list[str],
    v: str,
    label_a: str,
    label_b: str,
    swap: bool = False,
) -> list[str]:
    """Each alpha in ``names`` against its variant ``v``. Columns show version a then b:
    the variant first (``swap=False``) or the alpha as named first (``swap=True``)."""
    rows = {r["alpha"]: r for r in all_summ.iter_rows(named=True)}
    pairs = [(n + suffix(v), n) for n in names if n + suffix(v) in rows and n in rows]
    if swap:
        pairs = [(n, w) for w, n in pairs]
    if not pairs:
        return []
    a_, b_ = label_a, label_b
    L = [
        "",
        f"## Each alpha: {a_} against {b_}",
        "",
        f"| alpha | IC t, {a_} | IC t, {b_} | SR gross, {a_} | SR gross, {b_} | SR net, {a_} | "
        f"SR net, {b_} | R², {a_} | R², {b_} | P&L corr |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    ga = _load_pnl(window, [a for a, _ in pairs], "gross_best")
    gb = _load_pnl(window, [b for _, b in pairs], "gross_best")
    both = ga.join(gb, on="date", how="inner")
    for a, b in sorted(pairs, key=lambda x: -(rows[x[1]]["sharpe_net"] or -9)):
        ra, rb = rows[a], rows[b]
        c = float(np.corrcoef(both[a].to_numpy(), both[b].to_numpy())[0, 1])
        L.append(
            f"| {b} | {_f(ra['ic_t_nw'], 1)} | {_f(rb['ic_t_nw'], 1)} | {_f(ra['sharpe_gross'])} | "
            f"{_f(rb['sharpe_gross'])} | {_f(ra['sharpe_net'])} | **{_f(rb['sharpe_net'])}** | "
            f"{_f(ra.get('style_r2'))} | {_f(rb.get('style_r2'))} | {c:.2f} |"
        )
    med = []
    for frame in (ga, gb):
        C = np.corrcoef(frame.select(pl.exclude("date")).to_numpy().T)
        med.append(np.median(np.abs(C[np.triu_indices(len(pairs), 1)])))
    L += [
        "",
        f"Median |correlation| between alphas' gross P&L: {med[0]:.2f} {a_}, {med[1]:.2f} {b_}.",
    ]
    return L


def summary_json(window: str = "is") -> str:
    p = evaluate.REGISTRY_DIR / f"summary_{window}.parquet"
    return (
        json.dumps(pl.read_parquet(p).select("alpha", "sharpe_net").to_dicts())
        if p.exists()
        else "[]"
    )
