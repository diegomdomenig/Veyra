"""News, earnings and EDGAR finalists (``reports/intraday/finalists.md``) behind one window
argument, for the one frozen pseudo-holdout run (``veyra.research.ph``).

Each book is the in-sample scratch driver archived in ``research/drivers/`` turned into a
function: ``window="is"`` (default) reproduces the in-sample number from the in-sample caches;
``window="ph"`` (with ``allow_ph=True``) builds or reads its inputs under the PH cache root
(``ph.cache_root``) and evaluates sessions 2020-01-02 .. 2021-12-31 only. Every threshold,
regex, question set and cost model is a code constant frozen in-sample; nothing is estimated on
2020-21.

- ``n10``: convertible issuance, short MOO -> MOC on day 0 (``r2_edgar`` I14), with the
  size >= 3% no-buyback variant and the killed reversal (MOC d -> MOC d+5).
"""

from __future__ import annotations

import logging
import re
import subprocess
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ph
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import r2_edgar as X

log = logging.getLogger(__name__)

PH_WARMUP = date(2019, 12, 1)  # PH event tables start here: look-back for 5-day dedups


# --------------------------------------------------------------------------- helpers


def stats(res: E.Result) -> dict:
    """Headline fields of a result: trades, per day, gross / net bp per trade, day-clustered
    t of gross."""
    s = res.summary
    return {"n": s["n_trades"], "per_day": s["trades_per_day"], "gross_bps": s["gross_bps"],
            "t": s["t_gross"], "cost_bps": s["cost_bps"], "net_bps": s["net_bps"],
            "hit": s["hit_rate"]}  # fmt: skip


def year_stats(res: E.Result) -> dict[int, dict]:
    """Per calendar year: trades, gross and net bp per trade, and the t of gross computed as
    in ``events.summarise`` (per-session mean gross over sessions with trades)."""
    t = res.trades
    out: dict[int, dict] = {}
    if t.is_empty():
        return out
    t = t.with_columns(pl.col("session").dt.year().alias("_y"))
    for (y,), g in t.group_by(["_y"], maintain_order=True):
        gm = g.group_by("session").agg(pl.col("gross").mean())["gross"].to_numpy()
        tt = float(gm.mean() / (gm.std(ddof=1) / np.sqrt(gm.size))) if gm.size > 2 else float("nan")
        out[int(y)] = {"n": g.height, "gross_bps": float(g["gross"].mean() * 1e4),
                       "net_bps": float(g["net"].mean() * 1e4), "t": tt}  # fmt: skip
    return dict(sorted(out.items()))


def save_code_diff(book: str) -> str:
    """Write ``git diff HEAD -- src`` plus every untracked file under ``src`` to
    ``reports/pseudo_holdout/code/<book>.diff`` (the code of a PH run, before it is
    committed); returns ``ph.commit()``."""

    def git(*a: str) -> str:
        return subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", cwd=config.PROJECT_ROOT).stdout  # fmt: skip

    parts = [git("diff", "HEAD", "--", "src")]
    for f in git("ls-files", "--others", "--exclude-standard", "--", "src").splitlines():
        p = config.PROJECT_ROOT / f
        if p.is_file():
            parts.append(f"\n=== untracked: {f}\n{p.read_text(encoding='utf-8', errors='replace')}")
    out = ph.reports_dir() / "code" / f"{book}.diff"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# code of the PH run '{book}', commit {ph.commit()}\n" + "".join(parts),
                   encoding="utf-8")  # fmt: skip
    return ph.commit()


# --------------------------------------------------------------------------- N10


N10_BOOK = "N10 convertible day-0 short"
N10_FROZEN = {
    "sources": "424B covers typed convertible (r2_edgar._RX, offering_type) + overnight and "
               "in-session 8-Ks typed 'convertible' by Jev (typed_prefilter, TYPED_QUESTIONS)",
    "jev_model": "typesafe/jev-1.14", "dedup_days": 5, "size_min": 0.03,
    "buyback_rx": r"(?i)repurchas|buy\s?back", "cover_chars": 8000, "side": -1,
    "entry": "MOO d", "exit": "MOC d (reversal: MOC d -> MOC d+5)", "auction_bps": 1.0,
    "hedge": "SPY at the same auctions", "one_per_company": True,
}  # fmt: skip
N10_VARIANTS = (
    ("all convertibles", "short MOO->MOC", 0, "open"),  # headline
    ("all convertibles", "reversal buy MOC d -> MOC d+5", 5, "close"),
    ("size>=3% no buyback", "short MOO->MOC", 0, "open"),
    ("size>=3% no buyback", "reversal buy MOC d -> MOC d+5", 5, "close"),
)


