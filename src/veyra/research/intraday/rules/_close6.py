"""Round 6, F444 to F448 (family "closing"): habits of the last minutes, the spread as a fence, parts of older books.

``fence`` reads a table of its own (the monthly quote sample). A sample of session s is used from the session after s on
and for 100 days; the look-ahead test cannot see that, so it is written once, here."""

import importlib
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday.r3_data import _roll

from . import _night5 as N5
from . import _r4book as B
from . import ratio

LAST = 371  # one minute after the 15:40 decision: the market orders fill 15:41-15:43
K = 45  # sessions of the year before put in front


# --------------------------------------------------------------------------- habits


def late(D, a=370, w=20):
    """(D, N) mean return from minute ``a`` to 16:00 over the last ``w`` sessions, as a sector-relative score cut
    at 3 (positive: usually lifted into the close); ranks 1-1000."""
    key = f"_c6_late_{a}_{w}"
    if key not in D.__dict__:
        c = D.back("close", K)
        r = np.clip(ratio(c[:, 77], c[:, a // 5 - 1]).astype(np.float64) - 1, -0.1, 0.1)
        D.__dict__[key] = B.z(D, _roll(r, w, w // 2)[K:], D.top(1000) & ~D.early[:, None])
    return D.__dict__[key]


def night_habit(D, top=1000):
    """(D, N) mean overnight return of the last 63 sessions, as the same kind of score."""
    return B.z(D, D.trailing("r_on", 63), D.top(top) & ~D.early[:, None])


def night_score(D):
    """(D, N) the seven-part night score of 15:40 (retail marks only where they hold)."""
    return B.add([N5.part(D, k) for k in B.NIGHT])


# --------------------------------------------------------------------------- the fence


@lru_cache(maxsize=1)
def _samples() -> pl.DataFrame:
    """Median quoted half-spread (bp) of 12:00-14:30 per name and sample session."""
    f = config.DATA_DIR / "clean" / "intraday" / "quote_spreads_u2000.parquet"
    return (
        pl.scan_parquet(f)
        .filter(pl.col("session_date") <= pl.date(2021, 12, 31), ~pl.col("is_etf"),
                pl.col("bucket").is_between(30, 59), pl.col("quoted_hs_bps").is_finite())
        .group_by("session_date", "security_id").agg(hs=pl.col("quoted_hs_bps").median().cast(pl.Float64))
        .sort("session_date").collect()
    )  # fmt: skip


def spread(D, n=3, days=100):
    """(D, N) median quoted spread (whole, a return) of the last ``n`` monthly samples before the session, none older
    than ``days``; NaN without a sample."""
    if "_c6_spread" not in D.__dict__:
        x, pos = _samples(), {str(s): i for i, s in enumerate(D.ids)}
        x = x.filter(pl.col("security_id").is_in(list(pos)))
        day = x["session_date"].to_numpy().astype("datetime64[D]")
        s = np.unique(day)
        a = np.full((s.size, D.N), np.nan)
        a[np.searchsorted(s, day), [pos[i] for i in x["security_id"]]] = x["hs"].to_numpy()
        out = np.full((D.D, D.N), np.nan)
        for d, t in enumerate(D.dates.astype("datetime64[D]")):
            k = np.flatnonzero((s < t) & (s >= t - days))[-n:]  # strictly before the session
            if k.size:
                q = a[k]
                c = np.isfinite(q).any(axis=0)
                out[d, c] = np.nanmedian(q[:, c], axis=0) * 2 / 1e4
        D.__dict__["_c6_spread"] = out
    return D.__dict__["_c6_spread"]


def thirds(x, group):
    """(D, N) +1 / 0 / -1: the top, middle and bottom third of the finite ``x`` within the session's ``group``
    (integers, negative: none); 9 where there is no value."""
    out = np.full(x.shape, 9, np.int8)
    for d in range(x.shape[0]):
        for g in np.unique(group[d][group[d] >= 0]):
            j = np.flatnonzero((group[d] == g) & np.isfinite(x[d]))
            if j.size >= 9:
                r = np.argsort(np.argsort(x[d, j], kind="stable"), kind="stable")
                out[d, j] = np.floor(3 * r / j.size).astype(np.int8) - 1
    return out


def fence(D):
    """(D, N) third (+1 dear, -1 cheap, 9 unknown) of the quoted spread over the daily deviation, within nine cells:
    thirds of the deviation x thirds of the dollars of the thinner usual auction, ranks 1-2000."""
    if "_c6_fence" not in D.__dict__:
        ok = D.top(2000)
        one = np.where(ok, 0, -1)
        sig = thirds(np.where(ok, D.pre["sigma"], np.nan), one)
        thin = np.fmin(D.pre["open_vol20"], D.pre["close_vol20"]) * D.pre["pc"]
        dol = thirds(np.where(ok, thin, np.nan), one)
        cell = np.where((sig < 9) & (dol < 9), (sig + 1) * 3 + dol + 1, -1)
        D.__dict__["_c6_fence"] = thirds(
            np.where(ok, ratio(spread(D), D.pre["sigma"]), np.nan), cell
        )
    return D.__dict__["_c6_fence"]


# --------------------------------------------------------------------------- older rules


def variant(module, thesis, name):
    """The variant of an older rule module whose name starts with ``name``."""
    m = importlib.import_module(f"veyra.research.intraday.rules.{module}")
    return next(v for v in m.VARIANTS if v.thesis == thesis and v.name.startswith(name))


def index(D, x):
    """Session and column of the trades ``x``."""
    pos = {s: i for i, s in enumerate(D.ids)}
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    return d, np.array([pos[s] for s in x["security_id"].to_list()], np.int64)


def market(D, unit="day"):
    """(D,) SPY since the open at 15:40 over its daily deviation."""
    s = D.etf["SPY"]
    return D.ret(0, 370)[:, s] / D.pre["sigma"][:, s]
