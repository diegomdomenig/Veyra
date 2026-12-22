"""F206c (round 4, CF3): the ex-date pattern in ETFs, whose calendars are published by the sponsors.
Dividends declared before the ex-date only (the declaration date is there for nine in ten)."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, partial
from . import _calx as X
from . import _r4dated as R4

BONDS = ("TLT", "HYG", "LQD")
ALONE = ("SPY", "QQQ", "IWM", "DIA", *BONDS)


@lru_cache(maxsize=1)
def _raw() -> pl.DataFrame:
    x = pl.read_parquet(config.RAW_DIR / "dividends.parquet",
                        columns=["ticker", "ex_dividend_date", "declaration_date"])  # fmt: skip
    x = x.with_columns(pl.col("ex_dividend_date", "declaration_date").cast(pl.String).str.to_date(strict=False))
    return x.filter(pl.col("declaration_date") < pl.col("ex_dividend_date")).unique()


def etfs(D, before=0, side=-1, t=-5, names=None, without=()):
    """ETFs ``before`` sessions before their ex-date (0: on it), hedged with SPY unless they are an index
    or a bond fund."""
    x, use = np.zeros((D.D, D.N)), []
    e = _raw().filter(pl.col("ticker").is_in(list(D.etf)))
    d = R4.nth(e["ex_dividend_date"]) - before - int(X.where(D)[0])
    for k, i in zip(e["ticker"], d.tolist(), strict=True):
        if 0 <= i < D.D and (names is None or k in names) and k not in without:
            x[i, D.etf[k]] = side
            use.append(k)
    f = X.place(D, x, t)
    back = {str(D.ids[j]): k for k, j in D.etf.items()}
    h = [None if back[s] in ALONE else "SPY" for s in f["security_id"].to_list()]
    return f.with_columns(pl.Series("hedge", h, dtype=pl.String))


OC, NIGHT = Spec(entry="moo"), Spec(entry="moc", exit="open", days=1)
eve = partial(etfs, before=1, side=1, t=None)
VARIANTS = [
    Variant("CF3", "main: ETFs, last close with the dividend to the open", eve, NIGHT),
    Variant("CF3", "main: ETFs, ex-day short, open to close", etfs, OC),
    Variant("CF3", "equity funds, night", partial(eve, without=BONDS), NIGHT),
    Variant("CF3", "equity funds, day", partial(etfs, without=BONDS), OC),
    Variant("CF3", "TLT, LQD, HYG, night", partial(eve, names=BONDS), NIGHT),
    Variant("CF3", "TLT, LQD, HYG, day", partial(etfs, names=BONDS), OC),
    Variant("CF3", "a week earlier, night (control)", partial(eve, before=6), NIGHT),
    Variant("CF3", "a week earlier, day (control)", partial(etfs, before=5), OC),
]  # fmt: skip