def _ciks() -> pl.DataFrame:
    from veyra.sec import r2_overnight as R

    return R.targets().select("accn", "cik").unique("accn").vstack(
        pl.read_parquet(config.DATA_DIR / "research" / "news_jev" / "eightk_targets.parquet")
        .select("accn", "cik").unique("accn")).unique("accn")  # fmt: skip


def n10_inputs(window: str = "is", cx: X.Ctx | None = None, build: bool = False) -> dict:
    """The N10 inputs of a window. In-sample: the round-2 caches (``r2_edgar.OUT``). PH (under
    ``ph.cache_root(OUT, "ph")``, filings from ``PH_WARMUP``, never one filed in 2022): the
    424B offering events, and the typed-unit tables (overnight members of the PH dataset and
    in-session 8-Ks, through the same ``typed_prefilter`` calls as in-sample). ``build``
    (PH only) writes missing tables."""
    if window == "is":
        out = X.OUT
        return {"offer": pl.read_parquet(out / "offer_events.parquet"),
                "ins": pl.read_parquet(out / "typed_units_insession.parquet"),
                "on": pl.read_parquet(out / "typed_units_overnight.parquet")}  # fmt: skip
    from veyra.sec import eightk as EK

    root = ph.cache_root(X.OUT, window)
    root.mkdir(parents=True, exist_ok=True)
    f_off, f_ins, f_on = (root / f for f in ("offer_events.parquet",
                                             "typed_units_insession.parquet",
                                             "typed_units_overnight.parquet"))  # fmt: skip
    if not f_off.exists():
        if not build:
            raise FileNotFoundError(f_off)
        X.offering_events(PH_WARMUP, ph.PH_END).write_parquet(f_off)
    if not f_ins.exists():
        if not build:
            raise FileNotFoundError(f_ins)
        u = EK.units((PH_WARMUP.year, ph.PH_END.year))
        ny = pl.col("published").dt.convert_time_zone("America/New_York").dt.date()
        u = u.filter(ny >= PH_WARMUP)
        keep = [X.typed_prefilter(t, i) for t, i in zip(u["text"].to_list(), u["items"].to_list(),
                                                        strict=True)]  # fmt: skip
        u = u.filter(pl.Series(keep, dtype=pl.Boolean)).with_columns(pl.lit("insession").alias("src"))
        u.write_parquet(f_ins)
    if not f_on.exists():
        if not build:
            raise FileNotFoundError(f_on)
        u = X.eightk_units((PH_WARMUP.year, ph.PH_END.year), cx=cx, start=PH_WARMUP)
        keep = [X.typed_prefilter(t, t[:150]) for t in u["text"].to_list()]  # as in-sample
        u.filter(pl.Series(keep, dtype=pl.Boolean)).write_parquet(f_on)
    d = {"offer": pl.read_parquet(f_off), "ins": pl.read_parquet(f_ins),
         "on": pl.read_parquet(f_on)}  # fmt: skip
    for k, v in d.items():
        ph.guard(v, f"N10 {k}")
    return d


def n10_typed(window: str = "is") -> pl.DataFrame:
    """Jev answers to ``TYPED_QUESTIONS``: in-sample the round-2 cache; PH the PH cache plus
    the in-sample one (December 2019 units scored in-sample keep their answers)."""
    t = X.jev_cached("typed")
    if window == "is":
        return t
    p = X.jev_cached("typed", ph.cache_root(X.JEV_CACHE, window))
    return pl.concat([p, t], how="diagonal_relaxed").unique(["id", "security_id"], keep="first")


def n10_units_to_score(window: str = "ph") -> pl.DataFrame:
    """PH typed units not yet answered (in either cache)."""
    d = n10_inputs(window)
    u = pl.concat([d["ins"].select("id", "security_id", "published", "text"),
                   d["on"].select("id", "security_id", "published", "text")])  # fmt: skip
    u = u.unique(["id", "security_id"], keep="first", maintain_order=True)
    done = n10_typed(window)
    if done.height:
        u = u.join(done.select("id", "security_id"), on=["id", "security_id"], how="anti")
    return u


def n10_score(budget: float, window: str = "ph", limit: int | None = None) -> pl.DataFrame:
    """Score the PH typed units with the in-sample model and questions (``jev_custom``,
    ``TYPED_QUESTIONS``), into the PH cache; ``limit``: only the first units (a cost sample)."""
    ph.window(window)
    if window == "is":
        raise ValueError("in-sample typed units are already scored")
    u = n10_units_to_score(window)
    if limit is not None:
        u = u.head(limit)
    return X.jev_custom(u, X.TYPED_QUESTIONS, "typed", budget=budget,
                        root=ph.cache_root(X.JEV_CACHE, window))  # fmt: skip


