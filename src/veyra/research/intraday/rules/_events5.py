"""What F307 reads besides ``Data``: the dividend calendar, how much each dividend's reinvestment
order weighs, how the stock's own pay-date auctions behaved, and what private investors bought.

``build()`` writes under ``r5/tables``, for 2011 to 2023:

- ``dividends.parquet``: regular dividends with a pay date. ``x`` / ``p``: session numbers of the
  ex-date and the pay date (the first session on or after it), ``y``: over the ex-day's close,
  ``k``: the first session after the vendor's ``declaration_date`` (null: not given; most of 2012);
  ``extra``: log volume of the pay date's opening auction over the name's 20-day mean, less the
  average member that day; ``past4``: the mean ``extra`` of the four pay dates before; ``known``:
  the last of ``k``, the session after the ex-date and the session after the pay date before. A rule
  must enter at ``known`` or later;
- ``dose_cuts.parquet``: per year the median dose of the payers of the year **before**.
"""

import logging
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.clean import prices
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import trades as TR
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _calx as X
from . import _events as E
from . import _levels as L
from . import _r4dated as R4
from . import ratio
from .f77_retail_theme import retail_share

log = logging.getLogger(__name__)
OUT = R.ROOT.parent / "r5" / "tables"
YEARS = range(2011, config.RESEARCH_END.year + 1)
ODD = ["special", "irregular", "supplemental"]


@lru_cache(maxsize=1)
def dividends() -> pl.DataFrame:
    return pl.read_parquet(OUT / "dividends.parquet")


def cut(year: int) -> float:
    c = pl.read_parquet(OUT / "dose_cuts.parquet").filter(pl.col("year") == year)
    return float(c["median"][0])


def dose(D, y) -> np.ndarray:
    """(D, N) usual opening auctions that the reinvested dividends might fill."""
    with np.errstate(all="ignore"):
        return y * D.pre["mcap"] * retail_share(D) / (D.pre["open_vol20"] * D.pre["ref"])


def _daily(D, f: str, w: int) -> np.ndarray:
    now = np.nansum(np.asarray(D.flow[f]), axis=1, dtype=np.float64)
    return np.concatenate([np.nan_to_num(RD._flow_tail(D.year, f, 0, 78, w)), now])


def hunters(D, w: int = 5) -> np.ndarray:
    """(D, N) net retail buying of the previous ``w`` sessions over the retail volume of the 20
    before them."""
    if "_hunters" not in D.__dict__:
        b, s = _daily(D, "rbuy", 30), _daily(D, "rsell", 30)
        net, tot = RD._roll(b - s, w, 1), RD._roll(b + s, 20, 10)
        tot = np.concatenate([np.full((w, D.N), np.nan), tot[:-w]])
        D.__dict__["_hunters"] = ratio(net[-D.D :], tot[-D.D :])
    return D.__dict__["_hunters"]


def bought(D, ok: bool = True) -> np.ndarray:
    """(D, N) rank of :func:`hunters` among the members, 0..1. ``ok``: only names whose retail
    marks can be trusted and that weren't under Rule 201 in those five sessions."""
    use = D.top(2000)
    if ok:
        low = np.asarray(D.pre["ssr_prev"]).astype(bool)
        use = use & D.retail_ok & ~low & ~E.lately(low, 5)
    return L.pct_rank(np.where(use, hunters(D), np.nan))


def _median_2011(e: pl.DataFrame, year: int = 2011) -> float:
    """The year before the 5-minute grids begin: the retail share from the daily trade table. No
    declaration dates exist then; the cut-off needs none."""
    r = (TR.scan([year - 1, year]).select("security_id", date="session_date", r="retail_volume_share")
         .collect().unique(["security_id", "date"]).sort("security_id", "date"))  # fmt: skip
    past = pl.col("r").cast(pl.Float64).rolling_mean(20, min_samples=10).shift(1)
    r = r.with_columns(past.over("security_id"))
    d = pl.read_parquet(R.days_path(year)).filter("member").join(r, on=["security_id", "date"])
    d = d.with_columns(p=pl.col("s").cast(pl.Int64)).join(
        e.select("security_id", "p", "y"), on=["security_id", "p"]
    )
    g = d.filter(pl.col("y") >= 0.0025).select(
        g=pl.col("y") * pl.col("mcap") * pl.col("r") / (pl.col("open_vol20") * pl.col("ref")))["g"]  # fmt: skip
    g = g.filter(g.is_finite())
    log.info("%d by the daily table: %.2f of %d", year, g.median(), g.len())
    return float(g.median())


