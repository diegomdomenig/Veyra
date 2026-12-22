"""What the F214, F222, F224, F226 and F227 rules share: the events of ``r4_features`` and ``r4_ft_text`` (put
into ``Data.ev`` when a year is loaded, so the look-ahead test scrambles them) and how fast a name
has priced its past events."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r4_features as RF

from . import _more as M
from . import ratio

ROOT = RF.ROOT


def _add(D):
    if D.ev is None:
        return
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    day = pl.DataFrame({"session": D.dates, "d": np.arange(D.D)})
    parts = [D.ev]
    for f in sorted(ROOT.glob("ft_ev_*.parquet")):
        e = pl.scan_parquet(f).filter(pl.col("session").dt.year() == D.year).collect()
        e = e.join(pos, on="security_id").join(day, on="session")
        parts.append(e.select(*[pl.col(c).cast(t) for c, t in D.ev.schema.items()]))
    D.ev = pl.concat(parts).sort("d", "t", "j", "kind", "ref")


RD.MORE.append(_add)  # after ``_more``, which adds the columns x and y


@lru_cache(maxsize=8)
def table(name: str) -> pl.DataFrame:
    return pl.read_parquet(ROOT / f"ft_{name}.parquet")


def slot(lo: float, hi: float) -> pl.Expr:
    """Known between ``lo`` and ``hi`` o'clock of an earlier day."""
    m = pl.col("t") + 570
    return (m < 0) & (m.mod(1440) > lo * 60) & (m.mod(1440) <= hi * 60 + 1)


# --------------------------------------------------------------------------- how fast a name digests


@lru_cache(maxsize=1)
def _speed_table() -> pl.DataFrame:
    """After each session with an event: sums over the name's last 20 of what came after the first hour, in
    the direction of the first hour's move, and of that move's size (daily volatilities, cut at 3)."""
    x = table("digest").filter(pl.col("kind").is_in(["story", "8-K", "release", "rating"]))
    x = x.sort("security_id", "session", "t").unique(
        ["security_id", "session"], keep="first", maintain_order=True
    )
    a, b = pl.col("a").clip(-3, 3), pl.col("b").clip(-3, 3)
    x = x.drop_nulls(["a", "b"]).filter(pl.col("a").abs() >= 0.5)
    x = x.select("security_id", day="session", num=a.sign() * b, den=a.abs())
    r = {c: pl.col(c).rolling_sum(20, min_samples=8).over("security_id") for c in ("num", "den")}
    return x.with_columns(**r).drop_nulls()


def speed(D, prior: float = 10.0) -> np.ndarray:
    """(D, N) later move per unit of first-hour move over the name's last 20 events (at least 8) before
    the session, drawn towards the average of its liquidity group (``prior`` events' weight)."""
    if "_speed" not in D.__dict__:
        x = _speed_table()
        n, q = (M.asof(D, x.select("security_id", "day", value=c), 800) for c in ("num", "den"))
        g = tier(D)
        out = np.full(n.shape, np.nan)
        for k in range(4):
            on = (g == k) & np.isfinite(n)
            m = ratio(np.where(on, n, 0).sum(axis=1), np.where(on, q, 0).sum(axis=1))[:, None]
            out = np.where(on, ratio(n + prior * m, q + prior), out)
        D.__dict__["_speed"] = out
    return D.__dict__["_speed"]


def tier(D) -> np.ndarray:
    """(D, N) liquidity group of members: ranks in steps of 500, -1 for others."""
    r = D.pre["rank"]
    return np.where(D.pre["member"] & (r >= 0), np.minimum(r // 500, 3), -1).astype(int)


def thirds(D, x: np.ndarray, cuts=(1 / 3, 2 / 3)) -> np.ndarray:
    """(D, N) -1 / 0 / +1: lowest, middle, highest part of ``x`` among names of the same liquidity group
    that session (NaN: 0)."""
    g, out = tier(D), np.zeros(x.shape, np.int8)
    for k in range(4):
        y = np.where((g == k) & np.isfinite(x), x, np.nan)
        few = np.isfinite(y).sum(axis=1) < 30
        y[few] = 0.0
        lo, hi = np.nanquantile(y, cuts, axis=1)[:, :, None]
        with np.errstate(invalid="ignore"):
            out = np.where(
                (y <= lo) & ~few[:, None], -1, np.where((y >= hi) & ~few[:, None], 1, out)
            )
    return np.where(np.isfinite(x) & (g >= 0), out, 0)


def cheap(D) -> np.ndarray:
    """(D, N) the cheap list of ``price_flow.md``: ranks 1-600, $20-300."""
    p = D.pre["pc"]
    with np.errstate(invalid="ignore"):
        return D.top(600) & (p >= 20) & (p <= 300)


def night_beta(D, w: int = 120) -> np.ndarray:
    """(D, N) slope of the name's overnight returns on SPY's over the ``w`` sessions before (at least half),
    a quarter of the way to 1, within 0.2-3."""
    if "_nbeta" not in D.__dict__:
        from . import _levels as L

        x = np.clip(L.hist(D, "r_on", w), -0.1, 0.1)
        m = x[:, [D.etf["SPY"]]]
        ok = np.isfinite(x) & np.isfinite(m)
        x, m = np.where(ok, x, 0), np.where(ok, m, 0)

        def roll(q):
            c = np.concatenate([np.zeros((1, q.shape[1])), np.cumsum(q, axis=0)])
            return c[w:-1] - c[: -w - 1]

        n, sx, sm, xy, mm = (roll(q) for q in (ok.astype(float), x, m, x * m, m * m))
        b = ratio(xy - ratio(sx * sm, n), mm - ratio(sm * sm, n))
        b = np.where((n >= w // 2) & np.isfinite(b), b, 1.0)
        D.__dict__["_nbeta"] = np.clip(0.75 * b + 0.25, 0.2, 3.0)
    return D.__dict__["_nbeta"]


def day_beta(D) -> np.ndarray:
    """(D, N) beta to the sector ETF (to SPY where a name has none), within 0.2-3."""
    b = np.where(D.sector >= 0, D.pre["beta_sec"], D.pre["beta"])
    return np.clip(np.nan_to_num(b, nan=1.0), 0.2, 3.0)


def calendar_day(D, day: np.ndarray) -> np.ndarray:
    """Session numbers of ``r3.calendar`` for dates (the first session on or after each)."""
    cal = M.r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    return np.searchsorted(cal, day.astype("datetime64[D]"))


def place(D, ids, s, lag=0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Rows of events on session numbers ``s`` moved ``lag`` sessions: (row, d, j) of those on this year's grid."""
    pos = {k: i for i, k in enumerate(D.ids)}
    j = np.array([pos.get(k, -1) for k in ids], np.int64)
    d = np.asarray(s) + lag - M.number(D)[0, 0]
    i = np.flatnonzero((j >= 0) & (d >= 0) & (d < D.D))
    return i, d[i], j[i]