def n10_events(cx: X.Ctx, inputs: dict, typed: pl.DataFrame) -> pl.DataFrame:
    """The I14 event table (``research/drivers/r2_edgar/i14.py``): convertible 424Bs and
    Jev-typed convertible 8-Ks, placed, members, first per company within 5 days, with
    ``amount``, ``buyback``, ``mcap`` and ``size``."""
    from veyra.sec import r2_overnight as R

    of = inputs["offer"].filter(pl.col("security") == "convertible")
    tg = R.offering_targets().select("accn", "filed").unique("accn")
    of = of.join(tg, on="accn")
    if cx.window != "is":
        ph.guard(of["filed"], "424B filed")
    txt = [R.cover_text(R.load_raw("offer", a, f.year), 8000)
           for a, f in zip(of["accn"], of["filed"], strict=True)]  # fmt: skip
    of = of.with_columns(pl.Series("text", txt), pl.lit("424B").alias("src")).select(
        "security_id", "cik", "accn", "ts", "text", "src")
    units = []
    for k, src in (("ins", "8k_in"), ("on", "8k_on")):
        units.append(inputs[k].select(pl.col("id").alias("accn"), "security_id",
                                      pl.col("published").alias("ts"), "text")
                     .with_columns(pl.lit(src).alias("src")))  # fmt: skip
    ty = typed.filter(pl.col("event") == "convertible").select(pl.col("id").alias("accn"),
                                                               "security_id")  # fmt: skip
    k8 = pl.concat(units).join(ty, on=["accn", "security_id"]).join(_ciks(), on="accn", how="left")
    ev = pl.concat([of, k8.select(of.columns)])
    ev = cx.place(ev).filter(pl.col("member") & (pl.col("kind") != X.NONE))
    ev = ev.sort("ts").with_columns(
        ((pl.col("ts") - pl.col("ts").shift(1).over("cik")) > pl.duration(days=5))
        .fill_null(True).alias("first"))  # fmt: skip
    ev = ev.filter(pl.col("first"))
    amt = [X.convertible_amount(t) for t in ev["text"].to_list()]
    bb = [bool(re.search(r"(?i)repurchas|buy\s?back", t)) for t in ev["text"].to_list()]
    ev = ev.with_columns(pl.Series("amount", amt, pl.Float64), pl.Series("buyback", bb),
                         X.market_cap_at(ev, cx.window), pl.lit(-1, pl.Int8).alias("side"))  # fmt: skip
    return ev.with_columns((pl.col("amount") / pl.col("mcap")).alias("size"))


def n10(window: str = "is", allow_ph: bool = False, cx: X.Ctx | None = None,
        log_run: bool | None = None) -> dict[str, E.Result]:  # fmt: skip
    """Run N10 and its pre-listed variants (``N10_VARIANTS``). In-sample runs are not logged
    by default (they repeat logged trials); PH runs log every evaluation with
    ``window="ph"``."""
    ph.require(window, allow_ph)
    cx = cx or X.Ctx(window=window, allow_ph=allow_ph)
    if cx.window != window:
        raise ValueError("context window differs")
    log_run = (window != "is") if log_run is None else log_run
    ev = n10_events(cx, n10_inputs(window), n10_typed(window))
    big = ev.filter((pl.col("size") >= 0.03) & ~pl.col("buyback"))
    sets = {"size>=3% no buyback": cx.one_per_company(big.filter(pl.col("kind") == X.OVERNIGHT)),
            "all convertibles": cx.one_per_company(ev.filter(pl.col("kind") == X.OVERNIGHT))}
    out = {}
    for nm, leg, k, start in N10_VARIANTS:
        sig = cx.to_signal(sets[nm])
        name = f"I14 {nm} {leg}"
        params = {"variant": nm, "leg": "day0 short" if k == 0 else "reversal"}
        out[name] = X.eval_overnight(cx, sig if k == 0 else -sig, name, "I14 convertible hedging",
                                     params, k=k, start=start, log_run=log_run)  # fmt: skip
    out["_events"] = ev
    return out


# --------------------------------------------------------------------------- N1 + N2


N1_BOOK = "N1+N2 insider purchases"
N1_FROZEN = {
    "min_value": 250_000, "min_cxo": 100_000, "cxo_rx": X._CXO, "plan_10b5_1": "dropped",
    "ten_pct_funds": "dropped", "first2y_days": 730, "second_days": 7, "drop_z": "w=5, < -2",
    "pre_open_cut": "09:20", "moc_lead_min": X.MOC_LEAD, "last_entry_min": X.LAST_ENTRY,
    "overnight": "MOO d -> MOC d+k, 1 bp/auction side, SPY-hedged", "k": [0, 1, 3],
    "in_session": "+delay min 3-min VWAP -> last 3-min VWAP before the close, quote costs",
    "delays": [1, 5, 15],
}  # fmt: skip
N1_VARIANTS = {"all": pl.lit(True), "drop2s": pl.col("drop_z") < -2,
               "first2y": pl.col("first2y")}  # fmt: skip
