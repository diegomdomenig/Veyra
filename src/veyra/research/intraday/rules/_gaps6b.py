"""Round 6, F458: who owns, who lends and who trades a name, the first minutes' orders by kind, and companies that
sell their own shares at the market. Everything is known before the open unless a docstring says otherwise.

Tables read from outside ``Data``, each by a public date strictly before the session: ``gaps6b_holders`` (13F,
61 days after the quarter's end), fails to deliver by publication, prospectus supplements by filing date."""

from datetime import date
from functools import lru_cache

import numpy as np
import polars as pl
from scipy.stats import rankdata

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3

from . import _events as E
from . import _levels as L
from . import _more as M
from . import _open6 as O
from . import _r4f as R4
from . import _r4flow as RF  # noqa: F401 - retail trade counts in D.flow
from . import ratio
from .f77_retail_theme import retail_share
from .f224_borrow import failing

SEC = config.DATA_DIR / "clean" / "sec"
HOLDERS = r3.R.ROOT.parent / "r6" / "tables" / "gaps6b_holders.parquet"
SIZES = ((0, 200), (200, 500), (500, 1000), (1000, 1500))


def build_holders(last: int = config.RESEARCH_END.year) -> None:
    """``HOLDERS``: (security_id, ``day``, ``value``): 13F managers that report shares of a name for a quarter, counted
    once each, from filings public within 60 days; ``day`` is the 61st."""
    if last > config.RESEARCH_END.year:
        raise PermissionError("2012-2023 only")
    text, xml = SEC / "13f_text" / "holdings_13f_text.parquet", SEC / "holdings_13f.parquet"
    out = []
    for y in range(2011, last + 1):
        for m, d in ((3, 31), (6, 30), (9, 30), (12, 31)):
            q = date(y, m, d)
            x = pl.scan_parquet(text if q <= date(2013, 3, 31) else xml).filter(
                pl.col("period") == q, pl.col("known") <= pl.lit(q).dt.offset_by("60d"), pl.col("put_call").is_null(),
                pl.col("sh_prn") == "SH", ~pl.col("suspect").fill_null(False), pl.col("security_id").is_not_null())  # fmt: skip
            x = x.group_by("security_id").agg(value=pl.col("filer_cik").n_unique().cast(pl.Float64))
            out.append(
                x.with_columns(day=pl.lit(q).dt.offset_by("61d")).collect(engine="streaming")
            )
    HOLDERS.parent.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(
        pl.concat(out).select("security_id", "day", "value").sort("day", "security_id"), HOLDERS
    )


def inside(D, x) -> np.ndarray:
    """(D, N) place of ``x`` among the names of its size group (ranks 1-200, 201-500, 501-1000, 1001-1500) that have it,
    0 to 1, ties at their mean; NaN stays."""
    out = np.full(x.shape, np.nan)
    for lo, hi in SIZES:
        ok = D.top(hi, lo) & np.isfinite(x)
        for d in range(D.D):
            q = np.flatnonzero(ok[d])
            if q.size > 1:
                out[d, q] = (rankdata(x[d, q]) - 1) / (q.size - 1)
    return out


def marks(D) -> dict[str, np.ndarray]:
    """ST-02's marks as places inside the size group, high always the household side: ``m_retail`` retail share of 20
    sessions; ``m_few`` few 13F holders; ``m_small`` a small share held by them; ``m_turn`` dollar volume over market
    value; ``m_fail`` fails to deliver over shares; ``m_short`` short share of off-exchange volume. NaN: unknown."""
    if "_g6b_marks" not in D.__dict__:
        known = np.isfinite(D.pre["mcap"])
        r = np.where(D.retail_ok, retail_share(D), np.nan)
        D.__dict__["_g6b_marks"] = {
            "m_retail": inside(D, r),
            "m_few": inside(D, -M.asof(D, pl.read_parquet(HOLDERS), 200)),
            "m_small": inside(D, -M.asof(D, R4.table("holders"), 200)),
            "m_turn": inside(D, ratio(D.pre["adv"], D.pre["mcap"])),
            "m_fail": inside(D, np.where(known, failing(D), np.nan)),
            "m_short": inside(D, L.short_volume(D, 20)[0]),
        }
    return D.__dict__["_g6b_marks"]


