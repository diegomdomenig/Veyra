"""The results releases of ``r4_ft_text.releases`` compared with the company's own earlier ones, as events at the
moment the 8-K was accepted (``ft_ev_release``; family F226). Ends in 2021; every percentile is against earlier filings.

- ``~range``: ``value`` the quarter's EPS against the range the company gave for it in its last release, in half-widths from
  the middle; ``flag``: that EPS (Benzinga's, as reported) is printed in the release; ``x`` the same for sales;
- ``~guide``: ``value`` the change of the middle of the year's EPS range since the last release for the same fiscal year, over
  the old middle; ``x`` the same for sales; ``side`` the sign of the first of the two that is there; ``tag`` ``new``/``same``;
- ``~left``: ``tag`` the statement (``cash_flow``, ``balance``; ``look``: any word on the outlook) that at least three of the last four releases had and this one
  has not, or ``+`` and the statement when at most one of four had it and this one has;
- ``~tone``: ``value`` the tone (positive less negative words over all words) of the sentences that last year's release of the
  quarter did not have, less that of the sentences dropped; ``x`` its percentile in the year before; ``y`` that of the outlook sentences;
- ``~gone``: ``value`` the share of usual row labels missing, ``x`` their number, ``y`` the share of labels never seen before;
- ``~stock``: ``value`` growth of receivables and inventories less growth of sales since the release a year ago, ``x`` its
  percentile in the year before, ``y`` that of the company's previous release;
- ``~stock2``: the same rows, ``x`` the percentile of the first growth alone, ``y`` that of the fall of sales alone.
"""

from __future__ import annotations

import logging

import numpy as np
import polars as pl

from veyra.research.intraday import r3_events_more as RM
from veyra.research.intraday import r4_features as RF

log = logging.getLogger(__name__)


def _trailing(x: pl.DataFrame, col: str, days: int = 365, least: int = 300) -> pl.Series:
    """Percentile of each row's ``col`` among the rows of the ``days`` before its day (``x`` sorted by ``accepted``)."""
    day = x["accepted"].dt.epoch("s").to_numpy() // 86400
    v = x[col].cast(pl.Float64).fill_null(np.nan).to_numpy()
    ok = np.isfinite(v)
    d, w, out = day[ok], v[ok], np.full(v.size, np.nan)
    p = np.full(w.size, np.nan)
    for a in np.unique(d):
        lo, hi = np.searchsorted(d, a - days), np.searchsorted(d, a)
        i = np.flatnonzero(d == a)
        if hi - lo >= least:
            s = np.sort(w[lo:hi])
            p[i] = (np.searchsorted(s, w[i], "left") + np.searchsorted(s, w[i], "right")) / 2 / s.size
    out[ok] = p
    return pl.Series(out).fill_nan(None)


def _actuals() -> pl.DataFrame:
    b = pl.scan_parquet(RM.BZ / "earnings.parquet").filter(
        pl.col("security_id").is_not_null() & pl.col("actual_eps_raw").is_not_null()
        & (pl.col("date") <= RF.HI)).select("security_id", "date", eps_bz="actual_eps_raw").collect()  # fmt: skip
    return b.sort("date").unique(["security_id", "date"], keep="last", maintain_order=True)


def table() -> pl.DataFrame:
    """One row per company and results release, with the previous release's and the year-ago release's figures."""
    r = pl.read_parquet(RF.ROOT / "ft_release.parquet").sort("cik", "accepted")
    f = pl.scan_parquet(RM.SEC / "filings.parquet").filter(pl.col("form") == "8-K").select("cik", "accn", "items").collect()
    r = r.join(f.unique(["cik", "accn"]), on=["cik", "accn"], how="left").sort("cik", "accepted")
    r = r.filter(pl.col("items").fill_null("").str.contains("2.02", literal=True))
    # the first release of a quarter (a second 8-K within 20 days is a correction or a copy)
    gap = pl.col("accepted").diff().over("cik")
    r = r.filter((gap > pl.duration(days=20)).fill_null(True)).with_columns(
        stock=pl.sum_horizontal("receivable", "inventory", ignore_nulls=True))  # fmt: skip
    old = ["accepted", "quarter", "year_end", "eps_q_p", "eps_q_lo", "eps_q_hi", "rev_q_p", "rev_q_lo", "rev_q_hi",
           "eps_y_lo", "eps_y_hi", "rev_y_lo", "rev_y_hi"]  # fmt: skip
    r = r.with_columns(*[pl.col(c).shift(1).over("cik").alias("p_" + c) for c in old])
    y = r.select("cik", back="accepted", y_stock="stock", y_rec="receivable", y_inv="inventory", y_rev="revenue").sort("back")
    r = r.with_columns(at=pl.col("accepted") - pl.duration(days=364)).sort("at")
    r = r.join_asof(y, left_on="at", right_on="back", by="cik", strategy="nearest", tolerance="25d", check_sortedness=False)
    return r.sort("accepted", "accn")


def _mid(a: str) -> pl.Expr:
    return (pl.col(a + "_lo") + pl.col(a + "_hi")) / 2


def _against(actual: pl.Expr, a: str) -> pl.Expr:
    half = (pl.col(a + "_hi") - pl.col(a + "_lo")) / 2
    v = (actual - _mid(a)) / pl.max_horizontal(half, 0.005 * _mid(a))
    return pl.when(v.abs() <= 25).then(v)