N1_KS = (0, 1, 3)


def n1_events(cx: X.Ctx, cache: bool = True) -> pl.DataFrame:
    """I11 events (``research/drivers/r2_edgar/i11_build.py``): Form 4 open-market purchases
    placed on the context's sessions, with ``second`` and ``drop_z``. PH: cached under
    ``ph.cache_root(OUT, "ph")/i11_events.parquet``; in-sample nothing is written."""
    path = ph.cache_root(X.OUT, cx.window) / "i11_events.parquet"
    if cx.window != "is" and cache and path.exists():
        return ph.guard(pl.read_parquet(path), "i11 events")
    ev = X.insider_buys()
    if cx.window != "is":
        ev = ph.guard(ev, "Form 4 purchases")  # insider_buys keeps filings filed <= 2021
    ev = cx.place(ev)
    ev = ev.with_columns(X.second_insider(ev), X.drop_z(cx, ev))
    if cx.window != "is" and cache:
        path.parent.mkdir(parents=True, exist_ok=True)
        ev.write_parquet(path)
    return ev


def n1(window: str = "is", allow_ph: bool = False, cx: X.Ctx | None = None,
       ev: pl.DataFrame | None = None, log_run: bool | None = None) -> dict[str, E.Result]:  # fmt: skip
    """N1: overnight Form 4 purchases, MOO d -> MOC d+k for k = 0, 1, 3, variants all /
    drop2s / first2y (``research/drivers/r2_edgar/i11_on.py`` with k = 0 restored)."""
    ph.require(window, allow_ph)
    cx = cx or X.Ctx(window=window, allow_ph=allow_ph)
    log_run = (window != "is") if log_run is None else log_run
    ev = n1_events(cx) if ev is None else ev
    ev = cx.one_per_company(ev.filter(pl.col("member")))
    on = ev.filter(pl.col("kind") == X.OVERNIGHT)
    out = {}
    for nm, m in N1_VARIANTS.items():
        sig = cx.to_signal(on.filter(m))
        for k in N1_KS:
            name = f"I11 {nm} MOO->MOC+{k}"
            out[name] = X.eval_overnight(cx, sig, name, "I11 insider buys overnight",
                                         {"variant": nm}, k=k, log_run=log_run)  # fmt: skip
    return out


N2_VARIANTS = {"all": pl.lit(True), "first2y": pl.col("first2y")}
N2_DELAYS = (5, 15)


def n2(window: str = "is", allow_ph: bool = False, cx: X.Ctx | None = None,
       ev: pl.DataFrame | None = None, log_run: bool | None = None) -> dict[str, E.Result]:  # fmt: skip
    """N2: in-session Form 4 purchases, +1 min -> last VWAP before the close
    (``insess_1.py``: one ``run_to_close`` pass, variants as subsets), plus the +5 and +15
    minute entries for all events (``i11_delay.py``)."""
    ph.require(window, allow_ph)
    cx = cx or X.Ctx(window=window, allow_ph=allow_ph)
    log_run = (window != "is") if log_run is None else log_run
    ev = n1_events(cx) if ev is None else ev
    ev = cx.one_per_company(ev.filter(pl.col("member")))
    ins = ev.filter(pl.col("kind") == X.INSESSION)
    base = X.run_to_close(ins.select("security_id", "ts", "side", "dv_rank", "drop_z", "first2y"),
                          "I11 pooled", "I11 in session", log_run=False, window=window)  # fmt: skip
    out = {}
    for nm, m in N2_VARIANTS.items():
        name = f"I11 {nm} +1min->close"
        out[name] = X.subset(base, m, name, "I11 in session", {"variant": nm},
                             log_run=log_run, window=window)  # fmt: skip
    for dl in N2_DELAYS:
        name = f"I11 all +{dl}min->close"
        out[name] = X.run_to_close(ins.select("security_id", "ts", "side", "dv_rank"), name,
                                   "I11 in session", {"variant": "all", "delay": dl}, delay=dl,
                                   pre=(), log_run=log_run, window=window)  # fmt: skip
    return out


# --------------------------------------------------------------------------- views


def view(window: str = "is", allow_ph: bool = False):
    """The auction view of a window (the PH dataset for ``"ph"``; never built here)."""
    from veyra.research.intraday.alphas import auction as AU

    ph.require(window, allow_ph)
    return AU.View() if window == "is" else AU.View(window=window, allow_ph=allow_ph)


