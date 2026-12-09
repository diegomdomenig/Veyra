"""Dense daily panel of universe members for vectorized research.

Rows are NYSE sessions, columns are the securities that were ever universe members. All
arrays are aligned: ``ret[t, i]`` is security i's total return from the close of session t-1
to the close of session t.

Point in time: ``load(end=...)`` drops every bar after ``end`` before anything is computed,
so a development run cannot see the holdout. Within a run, strategies must use row t only
for decisions taken at the close of session t (see ``backtest``).
"""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date

import numpy as np
import polars as pl

from veyra import universe
from veyra.clean import identity, prices

log = logging.getLogger(__name__)

DEV_START = date(2005, 1, 3)  # first session with a universe (formed 2004-12-31)
DEV_END = date(2021, 12, 31)  # last session of the development period
HOLDOUT_START = date(2022, 1, 3)  # first session of the holdout


@dataclass
class Panel:
    dates: np.ndarray  # (T,) datetime64[D]
    ids: list[str]  # (N,) security_id
    ret: np.ndarray  # (T, N) total return; NaN where the security has no bar
    logp: np.ndarray  # (T, N) log total-return index; NaN where no bar
    dv: np.ndarray  # (T, N) dollar volume; NaN where no bar
    suspect: np.ndarray  # (T, N) bool, ``ret_suspect`` bars
    member: np.ndarray  # (T, N) bool, universe member that session
    primary: np.ndarray  # (T, N) bool, member and the most liquid line of its company
    sic2: np.ndarray  # (T, N) int16, 2-digit SIC as of the formation date; -1 unknown
    cik: list[str | None]  # (N,) latest CIK, to recognise two lines of one company
    formation: np.ndarray  # (T,) bool, session is a universe formation date

    @property
    def T(self) -> int:  # noqa: N802
        return len(self.dates)

    @property
    def N(self) -> int:  # noqa: N802
        return len(self.ids)

    def index(self, d: date) -> int:
        """Row of the last session on or before d."""
        return int(np.searchsorted(self.dates, np.datetime64(d, "D"), side="right")) - 1

    def ticker_of(self) -> dict[str, str]:
        m = identity.load_master().select("security_id", "ticker")
        return dict(m.iter_rows())


def _wide(long: pl.DataFrame, cal: pl.DataFrame, ids: list[str], col: str) -> pl.DataFrame:
    w = long.pivot(on="security_id", index="date", values=col)
    missing = [i for i in ids if i not in w.columns]
    if missing:
        w = w.with_columns([pl.lit(None, dtype=long[col].dtype).alias(i) for i in missing])
    return cal.join(w, on="date", how="left").select(ids)


def load(end: date | None = DEV_END, size: int = universe.SIZE) -> Panel:
    """The panel from the first session through ``end`` (default: the end of the development
    period; ``None`` for all data, which includes the holdout)."""
    cal = identity.load_calendar().select("date")
    if end is not None:
        cal = cal.filter(pl.col("date") <= end)
    first = cal["date"].min()

    u = universe.load(size).filter(pl.col("member"))
    if end is not None:
        u = u.filter(pl.col("effective_start") <= end)
    # One line per company: where two classes of one company are members (GOOG/GOOGL,
    # BRK.A/BRK.B), only the better-ranked one is "primary".
    u = u.with_columns(
        (
            pl.col("cik").is_null()
            | (pl.col("rank") == pl.col("rank").min().over("formation_date", "cik"))
        ).alias("primary"),
        pl.col("sic_code").str.slice(0, 2).cast(pl.Int16, strict=False).fill_null(-1).alias("sic2"),
    )
    ids = sorted(u["security_id"].unique().to_list())
    log.info("panel: %d sessions, %d securities ever members", cal.height, len(ids))

    days = universe.daily(size).filter(pl.col("date").is_between(first, cal["date"].max()))
    mem = days.join(
        u.select("formation_date", "security_id", "primary", "sic2"),
        on=["formation_date", "security_id"],
    ).with_columns(pl.lit(True).alias("member"))

    bars = (
        prices.scan()
        .filter(
            pl.col("security_id").is_in(ids) & pl.col("date").is_between(first, cal["date"].max())
        )
        .select(
            "date",
            "security_id",
            "ret",
            pl.col("tr_index").log().alias("logp"),
            "dollar_volume",
            "ret_suspect",
        )
        .collect()
    )

    def arr(df: pl.DataFrame, col: str, dtype, fill) -> np.ndarray:
        w = _wide(df, cal, ids, col)
        return (
            w.fill_null(fill).to_numpy().astype(dtype)
            if fill is not None
            else w.to_numpy().astype(dtype)
        )

    ret = arr(bars, "ret", np.float64, None)
    logp = arr(bars, "logp", np.float64, None)
    dv = arr(bars, "dollar_volume", np.float64, None)
    suspect = arr(bars, "ret_suspect", bool, False)
    member = arr(mem, "member", bool, False)
    primary = arr(mem, "primary", bool, False)
    sic2 = arr(mem, "sic2", np.int16, -1)

    cik_of = dict(
        u.sort("formation_date").group_by("security_id").agg(pl.col("cik").last()).iter_rows()
    )
    forms = set(u["formation_date"].unique().to_list())
    dates = cal["date"].to_numpy().astype("datetime64[D]")
    formation = np.array([d in forms for d in cal["date"].to_list()])
    return Panel(
        dates=dates,
        ids=ids,
        ret=ret,
        logp=logp,
        dv=dv,
        suspect=suspect,
        member=member,
        primary=primary & member,
        sic2=sic2,
        cik=[cik_of.get(i) for i in ids],
        formation=formation,
    )


def market_return(p: Panel, mask: np.ndarray | None = None) -> np.ndarray:
    """Equal-weighted return of the members held at the previous close: the benchmark for
    beta. Row t is the return earned over session t by the members of session t-1."""
    held = p.member if mask is None else mask
    prev = np.zeros_like(held)
    prev[1:] = held[:-1]
    r = np.where(prev, np.nan_to_num(p.ret), 0.0)
    n = prev.sum(axis=1)
    return np.divide(r.sum(axis=1), n, out=np.zeros(p.T), where=n > 0)


_ARRAYS = ("dates", "ret", "logp", "dv", "suspect", "member", "primary", "sic2", "formation")


def save(p: Panel, path) -> None:
    """Write the panel to an .npz file (for worker processes)."""
    np.savez(
        path,
        **{k: getattr(p, k) for k in _ARRAYS},
        ids=np.array(p.ids),
        cik=np.array(["" if c is None else c for c in p.cik]),
    )


def load_file(path) -> Panel:
    z = np.load(path, allow_pickle=False)
    return Panel(
        **{k: z[k] for k in _ARRAYS},
        ids=[str(i) for i in z["ids"]],
        cik=[str(c) or None for c in z["cik"]],
    )
