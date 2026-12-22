"""Run the Phase 4 strategies and write ``reports/backtest_dev.md`` (or the holdout report).

Development (default) loads data through ``panel.SEALED_END`` only and runs every
configuration in ``CONFIGS``: the headline strategies plus a few structural variants and
sensitivities. The holdout run (``veyra backtest --holdout``, only with ``VEYRA_HOLDOUT=open``)
loads data through ``panel.DEV_END``, runs only ``HEADLINE``, reports sessions from
``panel.HOLDOUT_START`` on, and appends a line to ``HOLDOUT_LOG`` so every look at the
holdout is on record.
"""

from __future__ import annotations

import logging
import os
from concurrent.futures import ProcessPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import backtest as bt
from veyra.research import pairs, panel, pca, ph

log = logging.getLogger(__name__)

RESEARCH_DIR = panel.research_dir()
HOLDOUT_LOG = config.REPORTS_DIR / "backtest_holdout_log.md"

CONFIGS: dict[str, tuple[str, object, str]] = {
    "pca": ("pca", pca.Params(), "PCA residuals, dollar-neutral (headline)"),
    "pca_market": ("pca", pca.Params(hedge="market"), "PCA, market-factor hedge"),
    "pca_factors": ("pca", pca.Params(hedge="factors"), "PCA, all-factor hedge (paper)"),
    "pca_s1.0": ("pca", pca.Params(s_open=1.0), "PCA, open at |s| > 1.0"),
    "pca_s1.5": ("pca", pca.Params(s_open=1.5), "PCA, open at |s| > 1.5"),
    "pca_k5": ("pca", pca.Params(n_factors=5), "PCA, 5 factors"),
    "pairs": ("pairs", pairs.Params(), "Pairs within 2-digit SIC (headline)"),
    "pairs_z1.5": ("pairs", pairs.Params(z_open=1.5), "Pairs, open at |z| > 1.5"),
    "pairs_z2.5": ("pairs", pairs.Params(z_open=2.5), "Pairs, open at |z| > 2.5"),
}
# Fixed before the holdout is looked at; changing them after a holdout run spoils it.
HEADLINE = ("pca", "pairs")
COST_SWEEP = (0.0, 2.0, 5.0, 10.0, 20.0)
CAPACITY_AUM = 100e6


def _period(holdout: bool):
    return (panel.HOLDOUT_START, None) if holdout else (panel.DEV_START, panel.SEALED_END)


def _capacity(W: np.ndarray, p: panel.Panel, lo: int, hi: int) -> dict:
    """Trades at ``CAPACITY_AUM`` as a share of each name's dollar volume that day."""
    r = np.nan_to_num(p.ret[lo:hi])
    w = W[lo:hi]
    prev = np.vstack([W[lo - 1 : lo], w[:-1]])
    trade = np.abs(w - prev * (1 + r)) * CAPACITY_AUM
    dv = p.dv[lo:hi]
    m = (trade > 0) & np.isfinite(dv) & (dv > 0)
    part = trade[m] / dv[m]
    if not len(part):
        return {}
    return {
        "median": float(np.median(part)),
        "p95": float(np.quantile(part, 0.95)),
        "share_over_5pct": float((part > 0.05).mean()),
    }


def run_one(name: str, panel_path: str, holdout: bool) -> dict:
    """Weights, backtests and statistics for one configuration (runs in a worker)."""
    kind, params, label = CONFIGS[name]
    p = panel.load_file(panel_path)
    start, end = _period(holdout)
    lo = p.index(start)
    hi = p.T if end is None else p.index(end) + 1
    module = pca if kind == "pca" else pairs
    # The first decision is at the close before the period's first session.
    W, info = module.weights(p, params, start_row=lo - 1, end_row=hi - 1)
    mkt = panel.market_return(p)[lo:hi]

    out = {"name": name, "kind": kind, "label": label, "params": params.describe(), "info": info}
    res = {}
    for lag in (0, 1):
        r = bt.run(W, p.ret, p.dates, lag=lag, suspect=p.suspect).window(start, end)
        res[lag] = r
        out[f"stats_lag{lag}"] = bt.stats(r, mkt)
    out["yearly"] = bt.yearly(res[0])
    out["cost_sweep"] = {
        c: bt.stats(bt.run(W, p.ret, p.dates, cost_bps=c).window(start, end)) for c in COST_SWEEP
    }
    out["capacity"] = _capacity(W, p, lo, hi)
    out["dates"] = res[0].dates
    out["net"] = res[0].net
    out["net_lag1"] = res[1].net
    out["market"] = mkt
    return out