def _log_ph(res: E.Result, family: str, idea: str, params: dict | None, window: str) -> None:
    if window != "is":
        E.log_run(res, family, idea, ph.tag(params, window), window=window)


# --------------------------------------------------------------------------- N3


N3_BOOK = "N3 J-B at the auctions"
N3_RUNS = {"I1 z2 MOO-MOC": {"z": 2.0, "sigma": "cc", "exit": "close"},
           "I1 z3 MOO-MOC": {"z": 3.0, "sigma": "cc", "exit": "close"}}  # fmt: skip
N3_FROZEN = {
    "jev": "typesafe/jev-1.14 v1 anon", "conf_min": 0.8, "p_max_min": 0.5,
    "exclude": ["earnings", "price_commentary"], "news_cut": "09:20",
    "gap": "09:25 pre-market gap minus SPY's over trailing 63-session sig_cc (through d-1)",
    "z": [2.0, 3.0], "min_late_vol": 2000.0, "trade": "MOO d -> MOC d, SPY-hedged",
    "cost": "CostModel() auction sides", "ref_0935": "J-B: conf 0.8, not earnings, gap z > 2 "
    "(trailing 63-session daily sigma, panel), 3-min VWAP from 09:35, hold 360 min, quote costs",
}  # fmt: skip


def n3_arrays(v, window: str = "is", build: bool = False) -> dict:
    """The pre-market arrays (``r2_sharpen.load_arrays``) of a window. PH: built from the flat
    minute files of 2020-2021 on the PH dataset's grid, under ``ph.cache_root(ROOT, "ph")``."""
    from veyra.research.intraday.alphas import r2_sharpen as RS

    if window == "is":
        return RS.load_arrays()
    root = ph.cache_root(RS.ROOT, window)
    if not (root / "pm_meta.json").exists():
        if not build:
            raise FileNotFoundError(root / "pm_meta.json")
        RS.build_premarket(years=ph.years(window), root=root, ad=v.ad)
    return RS.load_arrays(root)


def n3(window: str = "is", allow_ph: bool = False, v=None, arrs: dict | None = None,
       log_run: bool | None = None) -> dict[str, E.Result]:  # fmt: skip
    """N3 (``research/drivers/r2_sharpen/i1.py``): Jev overnight name-days whose 09:25 gap
    agrees by z = 2 and 3, MOO -> MOC."""
    from veyra.research.intraday.alphas import r2_sharpen as RS

    ph.require(window, allow_ph)
    v = v or view(window, allow_ph)
    log_run = (window != "is") if log_run is None else log_run
    arrs = n3_arrays(v, window) if arrs is None else arrs
    a0, a1 = ph.window(window)
    lo = date(2011, 12, 1) if window == "is" else PH_WARMUP
    a = RS.overnight_articles(v.dates, v.ad.early.astype(bool), a=RS.jev_scores(lo, a1))
    nd = RS.name_days(a.filter(pl.col("session").is_between(a0, a1)))
    sess = RS.in_sessions(v, window)
    out = {}
    for name, kw in N3_RUNS.items():
        sig = RS.i1_signal(v, nd, arrs, kw["z"], kw["sigma"])
        tl = RS.auction_trades(v, sig, kw["exit"], window=window)
        r = RS.summarise(name, tl, sess, idea="I1 Jev-confirmed gap at the auctions", params=kw,
                         log_it=False)  # fmt: skip
        if log_run:
            _log_ph(r, RS.FAMILY, "I1 Jev-confirmed gap at the auctions", kw, window)
        out[name] = r
    return out


