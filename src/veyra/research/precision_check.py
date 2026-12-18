"""Check of decision 12's rebuild (2008 panel start, single precision) on existing alphas.

Re-runs a fixed list of alphas (``ALPHAS``: round-2 alphas from px_short, px_stat_arb,
px_momentum and px_risk, and three classic library alphas) on window ``ex`` as a dry run:
nothing is recorded in the trial registry and no score is stored. Each run's headline numbers
go to ``precision_check/<precision>.json`` under the universe's research directory, and the
table compares them with the stored ``ex`` results (``evaluate.load``, from the 2004
double-precision panel):

- ``stored``: the registry's latest ``ex`` evaluation (none for the classic alphas, which were
  never run on ``ex``);
- ``f64``: this code on the double-precision panel from 2008 (``--precision f64``, its own
  panel cache file). ``f64 - stored`` is the effect of the 2008 start (another universe of
  columns and less warm-up in the first years) and of the other fixes since the stored run;
- ``f32``: the default single-precision panel from 2008. ``f32 - f64`` is the effect of single
  precision alone; decision 12 asks for Sharpes within about 0.01.

Run after the rebuild, one precision per process (each loads its own panel):

    uv run --no-sync python -m veyra.research.precision_check --precision f32
    uv run --no-sync python -m veyra.research.precision_check --precision f64
    uv run --no-sync python -m veyra.research.precision_check --table

``--trace-memory`` also reports each alpha's peak of numpy allocations (tracemalloc; slower).
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import os
import time
import tracemalloc
from pathlib import Path

import numpy as np

from veyra.research import panel

log = logging.getLogger(__name__)

WINDOW = "ex"
ALPHAS = (
    # px_short
    "r2_ps3_rev_open_to_open",
    "r2_ps6_rev_ex_jump",
    # px_stat_arb
    "r2_pa1_etf_resid_s",
    "r2_pa1_pca_s_ctrl",
    "r2_pa3_voltime_resid_s",
    # px_momentum
    "r2_pm1_resid_mom_beta",
    "r2_pm2_resid_mom_pca",
    # px_risk
    "r2_pr2_lowrisk_short_leg_kink",
    "r2_pr3_ivol_term_structure",
    "r2_pr3_ivol_term_structure__har",
    "r2_pr2_lowrisk_short_leg_kink__max",
    "r2_pr17_predicted_jump_premium",
    "r2_pr17_predicted_jump_premium__annual",
    # the other finished round-2 theses (added 2026-12-17, after the px_risk float32 fix)
    "r2_ps11_voltime_rev",
    "r2_ps11_voltime_rev__1530",
    "r2_pm10_jump_mom",
    "r2_lc59_flow_twin_rev__w1",
    # classic library alphas (never evaluated on ex: f64 against f32 only)
    "rev_5d",
    "mom_12_1",
    "rev_resid_5d",
)
METRICS = ("sharpe_gross_h0", "sharpe_gross_best", "ic_mean", "other_sharpe_gross_best")
TOLERANCE = 0.01  # Sharpe difference decision 12 accepts between f32 and f64


def out_dir() -> Path:
    return panel.research_dir() / "precision_check"


def _numbers(summary: dict, headline: str) -> dict:
    """The compared metrics of a summary row (stored or fresh)."""
    other = "plain" if headline == "styled" else "styled"
    out = {m: summary.get(m) for m in METRICS[:3]}
    out["other_sharpe_gross_best"] = summary.get(f"{other}_sharpe_gross_best")
    return {k: (float(v) if v is not None else math.nan) for k, v in out.items()}


def stored(name: str) -> dict | None:
    """The compared metrics of the latest recorded ``ex`` evaluation, None if there is none."""
    from veyra.research import evaluate

    try:
        s = evaluate.load(name, WINDOW, all_panels=True)  # the 2004-panel result it compares to
    except KeyError:
        return None
    head = s.summary.get("headline_version") or evaluate.version(s.summary["neutral"])
    return _numbers(s.summary, head)


def run(names: tuple[str, ...] = ALPHAS, precision: str = "f32", trace: bool = False) -> dict:
    """Evaluate ``names`` on ``ex`` (two-way where the library does) on the cached panel of
    ``precision`` without recording; write and return {alpha: metrics}."""
    from veyra.research import costs, evaluate, fund, library, slots
    from veyra.research.alphas import Ctx, get

    os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
    slots.acquire_slot()  # one panel-holding process per evaluation slot, as the library
    p = panel.cached(precision=precision)
    fund.build(p)
    ctx = Ctx(p, start_row=max(p.index(panel.IS_START) - library.WARMUP, 0), persist=True)
    model: dict = {}

    def part(k):
        if not model:
            model.update(costs.model(p))
        return model[k]

    cm = {k: ctx.get(f"cost_{k}", lambda k=k: part(k)) for k in ("spread", "impact")}
    neutrals = set()
    for n in names:
        a = get(n)
        pair = evaluate.neutral_pair(a)
        neutrals |= set(pair if evaluate.two_way_default(a) else pair[:1])
    evaluate.warm(ctx, (WINDOW,), tuple(sorted(neutrals)))
    if trace:
        tracemalloc.start(1)
    results: dict = {}
    keep = ctx.cached_keys()
    for n in names:
        a = get(n)
        if trace:
            tracemalloc.reset_peak()
        t0 = time.time()
        try:
            raw = a.fn(p, ctx)
            t = evaluate.transformed(raw, ctx, a.transform)
            ev = evaluate.evaluate(a, p, ctx, WINDOW, cost_model=cm, raw=raw, t=t)
            summ = dict(ev.summary)
            summ.update(evaluate.two_way_columns(ev))
            r = _numbers(summ, evaluate.version(ev.alpha.neutral))
            r["seconds"] = round(time.time() - t0, 1)
            r["score_dtype"] = str(np.asarray(raw).dtype)
            if trace:
                r["peak_gb"] = round(tracemalloc.get_traced_memory()[1] / 1e9, 2)
            del raw, t, ev
        except Exception as e:  # noqa: BLE001 - one alpha must not stop the check
            log.exception("%s failed", n)
            r = {"error": f"{type(e).__name__}: {e}"}
        results[n] = r
        print(f"{n}: {r}", flush=True)
        ctx.evict(keep)
    d = out_dir()
    d.mkdir(parents=True, exist_ok=True)
    meta = {"precision": precision, "panel": panel.cache_path(precision=precision).name,
            "first": str(p.dates[0]), "T": p.T, "N": p.N}  # fmt: skip
    (d / f"{precision}.json").write_text(json.dumps({"meta": meta, "alphas": results}, indent=1))
    return results


def _load(precision: str) -> dict:
    path = out_dir() / f"{precision}.json"
    return json.loads(path.read_text())["alphas"] if path.exists() else {}


def table(names: tuple[str, ...] = ALPHAS) -> str:
    """Stored, f64 and f32 numbers side by side, with the start effect (f64 - stored) and the
    precision effect (f32 - f64); ``!`` marks a Sharpe moved by more than ``TOLERANCE`` by
    single precision."""
    f64, f32 = _load("f64"), _load("f32")
    head = (f"{'alpha':34s} {'metric':24s} {'stored':>8s} {'f64':>8s} {'f32':>8s} "
            f"{'f64-st':>8s} {'f32-f64':>8s}")  # fmt: skip
    lines = [head, "-" * len(head)]

    def fmt(x):
        return f"{x:8.3f}" if x is not None and np.isfinite(x) else f"{'-':>8s}"

    for n in names:
        st = stored(n) or {}
        a, b = f64.get(n, {}), f32.get(n, {})
        for m in METRICS:
            s, x, y = st.get(m), a.get(m), b.get(m)
            d1 = x - s if x is not None and s is not None else None
            d2 = y - x if x is not None and y is not None else None
            flag = (" !" if m != "ic_mean" and d2 is not None and np.isfinite(d2)
                    and abs(d2) > TOLERANCE else "")  # fmt: skip
            if m == "ic_mean":  # IC in basis points of correlation
                s, x, y, d1, d2 = (v * 1e4 if v is not None else None for v in (s, x, y, d1, d2))
                m = "ic_mean (x1e4)"
            lines.append(
                f"{n[:34]:34s} {m:24s} {fmt(s)} {fmt(x)} {fmt(y)} {fmt(d1)} {fmt(d2)}{flag}"
            )
        for tag, r in (("f64", a), ("f32", b)):
            if "error" in r:
                lines.append(f"{'':34s} {tag} error: {r['error']}")
        mem = [f"{tag} {r['peak_gb']} GB" for tag, r in (("f64", a), ("f32", b)) if "peak_gb" in r]
        if mem:
            lines.append(f"{'':34s} peak numpy memory: {', '.join(mem)}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--precision", choices=("f32", "f64"), default=None,
                    help="evaluate on this panel (omit with --table)")  # fmt: skip
    ap.add_argument("--names", default="", help="comma-separated alphas (default: ALPHAS)")
    ap.add_argument("--table", action="store_true", help="only print the comparison table")
    ap.add_argument("--trace-memory", action="store_true", help="peak numpy memory per alpha")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
    names = tuple(n for n in args.names.split(",") if n) or ALPHAS
    if not args.table:
        if args.precision is None:
            ap.error("give --precision f32 or f64 (or --table)")
        run(names, args.precision, args.trace_memory)
    print(table(names))


if __name__ == "__main__":
    main()
