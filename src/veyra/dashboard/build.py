"""Build the dashboard snapshot: dataset coverage and the in-sample alpha library, as JSON.

Everything comes from what is already on disk: the clean layer (dates and identifiers only),
the trial registry's in-sample summary and daily P&L (``data/research/registry``), and the
alpha definitions. Nothing here reads holdout research results.

Coverage is cached per dataset against its files' sizes and modification times, so a refresh
only rescans what changed.
"""

from __future__ import annotations

import glob
import json
import logging
import math
import os
from datetime import UTC, date, datetime
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.dashboard import catalog

log = logging.getLogger(__name__)

OUT_DIR = config.DATA_DIR / "dashboard"
SNAPSHOT = OUT_DIR / "snapshot.json"
COVERAGE_CACHE = OUT_DIR / "coverage_cache.json"

# the exploration window (2012-2021), like ``veyra alpha eval``: this older alpha library is
# shown in-sample only. Confirmation (cf, 2022-2023) results are shown, for review, on the round-2
# tab (``veyra.dashboard.r2``), and only where a cf run already exists; the holdout (2024 on)
# stays sealed everywhere.
WINDOW = "ex"
# An alpha is "liked" at an in-sample gross Sharpe (unsmoothed, before costs) of at least this:
# costs are handled when alphas are combined, so single alphas are judged before them.
LIKED_MIN_SHARPE = 0.2


def windows() -> dict[str, list[str | None]]:
    """The research windows, shaded on the coverage timeline."""
    from veyra.research import panel

    return {
        "in_sample": [panel.IS_START.isoformat(), panel.IS_END.isoformat()],
        "holdout": [panel.HOLDOUT_START.isoformat(), None],
    }


# --------------------------------------------------------------------------- data coverage


def _files(ds: catalog.Dataset) -> list[Path]:
    out: list[Path] = []
    for pattern in ds.paths:
        out += [Path(p) for p in glob.glob(str(config.DATA_DIR / pattern))]
    return sorted(out)


def _signature(files: list[Path]) -> str:
    st = [f.stat() for f in files]
    return f"{len(st)}:{sum(s.st_size for s in st)}:{max((s.st_mtime_ns for s in st), default=0)}"


def _as_date(col: str, dtype: pl.DataType) -> pl.Expr:
    e = pl.col(col)
    if dtype == pl.Date:
        return e
    if isinstance(dtype, pl.Datetime):
        return e.dt.date()
    return e.cast(pl.Utf8).str.slice(0, 10).str.to_date(strict=False)


def measure(ds: catalog.Dataset, files: list[Path]) -> dict:
    """First and last date, rows, distinct ids and rows per year of one dataset."""
    frames = []
    for f in files:
        schema = pl.read_parquet_schema(f)
        if ds.date not in schema:
            continue
        cols = [_as_date(ds.date, schema[ds.date]).alias("d")]
        if ds.ids and ds.ids in schema:
            cols.append(pl.col(ds.ids).cast(pl.Utf8).alias("id"))
        else:
            cols.append(pl.lit(None, pl.Utf8).alias("id"))
        lf = pl.scan_parquet(f)
        if ds.where and ds.where in schema:
            lf = lf.filter(pl.col(ds.where))
        frames.append(lf.select(cols))
    if not frames:
        return {"rows": 0}
    # rows dated after today are typos or scheduled events (an earnings date next year)
    lf = pl.concat(frames, how="vertical_relaxed").filter(pl.col("d") <= date.today())
    head = lf.select(
        pl.col("d").min().alias("first"),
        pl.col("d").max().alias("last"),
        pl.len().alias("rows"),
        pl.col("id").n_unique().alias("ids"),
    ).collect()
    by_year = (
        lf.group_by(pl.col("d").dt.year().alias("year"))
        .agg(pl.len().alias("rows"), pl.col("id").n_unique().alias("ids"))
        .sort("year")
        .collect()
    )
    r = head.row(0, named=True)
    # where coverage really starts: the first year with at least 5% of the busiest year's rows
    # (a few late filings for old periods, or deep macro history, would mislead the eye)
    first_main = r["first"]
    if by_year.height:
        thr = 0.05 * by_year["rows"].max()
        y0 = by_year.filter(pl.col("rows") >= thr)["year"].min()
        if r["first"] and y0 > r["first"].year:
            first_main = date(int(y0), 1, 1)
    return {
        "first": r["first"].isoformat() if r["first"] else None,
        "first_main": first_main.isoformat() if first_main else None,
        "last": r["last"].isoformat() if r["last"] else None,
        "rows": int(r["rows"]),
        "ids": int(r["ids"]) if ds.ids else None,
        "by_year": [
            {"year": int(y), "rows": int(n), "ids": int(i) if ds.ids else None}
            for y, n, i in by_year.iter_rows()
        ],
    }


