"""F217a (round 4: CF5, NE29): employees' shares vest on dates that repeat every year; plan brokers sell part.

The dates come from insiders' Form 4s of a year before: three or more owners with code F (shares withheld
for tax) or three or more with a sale (code S) on one day. Employees of a firm that withholds sell
nothing for tax, those of a firm that sells to cover do: the first are the control the thesis names, though
their employees may still sell what they receive. Everything was filed about a year before the trade."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, partial, sector
from . import _calx as X
from . import _events as E
from . import _more as M
from . import _r4dated as R4


@lru_cache(maxsize=1)
def _days() -> pl.DataFrame:
    """security, day, ``kind`` (``F`` withheld, ``S`` sold, no 10b5-1 plan said), owners, last ``known``."""
    x = (
        pl.scan_parquet(X.SEC / "insider_trades.parquet")
        .filter(pl.col("code").is_in(["F", "S"]), ~pl.col("derivative"), pl.col("trans_date").dt.year().is_between(2010, 2021),
                (pl.col("known") - pl.col("trans_date")).dt.total_days().is_between(0, 30))
        .group_by("issuer_cik", "trans_date", "code")
        .agg(owners=pl.col("owner_cik").n_unique(), known=pl.col("known").max()).filter(pl.col("owners") >= 3).collect()
    )  # fmt: skip
    c = pl.read_parquet(X.SEC / "security_ciks.parquet").select("security_id", "cik", "first", "last")
    x = x.with_columns(cik=pl.col("issuer_cik").str.zfill(10)).join(
        c.with_columns(pl.col("cik").cast(pl.String).str.zfill(10)), on="cik")  # fmt: skip
    x = x.filter(pl.col("trans_date").is_between(pl.col("first"), pl.col("last")))
    f = x.filter(pl.col("code") == "F").select("security_id", "trans_date", w=pl.lit(True))
    x = x.join(f, on=["security_id", "trans_date"], how="left")
    # a sale by three insiders on a day when shares were withheld as well is a withholding firm's
    return x.filter((pl.col("code") == "F") | pl.col("w").is_null()).select(
        "security_id", day="trans_date", kind="code", owners="owners", known="known").unique()  # fmt: skip


def predicted(D, kind="F", twice=False, shift=0) -> np.ndarray:
    """(D, N) the first session on or after the day one year after a vesting day, plus ``shift``; ``twice``:
    two years ago as well (within 3 days)."""
    x = _days().filter(pl.col("kind") == kind)
    if twice:
        y = x.select("security_id", day2=pl.col("day").dt.offset_by("1y"))
        x = x.join(y, on="security_id").filter((pl.col("day") - pl.col("day2")).dt.total_days().abs() <= 3)
        x = x.unique(["security_id", "day"])
    want = x["day"].dt.offset_by("1y")
    return R4.mark(D, x["security_id"], R4.nth(want) + shift)


def pay(D) -> np.ndarray:
    """(D, N) stock compensation of the last four quarters over market value (NaN unknown)."""
    if "_sbc" not in D.__dict__:
        v = M.asof(D, M.fundamental("sbc_ttm", file="fundamentals_ext"), 400)
        with np.errstate(invalid="ignore", divide="ignore"):
            D.__dict__["_sbc"] = v / D.pre["mcap"]
    return D.__dict__["_sbc"]


def vest(D, kind="F", lo=0.0, hi=9.0, twice=False, shift=0, side=-1, t=-5, top=2000):
    """Predicted vesting days, without results on the day or in the last 2 sessions."""
    r = E.mask(D, D.events("release"))
    x = predicted(D, kind, twice, shift) & D.top(top) & ~E.mask(D, E.releases(D)) & ~E.lately(r, 2)
    if lo > 0 or hi < 9:
        with np.errstate(invalid="ignore"):
            x &= (pay(D) >= lo) & (pay(D) < hi)
    return X.place(D, np.where(x, side, 0), t)


P = sector
OC, TWO = Spec(entry="moo"), Spec(entry="moo", exit="close", days=1)
HIGH = {"lo": 0.03}
VARIANTS = [
    Variant("CF5", "main: predicted vest day, stock pay over 3% of value, open to next close", P(partial(vest, **HIGH)), TWO),
    Variant("CF5", "the day alone", P(partial(vest, **HIGH)), OC),
    Variant("CF5", "stock pay 1 to 3%", P(partial(vest, lo=0.01, hi=0.03)), TWO),
    Variant("CF5", "stock pay under 1%", P(partial(vest, hi=0.01)), TWO),
    Variant("CF5", "every predicted day", P(vest), TWO),
    Variant("CF5", "same day in both previous years, over 1%", P(partial(vest, twice=True, lo=0.01)), TWO),
    Variant("CF5", "reversal: from the second close, 3 sessions, over 1%", P(partial(vest, lo=0.01, shift=1, side=1, t=None)), Spec(entry="moc", exit="close", days=3)),
    Variant("CF5", "10 sessions later, over 1% (control)", P(partial(vest, lo=0.01, shift=10)), TWO),
    Variant("NE29", "main: sell-to-cover days, over 1%, open to next close", P(partial(vest, kind="S", lo=0.01)), TWO),
    Variant("NE29", "sell-to-cover, every predicted day", P(partial(vest, kind="S")), TWO),
    Variant("NE29", "withholding firms, over 1% (control)", P(partial(vest, lo=0.01)), TWO),
]  # fmt: skip
