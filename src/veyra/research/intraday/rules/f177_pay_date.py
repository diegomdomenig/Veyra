"""F177: on the pay date, reinvested dividends buy the stock."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.clean import prices

from . import Spec, Variant, at, partial


@lru_cache(maxsize=1)
def _paid() -> pl.DataFrame:
    """security_id, pay date, amount over the close before the ex-date, special; only dividends
    declared before their ex-date."""
    raw = pl.read_parquet(
        config.RAW_DIR / "dividends.parquet",
        columns=["ticker", "ex_dividend_date", "pay_date", "declaration_date", "distribution_type"],
    ).with_columns(pl.col("ex_dividend_date", "pay_date", "declaration_date").cast(pl.String)
                   .str.to_date(strict=False))  # fmt: skip
    raw = raw.unique(["ticker", "ex_dividend_date"], keep="first", maintain_order=True)
    raw = raw.filter(pl.col("pay_date") > pl.col("ex_dividend_date"),
                     pl.col("declaration_date") < pl.col("ex_dividend_date"))  # fmt: skip
    p = (prices.scan_research().filter(pl.col("dividend") > 0)
         .select("date", "security_id", "ticker", "dividend", "close").collect())  # fmt: skip
    e = p.join(raw.rename({"ex_dividend_date": "date"}), on=["ticker", "date"])
    return e.select("security_id", "date", "pay_date", y=pl.col("dividend") / pl.col("close"),
                    special=pl.col("distribution_type").is_in(["special", "irregular", "supplemental"]).fill_null(False))  # fmt: skip


def payers(D, lo=0.005, hi=9.9, q=0.0, special=False, side=1, t=-5, sic=None):
    """Names whose dividend is paid this session (or the first session after the pay date), with a
    yield in [lo, hi) and in the top ``q`` of the day's payers."""
    x = _paid().filter(pl.col("special") == special)
    s = np.searchsorted(D.dates, x["pay_date"].to_numpy().astype("datetime64[D]"))
    x = x.with_columns(pl.Series("_d", s)).filter(
        pl.col("_d") < D.D, pl.col("pay_date") > D.dates[0].astype(object) - pl.duration(days=5)
    )
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "_j": np.arange(D.N)})
    x = x.join(pos, on="security_id").unique(["_d", "_j"], keep="last", maintain_order=True)
    if q:
        x = x.filter(pl.col("y").rank("max").over("_d") > (1 - q) * pl.len().over("_d"))
    x = x.filter(pl.col("y") >= lo, pl.col("y") < hi)
    d, j = x["_d"].to_numpy(), x["_j"].to_numpy()
    ok = D.top(2000)[d, j]
    if sic is not None:
        ok &= np.isin(D.pre["sic2"][d, j], sic)
    d, j = d[ok], j[ok]
    return D.frame(
        d, j, t, np.full(d.size, side), hedge=D.sector_names(d, j), y=x["y"].to_numpy()[ok] * 1e4
    )


OC = Spec(entry="moo")
top = partial(payers, q=0.2)
DRIP = (49, 60, 20, 21, 28)
VARIANTS = [
    Variant("FL59", "main: top fifth by yield, open to close", top, OC),
    Variant("FL59", "open to 11:00", top, at(90, entry="moo")),
    Variant("FL59", "yield 0.5-1%, open to close", partial(payers, hi=0.01), OC),
    Variant("FL59", "yield over 1%, open to close", partial(payers, lo=0.01), OC),
    Variant("FL59", "yield under 0.5% (control)", partial(payers, lo=0, hi=0.005), OC),
    Variant("FL59", "utilities, banks, staples over 0.5%", partial(payers, sic=DRIP), OC),
    Variant("FL59", "special dividends", partial(payers, special=True), OC),
    Variant("FL59", "reversal: short at the close, 2 sessions", partial(top, side=-1, t=375), Spec(entry="moc", exit="close", days=2)),
]  # fmt: skip