def data_snapshot() -> list[dict]:
    cache = json.loads(COVERAGE_CACHE.read_text()) if COVERAGE_CACHE.exists() else {}
    out = []
    for ds in catalog.DATASETS:
        files = _files(ds)
        entry = {
            "key": ds.key, "name": ds.name, "group": ds.group, "description": ds.description,
            "source": ds.source, "known": ds.known, "per_year": ds.per_year,
            "licence": ds.licence[1] if ds.licence else None,
            "licence_short": ds.licence[0] if ds.licence else None,
            "notes": list(ds.notes), "module": ds.module, "id_label": ds.id_label,
            "files": len(files), "bytes": sum(f.stat().st_size for f in files),
        }  # fmt: skip
        if not files:
            entry["coverage"] = None
            out.append(entry)
            continue
        sig = _signature(files)
        hit = cache.get(ds.key)
        if hit and hit.get("sig") == sig:
            cov = hit["coverage"]
        else:
            log.info("dashboard: measuring %s (%d files)", ds.key, len(files))
            try:
                cov = measure(ds, files)
            except Exception as e:  # noqa: BLE001 - one unreadable dataset must not stop the page
                log.warning("dashboard: %s failed: %r", ds.key, e)
                cov = {"error": repr(e)[:200]}
            else:  # a failure is not kept: measured again at the next build
                cache[ds.key] = {"sig": sig, "coverage": cov}
        entry["coverage"] = cov
        out.append(entry)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = COVERAGE_CACHE.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(cache))
    os.replace(tmp, COVERAGE_CACHE)
    return out


# --------------------------------------------------------------------------- alphas


def _num(x) -> float | None:
    if x is None:
        return None
    x = float(x)
    return None if math.isnan(x) or math.isinf(x) else x


def _sharpe(r: np.ndarray, ann: float) -> float | None:
    r = r[np.isfinite(r)]
    if r.size < 2 or r.std(ddof=1) == 0:
        return None
    return float(r.mean() / r.std(ddof=1) * np.sqrt(ann))


def _drawdown(cum: np.ndarray) -> float:
    return float((cum - np.maximum.accumulate(np.concatenate([[0.0], cum]))[1:]).min())


def _two_way(r: dict) -> dict | None:
    """The version beside the headline of a two-way evaluation (``evaluate.style_split``),
    or None for a one-way record (and for records written before two-way evaluation)."""
    head = r.get("headline_version")
    if head not in ("styled", "plain"):
        return None
    other = "plain" if head == "styled" else "styled"
    if r.get(f"{other}_sharpe_gross") is None:
        return None
    return {
        "style_thesis": bool(r.get("style_thesis")),
        "headline": head,
        "other_neutral": r.get(f"neutral_{other}"),
        "other_sharpe_gross": _num(r.get(f"{other}_sharpe_gross")),
        "other_sharpe_net": _num(r.get(f"{other}_sharpe_net")),
        "other_ic_t": _num(r.get(f"{other}_ic_t_nw")),
        "pnl_corr": _num(r.get("styled_plain_corr")),
    }