def jb_0935(window: str = "is", allow_ph: bool = False, gap_z: float = 2.0) -> dict:
    """Round 1's J-B at 09:35 (``research/drivers/jev/jev_recost.py``, quote costs): overnight
    Jev articles (16:00 of d-1 .. 09:30 of d, P(max) >= 0.5), a 3-minute VWAP from 09:35 held
    360 minutes, kept when conf >= 0.8, not earnings, one per name-day with a net side, and the
    overnight return agrees with Jev's side beyond ``gap_z`` trailing 63-session sigmas
    (daily panel, through d-1). Rebuilt from scratch (never the in-sample trade cache).
    Returns the trade table and the driver's stats (plain t over trades) plus the
    day-clustered t."""
    from veyra.news import jev
    from veyra.research import panel as P
    from veyra.research.intraday import costs as C
    from veyra.research.intraday import minute_events as ME

    ph.require(window, allow_ph)
    a0, a1 = ph.window(window)
    p = P.cached()
    ph.guard(p.dates, "panel")
    a = jev.cached(False)
    if window == "is":
        a = a.filter(pl.col("published").dt.year().is_between(2012, 2019))
    else:
        a = a.filter(pl.col("published").dt.convert_time_zone("America/New_York").dt.date()
                     .is_between(PH_WARMUP, a1))  # fmt: skip
    f = lambda c: pl.col(c).fill_null(0.0)  # noqa: E731
    a = a.with_columns(pl.max_horizontal(f("direction_p_up"), f("direction_p_down")).alias("p_max"),
                       (f("direction_p_up") - f("direction_p_down")).alias("s_dir"))  # fmt: skip
    a = a.with_columns(pl.when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") > 0)).then(1)
                       .when((pl.col("p_max") >= 0.5) & (pl.col("s_dir") < 0)).then(-1)
                       .otherwise(0).alias("side")).filter(pl.col("side") != 0)  # fmt: skip
    ny = pl.col("published").dt.convert_time_zone("America/New_York")
    a = a.with_columns(ny.alias("_ny"))
    sess = pl.DataFrame({"s": np.asarray(p.dates, dtype="datetime64[D]")}).with_columns(
        pl.col("s").cast(pl.Date))
    a = a.with_columns(pl.col("_ny").dt.date().alias("d"),
                       (pl.col("_ny").dt.hour().cast(pl.Int32) * 60
                        + pl.col("_ny").dt.minute().cast(pl.Int32)).alias("hm"))  # fmt: skip
    a = a.with_columns(pl.when(pl.col("hm") < 570).then(pl.col("d"))
                       .otherwise(pl.col("d") + pl.duration(days=1)).alias("d0"))  # fmt: skip
    a = a.filter((pl.col("hm") < 570) | (pl.col("hm") >= 960)).sort("d0")
    a = a.join_asof(sess.sort("s"), left_on="d0", right_on="s", strategy="forward").drop_nulls("s")
    a = a.with_columns(pl.col("s").cast(pl.Datetime("us")).dt.replace_time_zone("America/New_York")
                       .dt.offset_by("9h30m").dt.convert_time_zone("UTC").alias("ts"))  # fmt: skip
    a = a.with_columns(pl.col("ts").dt.convert_time_zone(a["published"].dtype.time_zone or "UTC")
                       ).drop("_ny", "d", "hm", "d0", "s")  # fmt: skip
    ret = np.asarray(p.ret, dtype=float)
    r2 = np.where(np.isfinite(ret), ret, 0.0) ** 2
    n = np.isfinite(ret).astype(float)
    c2, cn = np.cumsum(r2, 0), np.cumsum(n, 0)

    def lag_sum(c, w):
        out = np.full_like(c, np.nan)
        out[w + 1:] = c[w:-1] - c[:-w - 1]
        return out

    sig = np.sqrt(lag_sum(c2, 63) / np.maximum(lag_sum(cn, 63), 1))
    sig[lag_sum(cn, 63) < 40] = np.nan
    ids = np.asarray(p.ids, dtype=object)
    dates = np.asarray(p.dates, dtype="datetime64[D]")
    ix = {s: i for i, s in enumerate(ids)}
    q = C.CostModel(spread_model="quote")
    res = ME.run_many(a, [ME.MSpec(delay=5, width=3, hold=360, cost=q)], window=window, p=p,
                      names=["open_d5_h360_q"], allow_ph=allow_ph)[0]  # fmt: skip
    t = res.trades
    di = np.searchsorted(dates, t["session"].to_numpy().astype("datetime64[D]"))
    ci = np.array([ix.get(s, -1) for s in t["security_id"].to_list()])
    ok = (ci >= 0) & (di < len(dates)) & (di > 0)
    z = np.full(len(t), np.nan)
    z[ok] = np.asarray(p.r_on)[di[ok], ci[ok]] / sig[di[ok], ci[ok]]
    t = t.with_columns(pl.Series("gapz", z)).with_columns(
        (pl.col("gapz").sign() * pl.col("side")).alias("agree"))
    b = t.filter((pl.col("direction_conf") >= 0.8) & (pl.col("category") != "earnings"))
    d = (b.group_by("security_id", "session")
         .agg(pl.col("side").sum().alias("ss"), pl.col("gross").first(), pl.col("net").first(),
              pl.col("cost").first(), pl.col("agree").first(), pl.col("gapz").first(),
              pl.col("side").first().alias("s0"))
         .filter((pl.col("ss") != 0) & (pl.col("ss").sign() == pl.col("s0"))))  # fmt: skip
    jb = d.filter((pl.col("agree") == 1) & (pl.col("gapz").abs() > gap_z))
    g = jb["gross"]
    sess = res.daily["session"].to_numpy().astype("datetime64[D]")
    r = E.summarise(f"J-B 09:35 (gap z>{gap_z:g})", res.spec, jb, sess, 0)
    _log_ph(r, "jev_news", "J-B 09:35 reference", {"gap_z": gap_z, "conf": 0.8}, window)
    st = {"n": jb.height, "gross_bps": g.mean() * 1e4, "t_plain": g.mean() / (g.std() / jb.height ** 0.5),
          "cost_bps": jb["cost"].mean() * 1e4, "net_bps": jb["net"].mean() * 1e4,
          "t": r.summary["t_gross"], "per_day": r.summary["trades_per_day"]}  # fmt: skip
    return {"stats": st, "result": r, "n_open_trades": t.height}


