"""Cash and shares that reach 13F managers on known days, spread over what else they hold.

``build_dividends()`` writes ``r4/dividend_cash/<year>.parquet``: per session and security, dollars that
managers would put into it if each spent the dividends of that session over its portfolio by weight.
``build_owners()`` and ``build_deals()`` write the holders by kind and the cash of closed takeovers.
``pay`` / ``pay_fund``: dividends paid that session (all managers / mutual-fund advisers and the three
index houses); ``ex``: dividends that go ex that session (the control: nobody has the cash yet).

Known in time: a quarter's filings are used from 61 days after its end, those public within 60 days
only, no amendments; amounts and dates only of dividends declared before their ex-date.
"""

from __future__ import annotations

import logging
from functools import lru_cache

import numpy as np
import polars as pl
from scipy import sparse

from veyra import config
from veyra.clean import prices
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3

log = logging.getLogger(__name__)
SEC = config.DATA_DIR / "clean" / "sec"
OUT = config.DATA_DIR / "research" / "intraday" / "r4"
LAG = 60
BIG = "(?i)^(vanguard|blackrock|state street)"


class Book:
    """One quarter's holdings: ``S`` shares and ``V`` dollars, managers x securities (sparse)."""

    def __init__(self, period):
        x = (
            pl.scan_parquet(SEC / "holdings_13f.parquet")
            .filter(pl.col("period") == period, pl.col("known") <= pl.lit(period).dt.offset_by(f"{LAG}d"),
                    pl.col("put_call").is_null(), pl.col("sh_prn") == "SH", ~pl.col("suspect"),
                    pl.col("security_id").is_not_null(), pl.col("amendment_type").is_null())
            .group_by("filer_cik", "security_id")
            .agg(pl.col("shares").sum(), pl.col("value").sum(), pl.col("filer_name").first())
            .collect(engine="streaming")
        )  # fmt: skip
        c = pl.read_parquet(SEC / "adv" / "filer_class_13f.parquet",
                            columns=["filer_cik", "period", "known", "adviser_type"])  # fmt: skip
        c = c.filter(pl.col("period") == period, pl.col("known") <= pl.lit(period).dt.offset_by(f"{LAG}d"))
        c = c.sort("known").unique("filer_cik", keep="last", maintain_order=True)
        f = x.group_by("filer_cik").agg(pl.col("filer_name").first()).sort("filer_cik")
        f = f.join(c.select(pl.col("filer_cik").cast(pl.Int32), "adviser_type"), on="filer_cik", how="left")
        self.period = period
        self.filers = f["filer_cik"].to_numpy()
        self.kind = f["adviser_type"].fill_null("none").to_numpy().astype(str)
        self.index = f["filer_name"].str.contains(BIG).to_numpy()
        self.secs = np.unique(x["security_id"].to_numpy().astype(str))
        self.pos = {s: i for i, s in enumerate(self.secs)}
        i = np.searchsorted(self.filers, x["filer_cik"].to_numpy())
        j = np.searchsorted(self.secs, x["security_id"].to_numpy().astype(str))
        shape = (self.filers.size, self.secs.size)
        self.S = sparse.csr_matrix((x["shares"].to_numpy().astype(float), (i, j)), shape)
        self.V = sparse.csr_matrix((x["value"].to_numpy().astype(float), (i, j)), shape)
        t = np.asarray(self.V.sum(axis=1)).ravel()
        self.W = sparse.diags(1 / np.where(t > 0, t, np.inf)) @ self.V

    def cash(self, sec, dps) -> np.ndarray:
        """Per manager, dollars from ``dps`` a share of the securities ``sec``."""
        v = np.zeros(self.secs.size)
        for s, a in zip(sec, dps, strict=True):
            if s in self.pos:
                v[self.pos[s]] += a
        return self.S @ v

    def spread(self, cash) -> np.ndarray:
        """Per security, the managers' ``cash`` by portfolio weight."""
        return self.W.T @ cash


@lru_cache(maxsize=1)
def periods() -> list:
    p = pl.scan_parquet(SEC / "holdings_13f.parquet").select(pl.col("period").unique()).collect()
    q = [v for v in p["period"].sort().to_list() if v is not None]
    return [v for v in q if (v.month, v.day) in ((3, 31), (6, 30), (9, 30), (12, 31))
            and 2011 <= v.year <= 2021]  # fmt: skip


@lru_cache(maxsize=2)
def book_on(day) -> Book:
    """The last quarter whose 60 days were over before ``day``."""
    return _book(max(p for p in periods() if (day - p).days > LAG))


@lru_cache(maxsize=2)
def _book(p) -> Book:
    return Book(p)


def dividends() -> pl.DataFrame:
    """security_id, ex-date, pay_date, amount a share; declared before the ex-date."""
    raw = pl.read_parquet(config.RAW_DIR / "dividends.parquet",
                          columns=["ticker", "ex_dividend_date", "pay_date", "declaration_date"])  # fmt: skip
    raw = raw.with_columns(pl.col("ex_dividend_date", "pay_date", "declaration_date").cast(pl.String)
                           .str.to_date(strict=False))  # fmt: skip
    raw = raw.unique(["ticker", "ex_dividend_date"], keep="first", maintain_order=True)
    raw = raw.filter(pl.col("declaration_date") < pl.col("ex_dividend_date"))
    p = (prices.scan_research()
         .filter(pl.col("dividend") > 0, pl.col("date").dt.year().is_between(2011, 2021))
         .select("date", "security_id", "ticker", "dividend").collect())  # fmt: skip
    return p.join(raw.rename({"ex_dividend_date": "date"}), on=["ticker", "date"])


