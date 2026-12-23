"""Round 6, F439-F443: what the fund and macro rules share.

Tables of its own (the look-ahead test can't see inside them, so each says when it is known):

- ``ponds``: per session and fund, 21-day dollar volume of its 3x products over the fund's own, sessions before only;
- ``deals``: per session, bond supplements accepted 06:00-10:00, known at 10:05;
- ``report_days``: Wednesdays of the weekly petroleum report, a rule of the calendar.
"""

from datetime import date, timedelta
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_ref as R

from . import Spec
from . import _cross as X

TABLES = R.ROOT.parent / "r6" / "tables"
CLEAN = config.DATA_DIR / "clean"
N = {"hedge": None}
#: funds whose quoted spread was under 2 bp all through 2012-2017 and that trade every minute
CHEAP = ("SPY", "DIA", "QQQ", "IWM", "MDY", "TLT", "LQD", "GLD", "HYG", "IYR", "XLE")
TRIO = ("SPY", "QQQ", "IWM")
TAPE = Spec(exit="minute", at=388, width=2, **N)  # out at the market 15:58-15:59
BELL = Spec(exit="close", width=2, **N)  # the same entry, out in the closing auction


def fund(D, name, x, t, weight=None, **kw):
    """One trade a session in ``name``, the sign of ``x`` (D,); ``weight`` (D,)."""
    out = X.signal(D, name, x, t, **kw)
    if weight is None or not out.height:
        return out
    d = np.flatnonzero(np.nan_to_num(x))
    return out.with_columns(pl.Series("weight", np.asarray(weight, float)[d]))


# ---- 3x products: fund -> (bull, bear)
LEVERED = {"GDX": ("NUGT", "DUST"), "XBI": ("LABU", "LABD"), "XLF": ("FAS", "FAZ"), "SMH": ("SOXL", "SOXS"),
           "IWM": ("TNA", "TZA"), "XLE": ("ERX", "ERY")}  # fmt: skip
PONDS = TABLES / "funds_ponds.parquet"
#: the miners' and energy products went from 3x to 2x after 31 March 2020 (announced by the manager; from memory)
TWOFOLD, CUT = ("GDX", "XLE"), date(2020, 4, 1)


def build_ponds() -> None:
    """``ratio``: (6 x bull + 12 x bear) dollar volume over the fund's own, each the mean of the 21 sessions
    *before* ``date`` (6 and 12: L(L - 1) for L = 3 and -3; 2 and 6 at 2 and -2); ``plain`` without the weights."""
    m = pl.read_parquet(CLEAN / "security_master.parquet")
    use = [t for k, v in LEVERED.items() for t in (k, *v)]
    m = m.filter(pl.col("ticker").is_in(use)).select("security_id", "ticker")
    b = pl.concat([
        pl.scan_parquet(str(CLEAN / "bars" / str(y) / "*.parquet"))
        .filter(pl.col("security_id").is_in(m["security_id"].to_list()))
        .select("security_id", "date", dv=pl.col("close") * pl.col("volume")).collect()
        for y in range(2011, 2022)
    ])  # fmt: skip
    w = b.join(m, on="security_id").group_by("date", "ticker").agg(pl.col("dv").max())
    w = w.pivot(on="ticker", index="date", values="dv").sort("date")
    for t in use:
        if t not in w.columns:
            raise ValueError(f"no daily bars of {t}")
    # a product not listed yet had no volume
    w = w.with_columns(pl.exclude("date").fill_null(0.0)).with_columns(
        pl.exclude("date").rolling_mean(21, min_samples=10).shift(1)
    )
    out = []
    for k, (a, z) in LEVERED.items():
        two = pl.lit(k in TWOFOLD) & (pl.col("date") >= CUT)
        up, down = (
            pl.when(two).then(pl.lit(i)).otherwise(pl.lit(j)) for i, j in ((2.0, 6.0), (6.0, 12.0))
        )
        out.append(w.select("date", fund=pl.lit(k), ratio=(up * pl.col(a) + down * pl.col(z)) / pl.col(k),
                            plain=(pl.col(a) + pl.col(z)) / pl.col(k)))  # fmt: skip
    TABLES.mkdir(parents=True, exist_ok=True)
    pl.concat(out).drop_nulls().write_parquet(PONDS)


@lru_cache(maxsize=1)
def _ponds() -> pl.DataFrame:
    x = pl.read_parquet(PONDS).sort("fund", "date")
    # median of all the fund's earlier sessions, at least 120
    med = pl.col("ratio").cumulative_eval(pl.element().median(), min_samples=120)
    return x.with_columns(past=med.shift(1).over("fund"))


def pond(D, name, col="ratio") -> np.ndarray:
    """(D,) the fund's row of :func:`build_ponds`, or ``past``, the median ratio of its earlier sessions."""
    x = _ponds().filter(pl.col("fund") == name)
    v = dict(zip(x["date"].to_list(), x[col].to_list(), strict=True))
    y = [v.get(d.astype(object)) for d in D.dates.astype("datetime64[D]")]
    return np.array([np.nan if a is None else a for a in y])