def run(holdout: bool = False, workers: int | None = None, names: list[str] | None = None) -> Path:
    if holdout and not config.HOLDOUT_OPEN:
        raise PermissionError("the holdout is sealed: run with VEYRA_HOLDOUT=open")
    names = list(HEADLINE) if holdout else (names or list(CONFIGS))
    tag = "holdout" if holdout else "dev"
    RESEARCH_DIR.mkdir(parents=True, exist_ok=True)
    # The Phase 4 strategies were frozen on the double-precision panel from 2004, before
    # decision 12: their panel keeps that history (from the first session with data, 4 years
    # before the 2005 dev start) and precision.
    p = panel.load(end=panel.DEV_END if holdout else panel.SEALED_END,
                   start=panel.panel_start(panel.DEV_START), precision="f64")  # fmt: skip
    path = RESEARCH_DIR / f"panel_{tag}.npz"
    panel.save(p, path)

    workers = workers or min(len(names), max(1, (os.cpu_count() or 4) // 4))
    # Each worker gets a few BLAS threads instead of all of them.
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
    os.environ.setdefault("OMP_NUM_THREADS", "4")
    os.environ.setdefault("MKL_NUM_THREADS", "4")
    log.info("backtest: %d configurations on %d workers (%s)", len(names), workers, tag)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(run_one, names, [str(path)] * len(names), [holdout] * len(names)))
    by = {r["name"]: r for r in results}

    # A 50/50 blend of the headline strategies, rebalanced daily.
    h = [by[n] for n in HEADLINE if n in by]
    if len(h) == len(HEADLINE):
        blend = bt.Result(
            dates=h[0]["dates"],
            net=np.mean([r["net"] for r in h], axis=0),
            gross=np.zeros(len(h[0]["net"])),
            cost=np.zeros(len(h[0]["net"])),
            borrow=np.zeros(len(h[0]["net"])),
            turnover=np.zeros(len(h[0]["net"])),
            long=np.zeros(len(h[0]["net"])),
            short=np.zeros(len(h[0]["net"])),
            n_long=np.zeros(len(h[0]["net"])),
            n_short=np.zeros(len(h[0]["net"])),
            suspect_pnl=np.zeros(len(h[0]["net"])),
        )
        by["blend"] = {
            "name": "blend",
            "label": "50/50 PCA + pairs",
            "stats_lag0": bt.stats(blend, h[0]["market"]),
            "yearly": bt.yearly(blend),
            "net": blend.net,
            "dates": blend.dates,
            "corr_headline": float(np.corrcoef(h[0]["net"], h[1]["net"])[0, 1]),
        }

    series = pl.DataFrame({"date": by[names[0]]["dates"]}).with_columns(
        [pl.Series(n, by[n]["net"]) for n in by]
    )
    if holdout:  # the look is logged before anything shows its result
        _log_holdout(by)
    series.write_parquet(RESEARCH_DIR / f"backtest_{tag}.parquet")
    out = config.REPORTS_DIR / f"backtest_{tag}.md"
    out.write_text(_markdown(by, names, holdout), encoding="utf-8")
    return out


def _log_holdout(by: dict) -> None:
    path = HOLDOUT_LOG
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "# Holdout runs\n\nEvery run of `veyra backtest --holdout`. More than one run "
            "with changed strategies means the holdout is no longer out of sample.\n\n"
            "| run (UTC) | commit | strategy | Sharpe | ann. return |\n|---|---|---|---|---|\n",
            encoding="utf-8",
        )
    now = datetime.now(UTC).strftime("%Y-%m-%d %H:%M")
    commit = ph.commit()
    lines = [
        f"| {now} | {commit} | {n} | {by[n]['stats_lag0']['sharpe']:.2f} | "
        f"{by[n]['stats_lag0']['ann_return']:.2%} |\n"
        for n in [*HEADLINE, "blend"]
        if n in by
    ]
    with path.open("a", encoding="utf-8") as f:
        f.writelines(lines)


# --------------------------------------------------------------------------- markdown


def _pct(x: float | None, d: int = 1) -> str:
    return "" if x is None or not np.isfinite(x) else f"{x * 100:.{d}f}%"


def _num(x: float | None, d: int = 2) -> str:
    return "" if x is None or not np.isfinite(x) else f"{x:.{d}f}"