# --------------------------------------------------------------------------- N4 / N9 (r2_earnings)


N4_BOOK = "N4 earnings-call reversal"
N4_FROZEN = {
    "headline_window": "[t_r+5, t_r+30) min", "call_window": "[t_r+90, t_r+120) min",
    "pre_open": "[08:55, 09:25)", "t_r": "Benzinga time refined by the 8-K 2.02 acceptance "
    "(-180..+30 min: min; +30..+180: 8-K - 15 min), clipped to 09:10 of d",
    "min_trades_window": 3, "frac": 0.5, "min_c": 1.0, "min_vol": 0.002,
    "scale": "trailing 63-session overnight-auction sigma (through d-1)",
    "trade": "MOO d -> MOC d, SPY-hedged, 1 bp/auction side", "side": "sign of the call move",
}  # fmt: skip
N9_BOOK = "N9 peer earnings read-through"
N9_FROZEN = {
    "source": "member, |09:25 gap z| > 4 with an earnings release or a Jev earnings/guidance "
    "article usable at d's open", "peers": "top-5 10-K business-text peers (txt10) + all "
    "named competitors (comp), point in time", "beta": 0.25, "max_follow": 0.5,
    "demean": "per-day median of members' pre-market gap", "kind": "untyped (s = +1)",
    "exclusions": "peer with its own earnings at d, peer that is a source",
    "trade": "MOO d -> MOC d, SPY-hedged, 1 bp/auction side",
}  # fmt: skip
EMPTY_BOOK = pl.DataFrame(schema={"session": pl.Date, "security_id": pl.String,
                                  "book_side": pl.Int8, "book_leg": pl.String})  # fmt: skip


def earn_root(window: str = "is"):
    from veyra.research.intraday.alphas import r2_earnings as R

    return ph.cache_root(R.ROOT, window)


def earnings_paths(window: str = "is", build: bool = False) -> pl.DataFrame:
    """The earnings-path VWAP points (``r2_earnings.build_paths``). In-sample: the cached
    ``paths.parquet``. PH: built for reaction sessions 2020-2021 from
    ``news.earnings_releases(2019-12-01, 2021-12-31)`` (no session in 2022) under the PH
    root."""
    from veyra.research.intraday.alphas import r2_earnings as R

    if window == "is":
        return R.load_paths()
    root = earn_root(window)
    if not (root / "paths.parquet").exists():
        if not build:
            raise FileNotFoundError(root / "paths.parquet")
        from veyra.research.intraday.alphas import news as NW

        earn = NW.earnings_releases(PH_WARMUP, ph.PH_END).filter(pl.col("session") < ph.HARD_STOP)
        R.build_paths(ph.years(window), root=root, earn=ph.guard(earn, "earnings releases"))
    return ph.guard(R.load_paths(root), "paths")


def n4_table(v, window: str = "is", paths: pl.DataFrame | None = None) -> pl.DataFrame:
    """``path_class(path_table(v))`` (``research/drivers/r2_earnings/explore_path.py``); the
    PH table has no news open book (``in_book`` is a diagnostic, not part of N4)."""
    from veyra.research.intraday.alphas import r2_earnings as R

    paths = earnings_paths(window) if paths is None else paths
    t = R.path_table(v, paths, book=None if window == "is" else EMPTY_BOOK)
    return R.path_class(t)


def n4(window: str = "is", allow_ph: bool = False, v=None, t: pl.DataFrame | None = None,
       log_run: bool | None = None) -> dict[str, E.Result]:  # fmt: skip
    """N4: ``i16_call`` (``call_disagree(t, 0.5, 1.0, 0.002)``), MOO -> MOC."""
    from veyra.research.intraday.alphas import r2_earnings as R

    ph.require(window, allow_ph)
    v = v or view(window, allow_ph)
    log_run = (window != "is") if log_run is None else log_run
    t = n4_table(v, window) if t is None else t
    df, prm = R.earnings_sets(t)["i16_call"]
    r = R.evaluate_set(v, df, "i16_call", "I16+M30 earnings path", prm, R.CM1, log=log_run,
                       window=window, allow_ph=allow_ph)  # fmt: skip
    return {"i16_call": r}