def alphas_snapshot() -> dict:
    import veyra.research.alphas  # noqa: F401 - registers the library
    from veyra.research import backtest, evaluate, stats
    from veyra.research.alphas.base import REGISTRY

    summ = evaluate.summary(WINDOW)
    if summ.is_empty():
        return {"alphas": [], "trials": 0, "trials_prior_u1000_is": evaluate.PRIOR_U1000_IS_TRIALS,
                "corr": {"names": [], "matrix": []}}  # fmt: skip
    summ = summ.filter(pl.col("alpha").is_in(list(REGISTRY)))
    ann = float(evaluate.ANN)

    tr = evaluate.trials(WINDOW)
    n_trials = tr.height
    sr_var = float(np.nanvar((tr["sharpe_net"] / np.sqrt(ann)).to_numpy())) if n_trials > 1 else 0
    # borrow charged on the short half of a gross-1 book, per session
    borrow = 0.5 * backtest.BORROW_BPS / 1e4 / ann

    alphas, nets = [], {}
    head = pl.col("sharpe_gross_best") if "sharpe_gross_best" in summ.columns else pl.lit(None)
    order = pl.coalesce(head, pl.col("sharpe_gross_h0"))
    for r in summ.sort(order, descending=True, nulls_last=True).iter_rows(named=True):
        name = r["alpha"]
        a = REGISTRY[name]
        path = evaluate.REGISTRY_DIR / "pnl" / WINDOW / f"{name}.parquet"
        if not path.exists():
            continue
        pnl = pl.read_parquet(path).select("date", "net_best", "gross_best").sort("date")
        net = pnl["net_best"].fill_null(0.0).to_numpy()
        gross = pnl["gross_best"].fill_null(0.0).to_numpy()
        nets[name] = pnl.select("date", pl.col("net_best").alias(name))
        trade_cost = gross - net - borrow  # at 5 bps a side
        cum_net, cum_gross = np.cumsum(net), np.cumsum(gross)
        turnover = _num(r["turnover"])
        ic_ir = _num(r["ic_ir_ann"])
        exposures = {
            c.removeprefix("corr_"): _num(r[c]) for c in summ.columns if c.startswith("corr_")
        }
        by_year = json.loads(r["by_year"]) if r["by_year"] else []
        alphas.append({
            "name": name,
            "family": a.family,
            "idea": a.idea,
            "description": a.description,
            "horizon": a.horizon,
            "neutral": r["neutral"],
            "halflife": _num(r["halflife"]),
            "liked": (_num(r["sharpe_gross_h0"]) or -9) >= LIKED_MIN_SHARPE,
            # the gross headline: best-gross half-life (null for records before 2026-12-17)
            "sharpe_gross_best": _num(r.get("sharpe_gross_best")),
            "gross_headline": _num(r.get("sharpe_gross_best")) if r.get("sharpe_gross_best")
            is not None else _num(r["sharpe_gross_h0"]),
            "halflife_gross": _num(r.get("halflife_gross")),
            "mr_resid_sharpe": _num(r.get("mr_resid_sharpe")),
            "sharpe_net": _num(r["sharpe_net"]),
            "sharpe_gross": _num(r["sharpe_gross"]),
            "sharpe_gross_h0": _num(r["sharpe_gross_h0"]),
            "sharpe_model": _num(r["sharpe_net_model"]),
            "sharpe_lag1": _num(r["sharpe_net_lag1"]),
            "sharpe_resid": _num(r["sharpe_resid_net"]),
            "style_r2": _num(r["style_r2"]),
            "ann_ret_net": _num(r["ann_ret_net"]),
            "turnover": turnover,
            "holding_days": 2 / turnover if turnover else None,
            "ic_mean": _num(r["ic_mean"]),
            "ic_t": _num(r["ic_t_nw"]),
            "ic_ir": ic_ir,
            "ic_pos_years": _num(r["ic_pos_years"]),
            "ir_per_sqrt_tvr": ic_ir / math.sqrt(turnover) if ic_ir and turnover else None,
            "max_dd": _drawdown(cum_net),
            "dsr": _num(stats.deflated_sharpe(net, n_trials, sr_var)) if n_trials else None,
            "costs": {
                "0 bps": _sharpe(gross - borrow, ann),
                "5 bps": _sharpe(net, ann),
                "10 bps": _sharpe(net - trade_cost, ann),
                "cost model": _num(r["sharpe_net_model"]),
            },
            "by_year": [
                {"year": y["year"], "sharpe": _num(y.get("sharpe_net")), "ic": _num(y.get("ic"))}
                for y in by_year
            ],
            "exposures": exposures,
            "two_way": _two_way(r),
            "pnl": {
                "dates": [d.isoformat() for d in pnl["date"].to_list()],
                "net": np.round(cum_net, 5).tolist(),
                "gross": np.round(cum_gross, 5).tolist(),
            },
        })  # fmt: skip

    from veyra.research import panel

    is_start, is_end = (d.isoformat() for d in panel.WINDOWS[WINDOW])
    corr = {"names": [], "matrix": []}
    if nets:
        names = list(nets)
        m = nets[names[0]]
        for n in names[1:]:
            m = m.join(nets[n], on="date", how="full", coalesce=True)
        M = m.sort("date").select(names).fill_null(0.0).to_numpy()
        C = np.corrcoef(M, rowvar=False)
        corr = {"names": names, "matrix": np.round(np.nan_to_num(C), 3).tolist()}

    return {
        "alphas": alphas,
        "trials": n_trials,
        # for information, not in ``trials``: the top-1000 research's in-sample trials
        "trials_prior_u1000_is": evaluate.PRIOR_U1000_IS_TRIALS,
        "liked_min_sharpe": LIKED_MIN_SHARPE,
        "dsr_bar": 0.95,
        "corr": corr,
        "window": {"name": WINDOW, "start": is_start, "end": is_end},
        "settings": {"cost_bps": evaluate.COST_BPS, "borrow_bps": backtest.BORROW_BPS},
    }


# --------------------------------------------------------------------------- snapshot


def build() -> dict:
    """Rebuild the snapshot and write it to ``SNAPSHOT``."""
    snap = {
        "built": datetime.now(UTC).isoformat(timespec="seconds"),
        "windows": windows(),
        "groups": list(catalog.GROUPS),
        "datasets": data_snapshot(),
        "research": alphas_snapshot(),
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = SNAPSHOT.with_suffix(".tmp")
    tmp.write_text(json.dumps(snap, separators=(",", ":")))
    tmp.replace(SNAPSHOT)
    return snap


def load(rebuild: bool = False) -> dict:
    if rebuild or not SNAPSHOT.exists():
        return build()
    return json.loads(SNAPSHOT.read_text())