def _table(head: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def _markdown(by: dict, names: list[str], holdout: bool) -> str:
    start, end = _period(holdout)
    first = by[names[0]]["stats_lag0"]
    title = "Holdout" if holdout else "Development"
    md = [
        f"# Phase 4 backtest: {title.lower()} period",
        "",
        f"Generated {datetime.now(UTC).strftime('%Y-%m-%d %H:%M')} UTC from commit "
        f"{ph.commit()}. Sessions {first['start']} to {first['end']}.",
        "",
    ]
    if not holdout:
        md += [
            f"Data after {panel.SEALED_END} was not loaded. The holdout ({panel.HOLDOUT_START} "
            "on) is run once, with the headline strategies fixed, by `veyra backtest --holdout`.",
            "",
        ]
    md += [
        f"**Setup.** Universe: the point-in-time top {config.UNIVERSE_SIZE} US common stocks, "
        "one line per company. Signals use data up to each close and trade **at that same close** "
        "(market-on-close orders computed just before the close; optimistic, see the "
        "next-close column). Costs: "
        f"{bt.COST_BPS:g} bps per side on traded value, plus {bt.BORROW_BPS:g} bps a year on "
        "the short book. Returns are on capital equal to gross exposure 1 (half long, half "
        "short when fully invested); no leverage, no cash interest.",
        "",
        "## Results",
        "",
    ]
    rows = []
    for n in [*names, "blend"]:
        if n not in by:
            continue
        s = by[n]["stats_lag0"]
        s1 = by[n].get("stats_lag1", {})
        rows.append(
            [
                f"`{n}`",
                by[n]["label"],
                _num(s["sharpe"]),
                _num(s1.get("sharpe")),
                _pct(s["ann_return"]),
                _pct(s["ann_vol"]),
                _pct(s["max_drawdown"]),
                _pct(s.get("gross_ann_return")) if n != "blend" else "",
                _pct(s.get("cost_ann") + s.get("borrow_ann")) if n != "blend" else "",
                _pct(s.get("turnover_daily"), 0) if n != "blend" else "",
                _num(s.get("names_long"), 0) if n != "blend" else "",
                _num(s.get("beta")),
            ]
        )
    md.append(
        _table(
            [
                "config",
                "strategy",
                "Sharpe",
                "Sharpe, next close",
                "net return",
                "vol",
                "max DD",
                "gross return",
                "costs",
                "daily turnover",
                "names long",
                "beta",
            ],
            rows,
        )
    )
    md += [
        "",
        "Annualized. *Gross return* is before costs and borrow; *costs* is both. *Daily "
        "turnover* is traded value over capital (100% = the whole book once). *Beta* is to "
        "the equal-weighted universe. *Sharpe, next close* trades the same signals one "
        "session later.",
        "",
    ]
    if "blend" in by:
        md += [
            f"Correlation of the two headline strategies: {by['blend']['corr_headline']:.2f}.",
            "",
        ]

    md += ["## Costs", ""]
    rows = []
    for n in names:
        sweep = by[n]["cost_sweep"]
        rows.append(
            [f"`{n}`"]
            + [f"{_num(sweep[c]['sharpe'])} ({_pct(sweep[c]['ann_return'])})" for c in COST_SWEEP]
        )
    md.append(_table(["config", *[f"{c:g} bps" for c in COST_SWEEP]], rows))
    md += ["", "Sharpe (net annual return) at each cost per side, borrow included.", ""]

    md += ["## By year", ""]
    show = [n for n in [*HEADLINE, "blend"] if n in by]
    years = sorted(by[show[0]]["yearly"])
    md.append(
        _table(
            ["year", *[f"`{n}`" for n in show]],
            [[str(y), *[_pct(by[n]["yearly"].get(y)) for n in show]] for y in years],
        )
    )
    md += ["", "Net return per calendar year.", ""]

    md += ["## Capacity and data checks", ""]
    rows = []
    for n in names:
        c = by[n].get("capacity", {})
        s = by[n]["stats_lag0"]
        rows.append(
            [
                f"`{n}`",
                _pct(c.get("median"), 2),
                _pct(c.get("p95"), 2),
                _pct(c.get("share_over_5pct"), 1),
                _pct(s.get("suspect_ann"), 2),
                _num(
                    by[n]["info"].get("mean_valid_names") or by[n]["info"].get("mean_pairs_formed"),
                    0,
                ),
            ]
        )
    md.append(
        _table(
            [
                "config",
                "median trade / volume",
                "95th pct",
                "trades > 5% of volume",
                "P&L from suspect bars",
                "names scored / pairs formed",
            ],
            rows,
        )
    )
    md += [
        "",
        f"Trades are sized for ${CAPACITY_AUM / 1e6:,.0f}M of capital and compared with that "
        "day's dollar volume. *P&L from suspect bars* is the annual return earned on "
        "`ret_suspect` bars (unexplained moves beyond 5x), which may be data errors.",
        "",
        "## Parameters",
        "",
    ]
    for n in names:
        md.append(f"- `{n}`: " + ", ".join(f"{k}={v}" for k, v in by[n]["params"].items()))
    md += [
        "",
        "## Caveats",
        "",
        "- Same-close execution assumes the signal can be computed and traded in the closing "
        "auction; the next-close Sharpe shows how much depends on that.",
        "- A stock that stops trading earns its delisting return on the next session (0 for a "
        "merger, an assumed loss for a performance delisting), and nothing after that.",
        "- Costs are a flat rate per side; spreads and impact are larger in small, volatile "
        "names and in crises. Borrow is a flat fee; hard-to-borrow names are not modelled.",
        "- Security identity and some bad-print repairs in the clean layer used hindsight "
        "(see the README); the universe and the signals do not.",
        "",
    ]
    return "\n".join(md)