def n9_sources(v, window: str = "is") -> pl.DataFrame:
    """I18 sources (``driver_sources``, z = 4) from the Jev scores of the window (in-sample
    2011-12-01 .. 2019-12-31 as ``run_i18``'s cache; PH 2019-12-01 .. 2021-12-31). The
    untyped book does not use Jev's driver labels: PH sources carry ``driver = "nolabel"``."""
    from veyra.news import jev
    from veyra.research.intraday.alphas import r2_earnings as R

    if window == "is":
        src = R.driver_sources(v, R.jev_scores(date(2011, 12, 1), ph.IS_END), z=4.0)
        lab = jev.cached(False, R.DRIVER_SOURCE)
        lab = lab.select("id", "security_id", "driver",
                         *[c for c in lab.columns if c.startswith("driver_p_")])  # fmt: skip
        return src.join(lab, on=["id", "security_id"], how="left").with_columns(
            pl.col("driver").fill_null("nolabel"))
    src = R.driver_sources(v, R.jev_scores(PH_WARMUP, ph.window(window)[1]), z=4.0)
    return src.with_columns(pl.lit("nolabel").alias("driver"))


def n9(window: str = "is", allow_ph: bool = False, v=None, log_run: bool | None = None,
       src: pl.DataFrame | None = None, peers: dict | None = None) -> dict:
    """N9 (``research/drivers/r2_earnings/run_i18.py``, ``i18_untyped``): peers (top-5 text +
    comp) of a > 4 sigma earnings gap that have not followed, MOO -> MOC."""
    from veyra.research.intraday.alphas import r2_earnings as R

    ph.require(window, allow_ph)
    v = v or view(window, allow_ph)
    log_run = (window != "is") if log_run is None else log_run
    src = n9_sources(v, window) if src is None else src
    peers = R.peer_lists(v) if peers is None else peers
    tr = R.readthrough_trades(v, src, peers)
    un = tr.filter(pl.col("kind") == "untyped")
    r = R.evaluate_set(v, un, "i18_untyped", "I18 typed read-through",
                       {"beta": 0.25, "max_follow": 0.5}, R.CM1, log=log_run, window=window,
                       allow_ph=allow_ph)  # fmt: skip
    return {"i18_untyped": r, "_trades": un, "_src": src}


# --------------------------------------------------------------------------- PH logging


def table(results: dict) -> list[dict]:
    """One row per result (keys starting with ``_`` skipped): the headline stats and 2020 /
    2021 separately."""
    rows = []
    for name, r in results.items():
        if name.startswith("_"):
            continue
        row = {"name": name, **stats(r)}
        for y, s in year_stats(r).items():
            row.update({f"{k}_{y}": v for k, v in s.items()})
        rows.append(row)
    return rows


def log_book(book: str, results: dict, headline: list[str], frozen: dict, family: str,
             note: str = "") -> str:  # fmt: skip
    """``ph.log_ph_run`` for a book: gross / net of the headline result(s) (several for a
    family book such as N1 + N2), 2020 and 2021 of the first headline, every result as a
    variant; the full table is written to ``reports/pseudo_holdout/news_books/<book>.json``."""
    import json

    rows = {r["name"]: r for r in table(results)}
    gross, net = {}, {}
    for h in headline:
        r = rows[h]
        tag = "" if len(headline) == 1 else f"[{h}] "
        gross |= {f"{tag}bps": r["gross_bps"], f"{tag}t": r["t"], f"{tag}n": r["n"]}
        net |= {f"{tag}bps": r["net_bps"]}
    by_year = {}
    for y in ph.PH_YEARS:
        r = rows[headline[0]]
        by_year[y] = {"gross_bps": r.get(f"gross_bps_{y}", float("nan")),
                      "t": r.get(f"t_{y}", float("nan")), "n": r.get(f"n_{y}", 0),
                      "net_bps": r.get(f"net_bps_{y}", float("nan"))}  # fmt: skip
    variants = {n: f"{r['gross_bps']:.1f} bp (t {r['t']:.2f}, n {r['n']}) net {r['net_bps']:.1f}"
                for n, r in rows.items() if n not in headline}  # fmt: skip
    out = ph.reports_dir() / "news_books" / f"{re.sub(r'[^A-Za-z0-9]+', '_', book)}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"book": book, "commit": ph.commit(), "frozen": frozen,
                               "rows": list(rows.values())}, indent=1, default=str),
                   encoding="utf-8")  # fmt: skip
    return ph.log_ph_run(book, gross=gross, net=net, by_year=by_year, frozen=frozen,
                         variants=variants, family=family, note=note)  # fmt: skip
