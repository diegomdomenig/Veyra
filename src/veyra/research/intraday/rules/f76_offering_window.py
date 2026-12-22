"""F76: an offering by one company shows that the window is open; its cash-hungry peers may follow."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import Spec, Variant, partial, ratio
from . import _cross as X
from . import _events as E


@lru_cache(maxsize=1)
def _shelves() -> pl.DataFrame:
    return pl.scan_parquet(X.SEC / "events.parquet").filter(
        (pl.col("event_type") == "shelf_registration") & (pl.col("known") < X.END) & pl.col("security_id").is_not_null()
    ).select("security_id", "known").unique().collect()  # fmt: skip


def shelf(D):
    """(D, N) a shelf registration public before the session, in the last three years."""
    x = _shelves().join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    k, j = x["known"].to_numpy().astype(D.dates.dtype), x["j"].to_numpy()
    out = np.zeros((D.D, D.N), bool)
    a = np.searchsorted(D.dates, k, side="right")
    b = np.searchsorted(D.dates, k + np.timedelta64(1096, "D"))
    for i in np.flatnonzero(a < b):
        out[a[i] : b[i], j[i]] = True
    return out


def warn(D, runway=4.0, least=1, back=1, warm=True, side=-1, t=370):
    """At 15:40 of the first session that can see a company's offering prospectus: names of its three-digit industry
    without one of their own in the last 5 sessions, with a shelf and cash for under ``runway`` quarters (None: any),
    sold short if the sector ETF is up over 20 sessions (``warm``; False: down). ``least`` offerings by different
    companies in the last ``back`` sessions."""
    e = D.events("offering").filter(pl.col("t") <= t)
    f = E.mask(D, e)
    late = E.mask(D, D.events("offering").filter(pl.col("t") > t))  # seen the next session
    f[1:] |= late[:-1]
    f &= D.pre["member"]
    sic3 = np.where(D.pre["sic"] > 0, D.pre["sic"] // 10, -1)
    c = np.concatenate([np.zeros((1, D.N)), np.cumsum(f, axis=0)])
    i = np.arange(D.D) + 1
    recent = (c[i] - c[np.maximum(i - back, 0)] > 0) & D.pre["member"]
    own = c[i] - c[np.maximum(i - 5, 0)] > 0
    ok = D.top(2000) & ~own & shelf(D)
    if runway is not None:
        burn = -statement4(D)
        with np.errstate(invalid="ignore"):
            ok &= (burn > 0) & (X.statement(D, "cash") < runway * burn)
    up = X.past_sum(D, 0, 20)
    bio = X.sic_in(D, (2833, 2836), 8731)
    s = np.where(bio, D.etf["XBI"], np.where(D.sector >= 0, D.sector, D.etf["SPY"]))
    trend = np.take_along_axis(up, s, axis=1)
    with np.errstate(invalid="ignore"):
        ok &= (trend > 0) == warm
    x = np.zeros((D.D, D.N), bool)
    for d in np.flatnonzero(f.any(axis=1)):
        n = np.bincount(sic3[d][recent[d] & (sic3[d] >= 0)], minlength=1000)
        new = np.bincount(sic3[d][f[d] & (sic3[d] >= 0)], minlength=1000)
        x[d] = ok[d] & (sic3[d] >= 0) & ((n >= least) & (new > 0))[np.maximum(sic3[d], 0)]
    d, j = np.nonzero(x)
    name = {v: k for k, v in D.etf.items()}
    return D.frame(
        d, j, t, np.full(d.size, side), hedge=np.array([name[q] for q in s[d, j]], dtype="U5")
    )


def statement4(D):
    """(D, N) operating cash flow a quarter, over the last four."""
    return ratio(X.statement(D, "cfo_ttm"), 4)


def M(n):
    return Spec(entry="moc", exit="close", days=n)


VARIANTS = [
    Variant("LL49", "main: under 4 quarters of cash, 5 sessions", warn, M(5)),
    Variant("LL49", "2 sessions", warn, M(2)),
    Variant("LL49", "10 sessions", warn, M(10)),
    Variant(
        "LL49",
        "two offerings in the industry within 5 sessions",
        partial(warn, least=2, back=5),
        M(5),
    ),
    Variant("LL49", "any amount of cash", partial(warn, runway=None), M(5)),
    Variant("LL49", "sector down over 20 sessions (control)", partial(warn, warm=False), M(5)),
]
