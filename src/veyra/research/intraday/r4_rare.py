"""Round-4 events that need no text (family F214), written as ``r4_features`` events (``ft_ev_*``). Ends in 2021.

- :func:`rare` -> ``~filing``: every filing of a company about itself (no ownership forms, letters or notes
  issued off a shelf): ``value`` its rarity, minus the log of the yearly rate of its form (8-Ks: of the
  rarest item, results and exhibits aside) at this company in the five years before, drawn towards its
  industry's rate of the calendar years before with the weight of one year; ``x`` the share of the year before's filings of
  market hours that were less rare; ``tag`` form or item; ``flag`` results filing.
- :func:`trials` -> ``~trial``: trial results posted at the registry: known from 08:00 of the day after;
  ``value`` the number of headlines on the company with a name of the trial's drugs in the 400 days before (from
  mid-2012 on: the headlines start in 2011), ``x`` the phase, ``y`` 1 for the lead sponsor; ``flag``: the names are
  specific enough to look for.
"""

from __future__ import annotations

import logging
import re
from collections import Counter, defaultdict
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.links import sic as LS
from veyra.research.intraday import r3_events_more as RM
from veyra.research.intraday import r4_features as RF

log = logging.getLogger(__name__)
OTHERS = r"^(3|4|5|144|13F.*|SC 13.*|SCHEDULE 13.*|UPLOAD|CORRESP|LETTER|NO ACT|CT ORDER|SEC STAFF.*|DRSLTR|CERT.*|FWP|424B.*|PX14.*|DFAN.*|SC TO-T.*|ABS.*|EFFECT|SUPPL|11-K|ARS|DEFN.*|PREN.*|PREC14A|DEFC14A)(/A)?$"


def _types() -> pl.DataFrame:
    """cik, accn, accepted, type (one row per item for 8-Ks)."""
    f = pl.scan_parquet(RM.SEC / "filings.parquet").filter(
        pl.col("accepted").is_not_null() & pl.col("accepted").dt.date().is_between(date(2004, 1, 1), RF.HI)
        & ~pl.col("form").str.contains(OTHERS) & (pl.col("n_ciks") <= 5))  # fmt: skip
    f = f.select("cik", "accn", "accepted", "form", pl.col("items").fill_null("")).unique(["cik", "accn"])
    k8 = pl.col("form") == "8-K"
    a = f.filter(~k8).with_columns(type=pl.col("form"))
    b = f.filter(k8).with_columns(type=pl.col("items").str.split(",")).explode("type")
    b = b.with_columns(pl.col("type").str.strip_chars()).filter(~pl.col("type").is_in(["9.01", ""]))
    return pl.concat([a, b.with_columns(type=L8 + pl.col("type"))]).collect().sort("cik", "accepted")


L8 = pl.lit("8-K ")


def rare() -> None:
    x = _types()
    ind = RM._by_security(x.select("cik", "accn", "accepted").unique(["cik", "accn"]))
    s = LS.member_sics().filter(pl.col("formation_date") <= RF.HI).sort("formation_date")
    s = s.select("security_id", s2=pl.col("sic").str.slice(0, 2)).unique("security_id", keep="first", maintain_order=True)
    who = ind.select("cik", "security_id").unique().join(s, on="security_id", how="left")
    who = who.unique("cik", keep="first", maintain_order=True).select("cik", "s2")
    x = x.join(who, on="cik", how="inner").with_columns(pl.col("s2").fill_null("??"), y=pl.col("accepted").dt.year())
    # the industry's rate per company and year, over the five calendar years before
    firms = x.unique(["cik", "y"]).group_by("s2", "y").agg(firms=pl.len())
    n = x.unique(["cik", "accn", "type"]).group_by("s2", "type", "y").agg(n=pl.len())
    rate = []
    for y in range(2010, 2022):
        w = pl.col("y").is_between(y - 5, y - 1)
        r = n.filter(w).group_by("s2", "type").agg(pl.col("n").sum())
        r = r.join(firms.filter(w).group_by("s2").agg(pl.col("firms").sum()), on="s2")
        al = n.filter(w).group_by("type").agg(a=pl.col("n").sum()).with_columns(a=pl.col("a") / firms.filter(w)["firms"].sum())
        r = r.join(al, on="type").with_columns(rate=(pl.col("n") + 20 * pl.col("a")) / (pl.col("firms") + 20), y=pl.lit(y, pl.Int32))
        rate.append(r.select("s2", "type", "y", "rate"))
    first = x.group_by("cik").agg(first=pl.col("accepted").min())
    x = x.join(first, on="cik").join(pl.concat(rate), on=["s2", "type", "y"], how="left")
    x = x.sort("cik", "type", "accepted").with_columns(pl.col("rate").fill_null(0.001))
    ts = x["accepted"].dt.epoch("s").to_numpy()
    key = x.select(k=pl.struct("cik", "type").rank("dense"))["k"].to_numpy().astype(np.int64)
    big = key * 10**11 + ts
    five = 5 * 365 * 86400
    before = np.searchsorted(big, big, side="left") - np.searchsorted(big, big - five, side="left")
    span = np.clip((ts - x["first"].dt.epoch("s").to_numpy()) / (365 * 86400), 0, 5)
    lam = (before + x["rate"].to_numpy()) / (span + 1)
    x = x.with_columns(score=pl.Series(-np.log(np.maximum(lam, 1e-5))), span=pl.Series(span))
    # a filing is as rare as its rarest item; not its results item
    res = (pl.col("type") == "8-K 2.02").any().over("cik", "accn")
    x = x.with_columns(res=res).sort("score", descending=True).unique(["cik", "accn"], keep="first", maintain_order=True)
    x = x.filter((pl.col("y") >= 2010) & (pl.col("span") >= 1)).sort("accepted", "accn")
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
    x = x.with_columns(day=(ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute()).is_between(570, 959))
    out = []
    for y in range(2011, 2022):
        old = np.sort(x.filter((pl.col("y") == y - 1) & pl.col("day") & ~pl.col("res"))["score"].to_numpy())
        q = x.filter(pl.col("y") == y)
        v = q["score"].to_numpy()
        out.append(q.with_columns(pct=pl.Series((np.searchsorted(old, v, "left") + np.searchsorted(old, v, "right")) / 2 / old.size)))
    x = pl.concat(out)
    x = RM._by_security(x).rename({"accepted": "ts"})
    RF.save_events(RM._cols(x, "~filing", value=pl.col("score"), x=pl.col("pct"), tag=pl.col("type"),
                            flag=pl.col("res"), ref=pl.col("accn")), "filing")  # fmt: skip
    top = x.filter((pl.col("pct") >= 0.98) & pl.col("day"))
    log.info("rarest: %s", top["type"].value_counts(sort=True).head(40).rows())