def build() -> None:
    r = table()
    log.info("releases: %d", r.height)
    e = RM._by_security(r)
    e = e.with_columns(day=pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date()).sort("day")
    e = e.join_asof(_actuals().sort("date"), left_on="day", right_on="date", by="security_id", strategy="nearest",
                    tolerance="2d", check_sortedness=False).sort("accepted", "accn")  # fmt: skip
    near = (pl.col("accepted") - pl.col("p_accepted")).dt.total_days().is_between(45, 140)
    qn = pl.format("Q{}", pl.col("quarter"))
    out = []

    # the company's range for this quarter
    said = pl.col("said").list.contains(pl.col("eps_bz").abs().round(2))
    eps = pl.when(near & (pl.col("p_eps_q_p") == qn) & (pl.col("eps_bz") > 0)).then(_against(pl.col("eps_bz"), "p_eps_q"))
    rev = None
    for k in (1.0, 1e3, 1e6):
        v = pl.col("revenue") * k
        ok = (v / _mid("p_rev_q")).is_between(0.6, 1.6)
        rev = pl.when(ok).then(v) if rev is None else pl.coalesce(rev, pl.when(ok).then(v))
    sales = pl.when(near & (pl.col("p_rev_q_p") == qn)).then(_against(rev, "p_rev_q"))
    a = e.with_columns(v=eps, s=sales, k=said).filter(pl.col("v").is_not_null() | pl.col("s").is_not_null())
    out.append(_cols(a, "~range", value=pl.col("v"), x=pl.col("s"), flag=pl.col("k").fill_null(False),
                     side=pl.coalesce("v", "s").sign()))  # fmt: skip

    # the year's range
    ch = []
    for q in ("eps_y", "rev_y"):
        m, p = _mid(q), _mid("p_" + q)
        v = m / p - 1
        ch.append(pl.when(near & ~pl.col("year_end").fill_null(True) & (p > 0) & (v.abs() <= 0.6)).then(v))
    a = e.with_columns(v=ch[0], s=ch[1]).filter(pl.col("v").is_not_null() | pl.col("s").is_not_null())
    first = pl.coalesce("v", "s")
    out.append(_cols(a, "~guide", value=pl.col("v"), x=pl.col("s"), side=first.sign(),
                     tag=pl.when(first.abs() < 1e-6).then(pl.lit("same")).otherwise(pl.lit("new"))))  # fmt: skip

    for c in ("cash_flow", "balance", "look"):
        h = pl.col(c + "_habit")
        # a release shorter than usual in every respect is another kind of document: some table must be there
        gone = (h >= 3) & ~pl.col(c) & (pl.col("n_labels") >= 5) & (pl.col("chars") < 119_000)
        new = (h <= 1) & pl.col(c)
        for q, tag in ((gone, c), (new, "+" + c)):
            out.append(_cols(e.filter(q), "~left", tag=pl.lit(tag), side=pl.lit(-1)))

    many = (pl.col("new_words") + pl.col("old_words") >= 60) & (pl.col("new_words") >= 20)
    tone = (pl.col("new_pos") - pl.col("new_neg")) / pl.col("new_words").clip(50, None) - (
        pl.col("old_pos") - pl.col("old_neg")
    ) / pl.col("old_words").clip(50, None)
    a = r.with_columns(v=pl.when(many).then(tone), o=pl.when(many).then(pl.col("new_look") - pl.col("old_look")))
    a = a.with_columns(px=_trailing(a, "v"), po=_trailing(a, "o"))
    a = RM._by_security(a.filter(pl.col("px").is_not_null()))
    out.append(_cols(a, "~tone", value=pl.col("v"), x=pl.col("px"), y=pl.col("po"), side=(pl.col("px") - 0.5).sign()))

    a = e.filter((pl.col("old_labels") >= 10) & pl.col("dropped").is_not_null())
    out.append(_cols(a, "~gone", value=pl.col("dropped") / pl.col("old_labels"), x=pl.col("dropped"),
                     y=pl.col("added") / pl.col("n_labels"), side=pl.lit(-1)))  # fmt: skip

    grow = [pl.when((pl.col(x) / pl.col(y)).is_between(0.3, 3)).then(pl.col(x) / pl.col(y))
            for x, y in (("stock", "y_stock"), ("revenue", "y_rev"))]  # fmt: skip
    # both releases must have the same of the two lines
    same = (pl.col("receivable").is_null() == pl.col("y_rec").is_null()) & (pl.col("inventory").is_null() == pl.col("y_inv").is_null())
    a = r.filter(same & (pl.col("stock") > 0) & (pl.col("y_stock") > 0)).with_columns(v=grow[0] - grow[1], gs=grow[0], gr=-grow[1]).filter(pl.col("v").is_not_null())
    a = a.with_columns(p=_trailing(a, "v"), ps=_trailing(a, "gs"), pr=_trailing(a, "gr")).sort("cik", "accepted")
    a = a.with_columns(back=pl.when(pl.col("accepted").diff().over("cik") < pl.duration(days=140)).then(pl.col("p").shift(1).over("cik")))
    a = RM._by_security(a.sort("accepted", "accn"))
    out.append(_cols(a, "~stock", value=pl.col("v"), x=pl.col("p"), y=pl.col("back"), side=pl.lit(-1)))
    out.append(_cols(a, "~stock2", value=pl.col("v"), x=pl.col("ps"), y=pl.col("pr"), side=pl.lit(-1)))

    x = pl.concat(out)
    log.info("%s", sorted(x.group_by("kind").len().rows()))
    RF.save_events(x, "release")


def _cols(e: pl.DataFrame, kind: str, **new) -> pl.DataFrame:
    if "tag" not in new:
        new["tag"] = pl.lit("")
    drop = [c for c in ("value", "x", "y", "tag", "side", "flag", "ref") if c in e.columns]
    return RM._cols(e.drop(drop).rename({"accepted": "ts"}), kind, ref=pl.col("accn"), **new)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
