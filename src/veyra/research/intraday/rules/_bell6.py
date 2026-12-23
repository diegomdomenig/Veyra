"""Round 6, F462: orders that waited for the opening bell.

*Waiting orders* w = ``op_n`` - ``op1_n`` / 2: small off-exchange prints at exactly the price of the stock's own opening auction, in the five minutes
from it, less what stands there by chance (the control counts two prices). Usable from 2014: odd lots reach the tape on 9 December 2013.
*Queue* q = w over the name's own habit, the median of the 60 sessions before (at least 20 of them), not under 1.
*Cleaning:* a morning whose tickets average under 20 shares and under $1,000 is an automatic adviser's: missing, never zero, in the habit too. If more
than 60 names without news have a surge (w at least 10 and 4 times the habit) that is known by the entry minute, the morning is missing for all.

**Clock.** ``bell6_queue_<year>`` is a table of our own, so the look-ahead test can't see when its rows are known. ``n``, ``n1``, ``vol``, ``big`` close five
minutes after the stock's own auction: ``queue`` gives them only from ``open_t`` + 6 on. ``ob``, ``os`` are odd-lot tickets of 09:30-15:40 without
14:00-14:05 (a daily batch, 2014 to early 2016): ``lean`` is for decisions at 15:40 or later. Flows only, no return in the table.
``python -m veyra.research.intraday.rules._bell6 2017`` builds it up to that year (2023 at the most)."""

import sys
import warnings

import numpy as np
import polars as pl

from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import retail_prints as RP
from veyra.intraday import trades as TR
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _levels as L
from . import _open6_retail as O  # number of retail tickets by side, in D.flow
from . import ratio
from .f453_deepest_gaps import NONE, kinds

TABLES = R.ROOT.parent / "r6" / "tables"
FIRST, LAST = 2013, 2023
ON_TAPE = np.datetime64("2013-12-09")
W, LEAST, MANY, CUT = 60, 20, 60, 8.0
LATE, BATCH = 74, 54  # buckets: 15:40, 14:00


def build(last: int) -> None:
    if last > LAST:
        raise PermissionError("2013-2023 only")
    for year in range(FIRST, last + 1):
        out = TABLES / f"bell6_queue_{year}.parquet"
        if out.exists():
            continue
        day = pl.col("bucket").is_between(0, LATE - 1) & (pl.col("bucket") != BATCH)
        parts = [
            pl.scan_parquet(p).group_by("security_id", "session_date").agg(
                n=pl.col("op_n").sum(), n1=pl.col("op1_n").sum(), vol=pl.col("op_vol").sum(), big=pl.col("op_big_vol").sum(),
                ob=pl.col("odd_buy_n").filter(day).sum(), os=pl.col("odd_sell_n").filter(day).sum()).collect()
            for p in sorted(TR.parts_dir(year, RP.OUT_DIR).glob("*.parquet"))
        ]  # fmt: skip
        write_parquet_atomic(pl.concat(parts).sort("session_date", "security_id"), out)


def _rows(year, days, ids) -> dict[str, np.ndarray]:
    """The table of a year on these sessions and names; NaN where a name has no retail print all day."""
    cols = ("n", "n1", "vol", "ob", "os")
    out = {c: np.full((len(days), len(ids)), np.nan) for c in cols}
    p = TABLES / f"bell6_queue_{year}.parquet"
    if not p.exists():
        raise FileNotFoundError(f"no {p.name}: run {__name__}")
    x = (
        pl.scan_parquet(p)
        .join(pl.LazyFrame({"security_id": list(ids), "j": np.arange(len(ids))}), on="security_id")
        .join(
            pl.LazyFrame({"session_date": days, "d": np.arange(len(days))}).cast(
                {"session_date": pl.Date}
            ),
            on="session_date",
        )
        .collect()
    )
    d, j = x["d"].to_numpy(), x["j"].to_numpy()
    for c in cols:
        out[c][d, j] = x[c].to_numpy()
    return out


def _long(D) -> dict[str, np.ndarray]:
    """(W + D, N) the table with the last ``W`` sessions of the year before in front, none before ``ON_TAPE``."""
    if "_b6_long" not in D.__dict__:
        days = _sessions(D.year - 1)[-W:]
        a, b = _rows(D.year - 1, days, D.ids), _rows(D.year, D.dates.astype("datetime64[D]"), D.ids)
        every = np.concatenate([days, D.dates.astype("datetime64[D]")])
        x = {c: np.concatenate([a[c], b[c]]) for c in a}
        for v in x.values():
            v[every < ON_TAPE] = np.nan
        D.__dict__["_b6_long"] = x
    return D.__dict__["_b6_long"]


def _sessions(year) -> np.ndarray:
    from veyra.research.intraday import minute_panel as MP

    return np.asarray(MP.load_year(year, ()).dates).astype("datetime64[D]")