TOKEN = re.compile(r"[a-z][a-z0-9\-]{4,}")
GENERIC = {"placebo", "tablet", "tablets", "capsule", "capsules", "vaccine", "injection", "matching", "standard", "therapy", "treatment"}


def trials() -> None:
    d = config.DATA_DIR / "clean" / "alt" / "trials"
    e = pl.read_parquet(d / "events.parquet").filter(
        (pl.col("event") == "results_posted") & pl.col("security_id").is_not_null()
        & pl.col("known").is_between(date(2012, 1, 1), RF.HI) & pl.col("phase").str.contains("PHASE2|PHASE3"))  # fmt: skip
    e = e.sort("role", descending=True).unique(["nct_id", "security_id"], keep="first", maintain_order=True)
    s = pl.read_parquet(d / "studies.parquet", columns=["nct_id", "interventions"]).unique("nct_id")
    e = e.join(s, on="nct_id", how="left").sort("known", "nct_id")
    want = {t for v in e["interventions"].to_list() for i in (v or []) for t in TOKEN.findall(i.lower())}
    n = pl.scan_parquet(RM.BZ / "news.parquet").select("id", "title").collect().drop_nulls()
    freq, hit = Counter(), {}
    for i, t in n.iter_rows():
        w = set(TOKEN.findall(t.lower())) & want
        if w:
            freq.update(w)
            hit[i] = w
    # a name found in more than one headline in 3,000 is an ordinary word
    want = {w for w in want if freq[w] < n.height / 3000} - GENERIC
    tick = pl.scan_parquet(RM.BZ / "news_tickers.parquet").filter(
        pl.col("security_id").is_in(e["security_id"].unique().to_list())).select("id", "security_id", "published").collect()  # fmt: skip
    by = defaultdict(list)
    for i, sid, ts in tick.iter_rows():
        if i in hit:
            by[sid].append((ts.date(), hit[i] & want))
    seen, ok = [], []
    for sid, day, iv in e.select("security_id", "event_date", "interventions").iter_rows():
        w = {t for i in (iv or []) for t in TOKEN.findall(i.lower())} & want
        ok.append(bool(w))
        seen.append(sum(1 for q, h in by[sid] if 0 < (day - q).days <= 400 and h & w))
    ts = (pl.col("known").cast(pl.Datetime("us")) + pl.duration(hours=8)).dt.replace_time_zone("America/New_York").dt.convert_time_zone("UTC")
    e = e.with_columns(ts=ts, n=pl.Series(seen).cast(pl.Float64), ok=pl.Series(ok),
                       ph=pl.when(pl.col("phase").str.contains("PHASE3")).then(3.0).otherwise(2.0))  # fmt: skip
    RF.save_events(RM._cols(e, "~trial", side=pl.lit(-1), value=pl.col("n"), x=pl.col("ph"), flag=pl.col("ok"),
                            y=(pl.col("role") == "lead").cast(pl.Float64), ref=pl.col("nct_id"), tag=pl.lit("")), "trial")  # fmt: skip
    log.info("trials: %d, with a name to look for %d, without a headline %d", e.height, sum(ok),
             sum(o and not k for o, k in zip(ok, seen, strict=True)))  # fmt: skip


if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    for name in sys.argv[1:]:
        globals()[name]()