def crowd(D) -> np.ndarray:
    """(D, N) F453's class: place of the retail share of 20 sessions among ranks 1-2000; NaN where the marks fail."""
    if "_g6b_crowd" not in D.__dict__:
        x = L.pct_rank(np.where(D.top(2000), retail_share(D), np.nan))
        D.__dict__["_g6b_crowd"] = np.where(D.retail_ok, x, np.nan)
    return D.__dict__["_g6b_crowd"]


def third(x, c) -> np.ndarray:
    """Whether the place ``x`` lies in third ``c`` (0 lowest, 2 highest)."""
    with np.errstate(invalid="ignore"):
        return (x >= c / 3) & ((x < (c + 1) / 3) if c < 2 else True)


def first_ten(D) -> dict[str, np.ndarray]:
    """Known at 09:40, buckets 09:30-09:40, auctions not in: ``flow`` retail shares bought less sold over their sum,
    ``rest`` the same of all other signed volume, ``prints`` the number of retail trades."""
    a, b, s, t = (
        np.nansum(np.asarray(D.flow[k][:, :2]), axis=1, dtype=np.float64)
        for k in ("rbuy", "rsell", "buy", "sell")
    )
    n = np.nansum(np.asarray(D.flow["rn"][:, :2]), axis=1, dtype=np.float64)
    p, q = np.maximum(s - a, 0), np.maximum(t - b, 0)
    return {"flow": ratio(a - b, a + b), "rest": ratio(p - q, p + q), "prints": n}


def takeover(D) -> np.ndarray:
    """(D, N) a takeover story in the 20 sessions before or since the last close, or a price that hangs on a bid."""
    e = D.events("story").filter(pl.col("tag") == "m&a")
    now = E.mask(D, e.filter(pl.col("t") <= -5))
    return now | E.lately(E.mask(D, e), 20) | O.pinned(D, "deal")[0]


# ---------------------------------------------------------------------- at-the-market programmes (BL-03)


@lru_cache(maxsize=1)
def _programmes() -> pl.DataFrame:
    """Prospectus supplements (424B5) of companies for sales into the market over time: security, filing date."""
    a = pl.read_parquet(r3.R.ROOT.parent / "r4" / "offer_prices.parquet").filter("atm")
    e = pl.scan_parquet(SEC / "events.parquet").filter(
        (pl.col("event_type") == "offering") & (pl.col("form") == "424B5") & ~pl.col("note_program").fill_null(False)
        & ~pl.col("amendment").fill_null(False) & (pl.col("known") < date(2022, 1, 1)))  # fmt: skip
    e = e.select("security_id", "accn", "known").collect().join(a.select("accn"), on="accn")
    return e.select("security_id", "known").unique().sort("security_id", "known")


def programme(D, w: int = 90, free: int = 365) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(D, N) three arrays: days since the last such filing (NaN over ``w``); whether that name had none in the ``free``
    days before it; days until the next one (NaN over ``w``, and within ``free`` days after an earlier one). The last
    looks ahead on purpose: it chooses the control days and can't be traded."""
    x = _programmes()
    if D.year < 2018:
        x = x.filter(pl.col("known") < date(2018, 1, 1))
    since, first, ahead = (np.full((D.D, D.N), np.nan) for _ in range(3))
    pos, day = {s: i for i, s in enumerate(D.ids)}, D.dates.astype("datetime64[D]")
    for (s,), g in x.group_by("security_id", maintain_order=True):
        if s not in pos:
            continue
        k, j = np.sort(g["known"].to_numpy().astype("datetime64[D]")), pos[s]
        i = np.searchsorted(k, day)  # filings before the session
        gone = np.where(i > 0, (day - k[np.maximum(i - 1, 0)]).astype(int), 10**6)
        left = np.where(
            i < k.size, (k[np.minimum(i, k.size - 1)] - day).astype(int), 10**6
        )  # 0: that day
        prev = np.concatenate([[10**6], np.diff(k).astype(int)])
        on = gone <= w
        since[on, j], first[on, j] = gone[on], prev[np.maximum(i - 1, 0)][on] > free
        off = (left > 0) & (left <= w) & (gone > free)
        ahead[off, j] = left[off]
    return since, first, ahead


if __name__ == "__main__":
    build_holders()
