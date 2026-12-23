"""The trades of older rules on 2012-2017, one by one, to see where they earn and where costs eat them.

``python -m veyra.research.intraday.r6_store build f27_jumps`` prices the module's variants that did
something on 2012-2017 (``PICKS``: at least 300 trades, |t| of 2.5) and adds to every trade what was
known when it was decided and how it went on: ``data/research/intraday/r6/trades/<id>.parquet``.
``... list [text]`` lists them, ``... show <id> --by hour,rank --where "rank<500 and vix>20"`` cuts one.

2018-2021 stays out: a cut chosen here can still be judged there. Every ``show`` is logged
(``looks.jsonl``), so the number of cuts tried is known.

Columns, all known at the decision minute ``t``: ``hour`` (half hour), ``rank``, ``price``, ``adv``, ``sigma``
(daily), ``gap`` (overnight return over sigma), ``move`` (since the open, over sigma), ``mkt`` (SPY since the open,
over its sigma), ``rvol`` (volume since the open over normal), ``news`` (stories and 8-Ks since the previous
close), ``retail`` (share of volume so far; NaN where marks can't be trusted), ``vix``, ``weekday``.
Results in bp: ``gross`` and ``cost`` as tested, ``half`` (half-spread at entry), and the hedged path after the
entry on 5-minute prices, no costs: ``p5``, ``p15``, ``p30``, ``p60``, ``p120``, ``pc`` (last bucket).
"""

from __future__ import annotations

import argparse
import gc
import importlib
import json
import logging
import pkgutil
import re
import time

import numpy as np
import polars as pl

from veyra.research.intraday import r3, r3_run, r5_run
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)
ROOT = R.ROOT.parent / "r6"
PICKS = ROOT / "picks.parquet"
TRADES = ROOT / "trades"
YEARS = r5_run.EARLY
MOST = 300_000  # trades kept of one variant; whole sessions are drawn
PATH = {"p5": 5, "p15": 15, "p30": 30, "p60": 60, "p120": 120, "pc": 390}