# ---- bond deals of the morning
DEALS = TABLES / "funds_deals.parquet"
SUPPLEMENTS = ("424B2", "424B3", "424B5")


def build_deals() -> None:
    """``n``: supplements accepted 06:00-10:00 New York time by filers that had filed a term sheet (FWP) on the
    day of a supplement at least once *before*, had at most 40 filings of each form in the 365 days before,
    and no term sheet in the four days before (yesterday's deal, filed late). Everything is dated before 10:00."""
    f = (
        pl.scan_parquet(CLEAN / "sec" / "filings.parquet")
        .filter(pl.col("form").is_in([*SUPPLEMENTS, "FWP"]) & pl.col("accepted").is_not_null()
                & pl.col("filed").is_between(date(2009, 1, 1), date(2021, 12, 31)))
        .select("cik", "accn", "form", et=pl.col("accepted").dt.convert_time_zone("America/New_York"))
        .unique(["cik", "accn"]).collect()
    )  # fmt: skip
    f = f.with_columns(d=pl.col("et").dt.date(), m=pl.col("et").dt.hour().cast(pl.Int32) * 60 + pl.col("et").dt.minute())  # fmt: skip
    fwp = f.filter(pl.col("form") == "FWP").select("cik", "d").unique()
    sup = f.filter(pl.col("form").is_in(SUPPLEMENTS))
    both = sup.select("cik", "d").unique().join(fwp, on=["cik", "d"]).group_by("cik").agg(first=pl.col("d").min())  # fmt: skip
    p = sup.filter(pl.col("m").is_between(360, 599)).select("cik", "d").unique()
    p = p.join(both, on="cik").filter(pl.col("first") < pl.col("d"))
    total = f.group_by("cik", "form", "d").agg(k=pl.len()).sort("d")
    total = total.with_columns(pl.col("k").cum_sum().over("cik", "form"))
    p = p.sort("d")
    for form in (*SUPPLEMENTS, "FWP"):  # filings of the 365 days before, today's own left out
        c = total.filter(pl.col("form") == form).select("cik", "d", "k").sort("d")
        q = p.with_columns(a=pl.col("d") - timedelta(days=1), z=pl.col("d") - timedelta(days=366))
        for side in ("a", "z"):
            q = q.join_asof(c.rename({"k": f"k{side}", "d": f"_{side}"}), left_on=side, right_on=f"_{side}",
                            by="cik", check_sortedness=False)  # fmt: skip
        n = pl.col("ka").fill_null(0) - pl.col("kz").fill_null(0)
        p = q.filter(n <= 40).select("cik", "d", "first").sort("d")
    late = pl.concat([fwp.with_columns(d=pl.col("d") + timedelta(days=i)) for i in range(1, 5)])
    p = p.join(late.unique(), on=["cik", "d"], how="anti")
    TABLES.mkdir(parents=True, exist_ok=True)
    p.group_by("d").agg(n=pl.len()).sort("d").write_parquet(DEALS)


def deals(D) -> np.ndarray:
    """(D,) bond supplements of the morning, known at 10:05."""
    x = pl.read_parquet(DEALS)
    v = dict(zip(x["d"].to_list(), x["n"].to_list(), strict=True))
    return np.array([v.get(d.astype(object), 0) for d in D.dates.astype("datetime64[D]")])


# ---- the weekly petroleum report
def _nth(y, m, k):
    """The ``k``-th Monday of a month (-1: the last)."""
    a = [date(y, m, 1) + timedelta(days=i) for i in range(31)]
    a = [q for q in a if q.month == m and q.weekday() == 0]
    return a[k - 1] if k > 0 else a[-1]


@lru_cache(maxsize=16)
def _holidays(y: int) -> frozenset:
    """Federal holidays as observed (Thanksgiving, a Thursday, doesn't matter here)."""
    out = {_nth(y, 1, 3), _nth(y, 2, 3), _nth(y, 5, -1), _nth(y, 9, 1), _nth(y, 10, 2)}
    for a in (date(y, 1, 1), date(y, 7, 4), date(y, 11, 11), date(y, 12, 25), date(y + 1, 1, 1)):
        out.add(a + timedelta(days={5: -1, 6: 1}.get(a.weekday(), 0)))
    return frozenset(out)


def report_days(D) -> tuple[np.ndarray, np.ndarray]:
    """(D,) Wednesdays with the petroleum report at 10:30, and Wednesdays whose report comes a day later
    because Monday, Tuesday or Wednesday is a federal holiday. The agency's own standing rule."""
    on, off = np.zeros(D.D, bool), np.zeros(D.D, bool)
    for i, d in enumerate(D.dates.astype("datetime64[D]")):
        d = d.astype(object)
        if d.weekday() == 2:
            late = any(d - timedelta(days=k) in _holidays(d.year) for k in range(3))
            off[i], on[i] = late, not late
    return on, off


if __name__ == "__main__":
    build_ponds()
    build_deals()
