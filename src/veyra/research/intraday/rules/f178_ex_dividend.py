"""F178: dividend seekers buy at the last close with the dividend and leave at the open without it.
Only dividends declared before that last session (``declaration_date``; missing for most of 2012)."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.clean import prices

from . import Spec, Variant, at, partial, sector
from . import _calx as X


@lru_cache(maxsize=1)
def _ex() -> pl.DataFrame:
    """security, ``x`` (session number of the ex-date), ``y`` (over the close before it: the
    ex-day's own close would pick the names that fell), special, ``k`` (number of
    the first session after the declaration)."""
    cols = ["ticker", "ex_dividend_date", "declaration_date", "distribution_type"]
    raw = pl.read_parquet(config.RAW_DIR / "dividends.parquet", columns=cols).with_columns(
        pl.col("ex_dividend_date", "declaration_date").cast(pl.String).str.to_date(strict=False))  # fmt: skip
    raw = raw.drop_nulls("declaration_date").unique(
        ["ticker", "ex_dividend_date"], keep="first", maintain_order=True)  # fmt: skip
    p = (
        prices.scan_research()
        .filter(pl.col("date").dt.year().is_between(2010, 2023))
        .select("date", "security_id", "ticker", "dividend", "close")
        .with_columns(last=pl.col("close").shift(1).over("security_id", order_by="date"))
        .filter(pl.col("dividend") > 0)
        .select("date", "security_id", "ticker", y=pl.col("dividend") / pl.col("last")).collect()
    )  # fmt: skip
    e, s = p.join(raw.rename({"ex_dividend_date": "date"}), on=["ticker", "date"]), X.sessions()
    odd = pl.col("distribution_type").is_in(["special", "irregular", "supplemental"])
    return e.select(
        "security_id", "y", special=odd.fill_null(False),
        x=pl.Series(np.searchsorted(s, e["date"].to_numpy().astype(s.dtype))),
        k=pl.Series(np.searchsorted(s, e["declaration_date"].to_numpy().astype(s.dtype), side="right")),
    )  # fmt: skip


def around(D, before=1, t=None, lo=0.005, hi=9.9, side=1, special=False, top=2000):
    """``before`` sessions before the ex-date (0: on it), dividends with a yield in [lo, hi)."""
    pos, a = X.ids(D), int(X.where(D)[0])
    e = _ex().filter(pl.col("special") == special, pl.col("y") >= lo, pl.col("y") < hi,
                     pl.col("k") <= pl.col("x") - max(before, 1), pl.col("security_id").is_in(list(pos)))  # fmt: skip
    d, j = e["x"].to_numpy() - before - a, np.array([pos[s] for s in e["security_id"]], np.int64)
    ok = (d >= 0) & (d < D.D)
    x = np.zeros((D.D, D.N))
    x[d[ok], j[ok]] = side
    return X.place(D, np.where(D.top(top), x, 0), t)


P = sector
cum, ex = partial(around, t=270), partial(around, before=0, t=-5)
OC = Spec(entry="moo")
VARIANTS = [
    Variant("FL61", "main: last session with the dividend, 14:00 to close", P(cum), Spec()),
    Variant("FL61", "that session, open to close", P(partial(around, t=-5)), OC),
    Variant("FL61", "5 sessions to the last close with it", P(partial(around, before=6)), Spec(entry="moc", exit="close", days=5)),
    Variant("FL61", "14:00 to close, yield over 1%", P(partial(cum, lo=0.01)), Spec()),
    Variant("FL61", "14:00 to close, yield under 0.5% (control)", P(partial(cum, lo=0.0, hi=0.005)), Spec()),
    Variant("FL61", "main: ex-day, open to close", P(ex), OC),
    Variant("FL61", "ex-day, open to 11:00", P(ex), at(90, entry="moo")),
    Variant("FL61", "ex-day, yield over 1%", P(partial(ex, lo=0.01)), OC),
    Variant("FL61", "ex-day, yield under 0.5% (control)", P(partial(ex, lo=0.0, hi=0.005)), OC),
    Variant("FL61", "ex-day, ranks 1-500", P(partial(ex, top=500)), OC),
    Variant("FL61", "special dividends, ex-day", P(partial(ex, special=True)), OC),
    Variant("FL61", "short from the last close to the ex-day open", P(partial(around, side=-1)), Spec(entry="moc", exit="open", days=1), "pays the dividend"),
]  # fmt: skip