def build_dividends() -> None:
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    e = dividends()
    for c, v in (("s_ex", "date"), ("s_pay", "pay_date")):
        q = np.searchsorted(cal, e[v].to_numpy().astype(cal.dtype))  # no date: after the last
        e = e.with_columns(pl.Series(c, q))
    (OUT / "dividend_cash").mkdir(parents=True, exist_ok=True)
    for y in range(2012, 2022):
        out, at = [], np.flatnonzero((cal >= np.datetime64(f"{y}-01-01")) & (cal <= np.datetime64(f"{y}-12-31")))
        for s in at:
            b = book_on(cal[s].astype(object))
            pay, ex = (e.filter(pl.col(c) == int(s)) for c in ("s_pay", "s_ex"))
            c1 = b.cash(pay["security_id"], pay["dividend"])
            fund = (b.kind == "mutual_fund") | b.index
            c2 = b.cash(ex["security_id"], ex["dividend"])
            v = [b.spread(c1), b.spread(c1 * fund), b.spread(c2)]
            k = (v[0] > 0) | (v[2] > 0)
            out.append(pl.DataFrame({"s": np.full(k.sum(), int(s), np.int32), "security_id": b.secs[k],
                                     **{n: a[k].astype(np.float32) for n, a in
                                        zip(("pay", "pay_fund", "ex"), v, strict=True)}}))  # fmt: skip
        x = pl.concat(out)
        write_parquet_atomic(x, OUT / "dividend_cash" / f"{y}.parquet")
        log.info("dividend cash %d: %d rows, %.1fbn paid", y, x.height, x["pay"].sum() / 1e9)


def build_owners() -> None:
    """``r4/owners.parquet``: per quarter and security, dollars held by kind of manager: ``fund``
    (mutual-fund advisers), ``index`` (the three index houses), ``hedge`` (hedge and private funds), ``total``."""
    out = []
    for p in periods():
        b = _book(p)
        if not b.secs.size:
            continue
        m = {"index": b.index, "fund": (b.kind == "mutual_fund") & ~b.index,
             "hedge": np.isin(b.kind, ("hedge_fund", "private_fund")) & ~b.index,
             "total": np.ones(b.filers.size, bool)}  # fmt: skip
        out.append(pl.DataFrame({"period": [p] * b.secs.size, "security_id": b.secs,
                                 **{k: b.V.T @ v.astype(float) for k, v in m.items()}}))  # fmt: skip
    write_parquet_atomic(pl.concat(out), OUT / "owners.parquet")


def ended() -> pl.DataFrame:
    """Takeovers by the target's last session: security, ``s`` (that session), market value at the close
    before it, ``calm`` (deviation of the last 20 daily returns before the last: near zero when the
    terms are cash)."""
    from veyra.clean import delistings

    d = delistings.load().filter(pl.col("class") == "merger", pl.col("last_date").dt.year().is_between(2012, 2021))
    x = pl.concat([
        pl.scan_parquet(r3.R.days_path(y)).filter(pl.col("security_id").is_in(d["security_id"].to_list()))
        .select("security_id", "date", "s", "ret", "mcap").collect() for y in range(2011, 2022)
    ]).sort("security_id", "s")  # fmt: skip
    x = x.group_by("security_id", maintain_order=True).agg(
        pl.col("s").last(), pl.col("mcap").last(), calm=pl.col("ret").slice(-21, 20).std(), last=pl.col("date").last())
    x = x.join(d.select("security_id", "last_date"), on="security_id")
    return x.filter((pl.col("last") - pl.col("last_date")).dt.total_days().abs() <= 5).drop("last").sort("s")


def build_deals() -> None:
    """``r4/deal_cash.parquet``: per takeover and security, dollars its holders (index houses left out)
    would put into it if each spread what it gets for the target over the rest of its portfolio."""
    cal, out = r3.calendar()["date"].to_list(), []
    for t, s, m, c, _ in ended().iter_rows():
        b = book_on(cal[s])
        if t not in b.pos or not m:
            continue
        i = b.pos[t]
        own = np.asarray(b.V[:, i].todense()).ravel() * ~b.index
        whole = np.asarray(b.V.sum(axis=0)).ravel()[i]
        if whole <= 0:
            continue
        v = b.spread(own / whole * min(1.0, whole / m) * m)
        v[i] = 0
        k = np.argsort(-v)[:1500]
        out.append(pl.DataFrame({"s": np.full(k.size, s, np.int32), "target": [t] * k.size, "value": [float(m)] * k.size,
                                 "calm": [c] * k.size, "security_id": b.secs[k], "cash": v[k]}))  # fmt: skip
    x = pl.concat(out)
    write_parquet_atomic(x, OUT / "deal_cash.parquet")
    log.info("deals %d", x["target"].n_unique())


def strangers(target: str, acquirer: str, day) -> float:
    """Share of the target's 13F dollars held by managers who hold none of the acquirer (NaN: unknown)."""
    b = book_on(day)
    if target not in b.pos or acquirer not in b.pos:
        return float("nan")
    t, a = (np.asarray(b.V[:, b.pos[q]].todense()).ravel() for q in (target, acquirer))
    return float(t[a <= 0].sum() / t.sum()) if t.sum() > 0 else float("nan")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    if not (OUT / "dividend_cash" / "2021.parquet").exists():
        build_dividends()
    build_owners()
    build_deals()