def key(thesis: str, variant: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", f"{thesis} {variant}").strip("_")[:90]


def modules(family: str) -> list[str]:
    from veyra.research.intraday import rules

    pre = f"f{int(family[1:]):02d}_"
    return [m.name for m in pkgutil.iter_modules(rules.__path__) if m.name.startswith(pre)]


def _sums(D) -> dict:
    """Running sums over the session, made once a year: dollars, normal dollars, shares, retail shares."""
    if "_r6" not in D.__dict__:
        f = lambda x: np.cumsum(np.nan_to_num(np.asarray(x, np.float32)), axis=1)  # noqa: E731
        v = np.asarray(D.b.volume, np.float32)
        out = {"dv": f(v * np.asarray(D.px, np.float32)), "nv": f(D.dv20), "vol": f(v)}
        if D.flow:
            out["ret"] = f(np.asarray(D.flow["rbuy"]) + np.asarray(D.flow["rsell"]))
        D.__dict__["_r6"] = out
    return D.__dict__["_r6"]


def _context(D, x: pl.DataFrame) -> pl.DataFrame:
    """``x`` (trades of the year of ``D``) with what was known at ``t`` and the path afterwards."""
    day = {d: i for i, d in enumerate(D.dates.astype("datetime64[D]").tolist())}
    col = {s: i for i, s in enumerate(D.ids)}
    x = x.with_columns(
        pl.col("session").replace_strict(day, default=None, return_dtype=pl.Int64).alias("_d"),
        pl.col("security_id").replace_strict(col, default=None, return_dtype=pl.Int64).alias("_j"),
    ).filter(pl.col("_d").is_not_null() & pl.col("_j").is_not_null())
    if not x.height:
        return x
    d, j, t = (x[c].to_numpy() for c in ("_d", "_j", "t"))
    k = np.clip(t, 0, 390) // 5
    spy = col[D.etfs("SPY")[0]] if isinstance(D.etfs("SPY")[0], str) else int(D.etfs("SPY")[0])
    px, z = np.asarray(D.px), _sums(D)
    o = np.asarray(D.at_open["open"], np.float64)
    sig = np.asarray(D.pre["sigma"], np.float64)
    last = np.where(k > 0, px[d, np.maximum(k - 1, 0), j], np.nan)
    mk = np.where(k > 0, px[d, np.maximum(k - 1, 0), spy], np.nan)
    out = {}
    with np.errstate(all="ignore"):
        seen = (t > 0) & (np.asarray(D.at_open["open_t"])[d, j] <= t)
        out["gap"] = np.where(seen, o[d, j] / D.pre["pc"][d, j] - 1, np.nan) / sig[d, j]
        out["move"] = np.where(seen, last / o[d, j] - 1, np.nan) / sig[d, j]
        out["mkt"] = (mk / o[d, spy] - 1) / sig[d, spy]
        i = np.maximum(k - 1, 0)
        out["rvol"] = np.where(k > 0, z["dv"][d, i, j] / z["nv"][d, i, j], np.nan)
        if "ret" in z:
            ok = (k > 0) & D.retail_ok[d, j]
            out["retail"] = np.where(ok, z["ret"][d, i, j] / z["vol"][d, i, j], np.nan)
    out["price"] = D.pre["pc"][d, j]
    out["news"] = D.news_count(d, j, np.full(d.size, -930), t)
    out["vix"] = np.asarray(D.vix)[d]
    # the path from the 5-minute mark after the entry
    e = np.minimum(-(-np.maximum(x["e_t"].to_numpy(), 1) // 5), 78).astype(int)
    h = np.array([col.get(s, -1) if s else -1 for s in _hedge_ids(D, x)])
    side, beta = x["side"].to_numpy().astype(float), x["beta"].fill_null(1.0).to_numpy()
    p0, h0 = px[d, e - 1, j], np.where(h >= 0, px[d, e - 1, h], np.nan)
    with np.errstate(all="ignore"):
        for name, m in PATH.items():
            q = np.minimum(e - 1 + m // 5, 77)
            hr = np.where(h >= 0, px[d, q, h] / h0 - 1, 0.0)
            out[name] = side * (px[d, q, j] / p0 - 1 - beta * hr) * 1e4
    return x.with_columns(
        *[pl.Series(n, np.asarray(v, np.float32), nan_to_null=False) for n, v in out.items()],
        (pl.col("t").clip(0, 389) // 30 / 2 + 9.5).cast(pl.Float32).alias("hour"),
        pl.col("session").dt.weekday().alias("weekday"),
    ).drop("_d", "_j")


def _hedge_ids(D, x: pl.DataFrame) -> list:
    m = {name: v[0] for name, v in r3._etf_ids(D.year).items()}
    return [m.get(h) for h in x["hedge"].to_list()]


KEEP = ["security_id", "session", "x_session", "t", "e_t", "x_t", "side", "hedge", "beta", "weight", "frac",
        "rank", "adv", "sigma", "gap", "move", "mkt", "rvol", "retail", "price", "news", "vix", "hour",
        "weekday", "p5", "p15", "p30", "p60", "p120", "pc"]  # fmt: skip


def build(names: list[str]) -> None:
    """Several modules in one go: a year is loaded once for all of them. One that fails is left out."""
    p = pl.read_parquet(PICKS)
    want = set(zip(p["thesis"], p["variant"], strict=True))
    use = {}
    for m in names:
        mod = importlib.import_module(f"veyra.research.intraday.rules.{m}")
        v = [v for v in mod.VARIANTS if (v.thesis, v.name) in want
             and not (TRADES / f"{key(v.thesis, v.name)}.parquet").exists()]  # fmt: skip
        if v:
            use[m] = v
    TRADES.mkdir(parents=True, exist_ok=True)
    parts = {m: {key(v.thesis, v.name): [] for v in vs} for m, vs in use.items()}
    for y in YEARS if use else ():
        D = RD.load(y)
        for m in list(use):
            try:
                _year(D, use[m], parts[m])
            except Exception:
                log.exception("%s left out", m)
                del use[m], parts[m]
        del D
        gc.collect()
    for m, vs in parts.items():
        for k, v in vs.items():
            if v:
                pl.concat(v, how="vertical_relaxed").write_parquet(TRADES / f"{k}.parquet")
        print(f"{m}: {len(vs)} variants", flush=True)


def _year(D, use: list, parts: dict) -> None:
    rng = np.random.default_rng(6)
    sig: dict = {}
    for v in use:
        k = r3_run._key(v.fn)
        if k not in sig:
            sig[k] = v.fn(D)
            if v.spec.entry in ("loo", "loc"):
                sig[k] = r3_run._resting(sig[k], v.spec.entry, D.year)
        x = sig[k]
        if x.height > MOST / len(YEARS):
            s = x["session"].unique().sort().to_numpy()
            s = rng.choice(s, max(int(s.size * MOST / len(YEARS) / x.height), 5), replace=False)
            x = x.filter(pl.col("session").is_in(s.tolist()))
        r = r3.run(x, v.spec, "ex", key(v.thesis, v.name)).trades
        if r.height:
            r = _context(D, r)
            r = r.select(*KEEP, (pl.col("gross") * 1e4).cast(pl.Float32),
                         (pl.col("cost") * 1e4).cast(pl.Float32),
                         (pl.col("cost_impact") * 1e4).cast(pl.Float32).alias("impact"))  # fmt: skip
            parts[key(v.thesis, v.name)].append(r)


def load(name: str) -> pl.DataFrame:
    return pl.read_parquet(TRADES / f"{name}.parquet")


BINS = {"rank": [200, 500, 1000, 1500], "gap": [-2, -0.5, 0.5, 2], "move": [-2, -1, 0, 1, 2],
        "mkt": [-1, -0.3, 0.3, 1], "rvol": [0.7, 1, 1.5, 3], "retail": [0.03, 0.06, 0.12, 0.2],
        "price": [10, 20, 50, 100], "news": [1, 3], "vix": [13, 16, 20, 28],
        "sigma": [0.01, 0.015, 0.02, 0.03, 0.045], "cost": [3, 5, 8, 12, 20]}  # fmt: skip


def cut(x: pl.DataFrame, by: list[str] | None = None, value: str = "gross") -> pl.DataFrame:
    """Trades, mean of ``value``, its t clustered by session, cost and sessions, by the bins of ``by``."""
    cols = []
    for b in by or []:
        if b == "year":
            cols.append(pl.col("session").dt.year().alias(b))
        elif b in BINS:
            cols.append(
                pl.col(b).cast(pl.Float64).fill_nan(None).cut(BINS[b]).cast(pl.String).alias(b)
            )
        else:
            cols.append(pl.col(b))
    w = pl.col("weight") * pl.col("frac")
    x = x.with_columns(cols).with_columns(w.alias("_w"), pl.col(value).cast(pl.Float64).alias("_v"))
    x = x.filter(pl.col("_v").is_finite())
    g = by or [pl.lit("all").alias("all")]
    names = by or ["all"]
    x = x.with_columns(g) if not by else x
    m = (pl.col("_w") * pl.col("_v")).sum().over(names) / pl.col("_w").sum().over(names)
    x = x.with_columns(m.alias("_m"))
    s = x.group_by(*names, "session").agg(
        u=(pl.col("_w") * (pl.col("_v") - pl.col("_m"))).sum(), n=pl.len(), w=pl.col("_w").sum(),
        c=(pl.col("_w") * pl.col("cost")).sum(), m=pl.col("_m").first(),
    )  # fmt: skip
    return (
        s.group_by(names).agg(
            n=pl.col("n").sum(), days=pl.len(), mean=pl.col("m").first().round(1),
            t=(pl.col("m").first() * pl.col("w").sum() / (pl.col("u") ** 2).sum().sqrt()).round(1),
            cost=(pl.col("c").sum() / pl.col("w").sum()).round(1),
        ).sort(names)
    )  # fmt: skip


def show(name: str, by: list[str], where: str | None, value: str) -> pl.DataFrame:
    x = load(name)
    if where:
        x = pl.SQLContext(x=x).execute(f"select * from x where {where}", eager=True)
    out = cut(x, by, value)
    ROOT.mkdir(parents=True, exist_ok=True)
    row = {
        "id": name,
        "by": by,
        "where": where,
        "value": value,
        "at": time.strftime("%Y-%m-%d %H:%M"),
    }
    with (ROOT / "looks.jsonl").open("a", encoding="utf-8") as h:
        h.write(json.dumps(row) + "\n")
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    sub = p.add_subparsers(dest="what", required=True)
    b = sub.add_parser("build")
    b.add_argument("modules", nargs="+")
    ls = sub.add_parser("list")
    ls.add_argument("text", nargs="?", default="")
    s = sub.add_parser("show")
    s.add_argument("id")
    s.add_argument("--by", default="")
    s.add_argument("--where")
    s.add_argument(
        "--value", default="gross", help="gross, or a step of the path: " + ", ".join(PATH)
    )
    a = p.parse_args()
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    pl.Config.set_tbl_rows(400).set_tbl_cols(20).set_fmt_str_lengths(90).set_tbl_width_chars(220)
    pl.Config.set_tbl_formatting("ASCII_MARKDOWN").set_tbl_hide_dataframe_shape(True)
    if a.what == "build":
        build(a.modules)
    elif a.what == "list":
        have = {f.stem for f in TRADES.glob("*.parquet")}
        t = pl.read_parquet(PICKS).with_columns(
            pl.struct("thesis", "variant").map_elements(
                lambda r: key(r["thesis"], r["variant"]), return_dtype=pl.String).alias("id")
        ).filter(pl.col("id").is_in(list(have)))  # fmt: skip
        t = t.filter(pl.concat_str("family", "id", separator=" ").str.contains(f"(?i){a.text}"))
        print(
            t.select("family", "id", "entry", "exit", "days", "n", "gross", "t", "cost", "years_up")
        )
    else:
        print(show(a.id, [b for b in a.by.split(",") if b], a.where, a.value))


if __name__ == "__main__":
    main()
