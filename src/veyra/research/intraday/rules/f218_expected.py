"""F218b (round 4, CF38): limit-on-close orders only where forced volume can be foreseen.

Expected auction size, by 15:40, from averages only: the log of the auction's shares over their 20-session
median on the last sessions of the same class (quarterly expiry, other expiry, Russell, MSCI month end,
other month end, plain), the name's own mean shrunk to the class mean, plus 0.3 of its mean of the last 3
sessions; an announced S&P 500 change or the last session before a large dividend counts as its own class.
The cut-off (an expected 2 times normal) was set from how often it is met, before any return."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import calendar as CAL
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import Spec, Variant, partial, ratio
from . import _r4dated as R4
from .f158_sp500_changes import _rows
from .f178_ex_dividend import _ex

CLASSES = ("russell", "quad", "opex", "msci", "month_end")


def _class(dates) -> np.ndarray:
    """0 plain, 1.. the first of ``CLASSES`` that holds."""
    c = CAL.calendar(np.asarray(dates))
    out = np.zeros(len(dates), int)
    for k in range(len(CLASSES), 0, -1):
        out[c[CLASSES[k - 1]].to_numpy()] = k
    return out


@lru_cache(maxsize=2)
def _past(year: int):
    """The three years before: dates, and log auction surprise per name of this year's grid."""
    ids = pl.DataFrame({"security_id": RD.MP.load_year(year, ()).ids}).with_row_index("c")
    parts = [RD._days(y).select("security_id", "date", "close_vol", "close_vol20").join(ids, on="security_id")
             for y in range(year - 3, year) if R.days_path(y).exists()]  # fmt: skip
    x = pl.concat(parts)
    d = np.unique(x["date"].to_numpy().astype("datetime64[D]"))
    out = np.full((d.size, ids.height), np.nan)
    v = ratio(x["close_vol"].cast(pl.Float64).fill_null(np.nan).to_numpy(),
              x["close_vol20"].cast(pl.Float64).fill_null(np.nan).to_numpy())  # fmt: skip
    out[np.searchsorted(d, x["date"].to_numpy().astype("datetime64[D]")), x["c"].to_numpy()] = v
    return d, out


def surprise(D) -> tuple[np.ndarray, np.ndarray, int]:
    """Dates, log surprises of the years before and this one, and the row of the first session."""
    if "_surp" not in D.__dict__:
        d, a = _past(D.year)
        a = np.concatenate([a, ratio(D.after["close_vol"], D.pre["close_vol20"])])
        with np.errstate(invalid="ignore", divide="ignore"):
            a = np.clip(np.where(a > 0, np.log(a), np.nan), -3, 4)
        D.__dict__["_surp"] = np.concatenate([d, D.dates]), a, d.size
    return D.__dict__["_surp"]


def expected(D) -> np.ndarray:
    """(D, N) expected log surprise of the session's closing auction, from earlier sessions."""
    if "_exp" in D.__dict__:
        return D.__dict__["_exp"]
    dates, a, n0 = surprise(D)
    c = _class(dates)
    out = np.zeros((D.D, D.N))
    for i in range(D.D):
        r = n0 + i
        if c[r]:
            past = np.flatnonzero(c[:r] == c[r])[-8:]
            y = a[past]
            m = np.nanmean(y) if np.isfinite(y).any() else 0.0
            n = np.isfinite(y).sum(axis=0)
            own = np.where(n > 0, np.nansum(y, axis=0) / np.maximum(n, 1), m)
            out[i] = (n * own + 3 * m) / (n + 3)
        with np.errstate(invalid="ignore"):
            q = a[max(r - 3, 0) : r]
            k = np.isfinite(q).sum(axis=0)
            out[i] += 0.3 * np.nansum(q, axis=0) / np.maximum(k, 1)
    _, b, _, j, _ = _rows(D)
    ok = (b >= 0) & (b < D.D)
    out[b[ok], j[ok]] = 2.0  # an index change trades at this close
    e = _ex().filter(pl.col("y") >= 0.01, pl.col("k") < pl.col("x"))
    out += 0.2 * R4.mark(D, e["security_id"], e["x"].to_numpy() - 1)
    D.__dict__["_exp"] = out
    return out


TWO = float(np.log(2))


def loc(D, lo=TWO, hi=np.inf, k=1.5, only=None, quiet=True, top=2000):
    """At 15:40, a buy ``k`` normal print gaps (15:40 price to auction, 60 sessions) below the price and a
    sell above, in names whose expected log surprise is in [lo, hi). ``only``: one day class."""
    p = D.price(370)
    g = ratio(D.after["close"], p) - 1
    v = np.sqrt(RD._roll(g * g, 60, 20))
    e = expected(D)
    ok = D.top(top) & np.isfinite(p) & (v > 0) & (e >= lo) & (e < hi) & ~D.early[:, None]
    if only is not None:
        ok &= np.isin(_class(D.dates), [("plain", *CLASSES).index(c) for c in only])[:, None]
    d, j = np.nonzero(ok)
    if quiet:
        no = D.news_count(d, j, 330, 370) == 0
        d, j = d[no], j[no]
    sd = np.repeat([1, -1], d.size)
    d, j = np.tile(d, 2), np.tile(j, 2)
    return D.frame(d, j, 370, sd, limit=p[d, j] * (1 - sd * k * v[d, j]))


def named(D, k=1.5):
    """Announced S&P 500 changes at the last close before them."""
    x = loc(D, lo=-9, k=k)
    _, b, _, j, _ = _rows(D)
    ok = (b >= 0) & (b < D.D)
    w = pl.DataFrame({"session": D.dates[b[ok]], "security_id": D.ids[j[ok]].astype(str)}).unique()
    return x.join(w, on=["session", "security_id"], how="semi")


O = Spec(entry="loc", exit="open", days=1)  # noqa: E741
C = Spec(entry="loc", exit="close", days=1)
VARIANTS = [
    Variant("CF38", "main: expected over 2 times normal, 1.5 gaps, next open", loc, O),
    Variant("CF38", "2.5 gaps", partial(loc, k=2.5), O),
    Variant("CF38", "next close", loc, C),
    Variant("CF38", "expected 1.3 to 2 times", partial(loc, lo=np.log(1.3), hi=TWO), O),
    Variant("CF38", "expected under 1.1 (control), 1.5 gaps", partial(loc, lo=-9, hi=np.log(1.1)), O),
    Variant("CF38", "expected under 1.1 (control), 2.5 gaps", partial(loc, lo=-9, hi=np.log(1.1), k=2.5), O),
    Variant("CF38", "Russell and quarterly expiry", partial(loc, only=("russell", "quad")), O),
    Variant("CF38", "month ends", partial(loc, only=("msci", "month_end")), O),
    Variant("CF38", "plain days, large expected auction", partial(loc, only=("plain",)), O),
    Variant("CF38", "ranks 1-1000", partial(loc, top=1000), O),
    Variant("CF38", "announced S&P 500 changes", named, O),
]  # fmt: skip