def _median(x) -> np.ndarray:
    """(D, N) median of the ``W`` rows before each session."""
    out = np.full((x.shape[0] - W, x.shape[1]), np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for d in range(out.shape[0]):
            y = x[d : d + W]
            j = np.flatnonzero(np.isfinite(y).sum(axis=0) >= LEAST)
            if j.size:
                out[d, j] = np.nanmedian(y[:, j], axis=0)
    return out


def morning(D) -> dict[str, np.ndarray]:
    """(D, N) of the whole day, *not yet dated*: use ``queue``. ``w``, ``habit``, ``q`` (robots missing), ``robot``, ``surge`` (robots
    counted), ``at``: the minute from which the row is known."""
    if "_b6_morning" not in D.__dict__:
        if D.year < 2014:
            none = np.full((D.D, D.N), np.nan)
            no = np.zeros((D.D, D.N), bool)
            D.__dict__["_b6_morning"] = {"w": none, "habit": none, "q": none, "robot": no, "surge": no,
                                         "at": D.at_open["open_t"] + 6}  # fmt: skip
            return D.__dict__["_b6_morning"]
        x = _long(D)
        w = np.maximum(x["n"] - x["n1"] / 2, 0)
        size = ratio(x["vol"], x["n"])
        with np.errstate(invalid="ignore"):
            robot = (size < 20) & (size * L.hist(D, "open", W) < 1000)
        clean = np.where(robot, np.nan, w)
        habit = _median(clean)
        ok = D.at_open["open_ok"].astype(bool) & D.retail_ok
        now = np.where(ok, w[W:], np.nan)
        with np.errstate(invalid="ignore"):
            surge = (
                (now >= 10) & (now >= 4 * np.maximum(habit, 1)) & D.top(1500) & (kinds(D) == NONE)
            )
        q = np.where(robot[W:], np.nan, now) / np.maximum(habit, 1)
        D.__dict__["_b6_morning"] = {"w": now, "habit": habit, "q": q, "robot": robot[W:], "surge": surge,
                                     "at": D.at_open["open_t"] + 6}  # fmt: skip
    return D.__dict__["_b6_morning"]


def queue(D, t) -> np.ndarray:
    """(D, N) the queue as known at minute ``t`` (a number or (D, N)): NaN before ``open_t`` + 6 and on a robot's morning."""
    m = morning(D)
    t = np.broadcast_to(np.asarray(t), (D.D, D.N))
    many = np.zeros((D.D, D.N), bool)
    for d in np.flatnonzero(m["surge"].sum(axis=1) > MANY):
        known = np.sort(m["at"][d][m["surge"][d]])
        many[d] = np.searchsorted(known, t[d], side="right") > MANY
    return np.where((m["at"] <= t) & ~many, m["q"], np.nan)


def slope_of(q) -> np.ndarray:
    """log(1 + q), q not over 8: what every slope is taken on."""
    return np.log1p(np.minimum(q, CUT))


def retail_count(D, k: int) -> np.ndarray:
    """(W + D, N) retail tickets of the first ``k`` five minutes, both sides."""
    return sum(
        np.concatenate([RD._flow_tail(D.year, f, 0, k, W), np.asarray(D.flow[f][:, :k]).sum(axis=1, dtype=np.float64)])
        for f in O.FIELDS
    )  # fmt: skip


def early(D, t) -> tuple[np.ndarray, np.ndarray]:
    """(D, N) up to minute ``t`` (D, N): retail tickets over their median of 60 sessions in the same window, and retail shares bought
    less sold over their sum. Whole five minutes only."""
    k = np.broadcast_to(np.asarray(t), (D.D, D.N)) // 5
    n, net = np.full((D.D, D.N), np.nan), np.full((D.D, D.N), np.nan)
    b, s = (
        np.nan_to_num(np.asarray(D.flow[f][:, : k.max()], np.float64)) for f in ("rbuy", "rsell")
    )
    for i in np.unique(k):
        q = k == i
        c = retail_count(D, int(i))
        n[q] = ratio(c[W:], np.maximum(_median(c), 1))[q]
        x, y = b[:, :i].sum(axis=1), s[:, :i].sum(axis=1)
        net[q] = ratio(x - y, x + y)[q]
    return n, net


def _surprise(b, s) -> np.ndarray:
    """Buys less sells over their sum, less the same ratio over the 60 sessions before, times c / (c + 50), c = tickets; NaN under 30."""

    def before(x):
        c = np.concatenate([np.zeros((1, x.shape[1])), np.cumsum(np.nan_to_num(x), axis=0)])
        return c[W:-1] - c[: -W - 1]

    seen, c = before(np.isfinite(b).astype(float)), (b + s)[W:]
    with np.errstate(invalid="ignore"):
        u = ratio((b - s)[W:], c) - np.where(
            seen >= LEAST, ratio(before(b - s), before(b + s)), np.nan
        )
        return np.where(c >= 30, u * c / (c + 50), np.nan)


def lean(D) -> dict[str, np.ndarray]:
    """(D, N) at 15:40: surprise in the *number* of retail tickets, bought less sold, over the name's habit in the same window without
    14:00-14:05: ``k_n`` all retail tickets, ``k_o`` odd lots (from 2014)."""
    if "_b6_lean" not in D.__dict__:
        b, s = (
            np.concatenate([
                RD._flow_tail(D.year, f, 0, LATE, W) - RD._flow_tail(D.year, f, BATCH, BATCH + 1, W),
                np.asarray(D.flow[f][:, :LATE]).sum(axis=1, dtype=np.float64) - np.asarray(D.flow[f][:, BATCH]),
            ])
            for f in O.FIELDS
        )  # fmt: skip
        out = {"k_n": _surprise(b, s), "k_o": np.full((D.D, D.N), np.nan)}
        if D.year >= 2014:
            x = _long(D)
            out["k_o"] = _surprise(x["ob"], x["os"])
        D.__dict__["_b6_lean"] = {k: np.where(D.retail_ok, v, np.nan) for k, v in out.items()}
    return D.__dict__["_b6_lean"]


if __name__ == "__main__":
    build(int(sys.argv[1]))