def build(doses=YEARS[1:-1]) -> None:
    """``doses``: the payer years whose median dose is the next year's cut."""
    cols = ["ticker", "ex_dividend_date", "pay_date", "declaration_date", "distribution_type",
            "frequency"]  # fmt: skip
    raw = pl.read_parquet(config.RAW_DIR / "dividends.parquet", columns=cols).with_columns(
        pl.col(cols[1:4]).cast(pl.String).str.to_date(strict=False))  # fmt: skip
    raw = raw.unique(["ticker", "ex_dividend_date"], keep="first", maintain_order=True)
    p = (prices.scan_research()
         .filter(pl.col("dividend") > 0, pl.col("date").dt.year().is_between(YEARS[0], YEARS[-1]))
         .select("date", "security_id", "ticker", "dividend", "close").collect())  # fmt: skip
    e = p.join(raw.rename({"ex_dividend_date": "date"}), on=["ticker", "date"]).filter(
        pl.col("pay_date") > pl.col("date"),
        ~pl.col("distribution_type").is_in(ODD).fill_null(False),
    )
    s = X.sessions()
    said = e["declaration_date"].to_numpy().astype(s.dtype)
    k = np.where(np.isnat(said), -1, np.searchsorted(s, said, side="right"))
    e = e.select(
        "security_id", "frequency", "date", "pay_date", "declaration_date",
        y=pl.col("dividend") / pl.col("close"),
        x=pl.Series(R4.nth(e["date"])), p=pl.Series(R4.nth(e["pay_date"])), k=pl.Series(k),
    ).with_columns(k=pl.when(pl.col("k") >= 0).then("k"))  # fmt: skip
    v = pl.concat([pl.read_parquet(R.days_path(y), columns=["security_id", "s", "member", "open_vol", "open_vol20"])
                   for y in YEARS]).filter("member")  # fmt: skip
    v = v.with_columns(extra=(pl.col("open_vol") / pl.col("open_vol20")).log())
    v = v.with_columns(pl.when(pl.col("extra").is_finite()).then("extra"))
    v = v.with_columns(extra=pl.col("extra") - pl.col("extra").mean().over("s"))
    e = e.join(v.select("security_id", p=pl.col("s").cast(pl.Int64), extra="extra"),
               on=["security_id", "p"], how="left").sort("security_id", "p", "x")  # fmt: skip
    e = e.unique(["security_id", "p"], keep="last", maintain_order=True)
    old = pl.concat_list([pl.col("extra").shift(i).over("security_id") for i in (1, 2, 3, 4)])
    e = e.with_columns(
        past4=pl.when(old.list.drop_nulls().list.len() >= 2).then(old.list.mean()),
        known=pl.max_horizontal(
            "k", pl.col("x") + 1, pl.col("p").shift(1).over("security_id") + 1),
    )  # fmt: skip
    OUT.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(e, OUT / "dividends.parquet")
    log.info("dividends %d", e.height)
    rows = [{"year": 2012, "median": _median_2011(e), "n": 0}]
    for y in doses:
        D = RD.load(y, news=False)
        m = R4.mark(D, e["security_id"], e["p"].to_numpy(), e["y"].to_numpy())
        with np.errstate(invalid="ignore"):
            g = dose(D, m)[(m >= 0.0025) & D.top(2000)]
        g = g[np.isfinite(g)]
        rows.append({"year": y + 1, "median": float(np.median(g)), "n": g.size})
        log.info("%s", rows[-1])
        del D
    _median_2011(e, 2012)  # logged: how the two ways of measuring compare
    write_parquet_atomic(pl.DataFrame(rows), OUT / "dose_cuts.parquet")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    build()
