"""Trading-calendar helpers shared by the intraday families.

Everything here is a function of the session list the caller passes (and of two clean-layer
event tables): no prices are read, so nothing here can reach past the caller's window.

**Event days** (:func:`calendar`, promoted from ``r2_flows``): monthly option expiry (third
Friday, or the session before when it is a holiday), quarterly expiry ("quad witching" = the
S&P quarterly rebalance and share true-up, effective after that close), month and quarter
ends, the last two sessions of a month, MSCI rebalances (last session of February, May,
August, November), the Russell reconstitution (``events_russell.parquet``), S&P 500 change
trade days (``events_sp500.parquet``) and the last session of each week.

**Smart-beta reconstitutions** (:func:`lowvol_schedule`): the S&P 500 Low Volatility index
(SPLV) uses data to the last session of January, April, July and October and is effective
after the close of the third Friday of February, May, August and November. ``r2_flows`` (M8)
confirmed this from the data (predicted changes trade 2.5x normal closing-auction volume on
those Fridays, against 1.1x under the March/June/September/December alternative). S&P 500
High Beta (SPHB) follows the same published schedule, but the data could not tell its two
candidate schedules apart (``confirmed=False``).

**Closing-auction cut-offs** (:data:`CUTOFFS`, :func:`moc_cutoff`, :func:`safe_bucket`): the
minute after which MOC / LOC orders (other than imbalance offsets) are refused, per listing
exchange, as found by ``r2_auction_orders`` from the minute-volume spike at the imbalance
publication:

- NYSE (and NYSE American, which follows NYSE's rules): 15:45 until 2019-03-29, 15:50 from
  2019-04-01;
- Nasdaq: 15:50; 15:55 from 2018-10-29; 15:50 again from 2019-11-04 (from then on probably the
  early imbalance publication, with the entry cut-off still at 15:55: conservative);
- NYSE Arca: 15:59 throughout;
- any other or unknown listing: the earliest of the NYSE and Nasdaq cut-offs that session.

On early closes (13:00) every cut-off is 3 hours earlier. A decision that feeds an MOC / LOC
order must be made strictly before the cut-off: :func:`safe_bucket` gives the last 5-minute bar
bucket (``bars`` numbering: bucket k ends at 09:30 + 5(k + 1)) that ends at least ``margin``
minutes before it, e.g. the 15:40 bucket (k = 73) for NYSE before April 2019 and the 15:45
bucket (k = 74) after.
"""

from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra import config

SP500 = config.DATA_DIR / "clean" / "sec" / "events_sp500.parquet"
RUSSELL = config.DATA_DIR / "clean" / "sec" / "events_russell.parquet"

# listing-exchange codes of ``veyra.intraday.trades`` (``trades_features.MIC_TO_EXCHANGE``)
AMEX, NYSE, ARCA, NASDAQ = 1, 10, 11, 12


def hm(h: int, m: int) -> int:
    """Minute of day."""
    return h * 60 + m


# --------------------------------------------------------------------------- event days


def third_friday(y: int, m: int) -> date:
    d = date(y, m, 15)
    return d + timedelta(days=(4 - d.weekday()) % 7)


def _on_or_before(d: date, sset: set[date]) -> date | None:
    for _ in range(5):
        if d in sset:
            return d
        d -= timedelta(days=1)
    return None


def _sessions(sessions) -> list[date]:
    return sorted({d if isinstance(d, date) else d.astype(object) for d in np.asarray(sessions)})


def calendar(sessions) -> pl.DataFrame:
    """One row per session with boolean flags: ``opex`` (third Friday, or the session before
    when that Friday is a holiday), ``quad`` (opex in March, June, September, December: the S&P
    quarterly rebalance and share true-up, effective after that close), ``month_end``,
    ``quarter_end``, ``last2`` (one of the last two sessions of the month), ``msci`` (last
    session of February, May, August, November), ``russell`` (reconstitution, effective after
    that close) and ``sp_change`` (an S&P 500 add or delete trades at that close); ``fri``
    marks Fridays (or the last session of a week whose Friday is a holiday)."""
    s = _sessions(sessions)
    sset = set(s)
    opex = set()
    for y, m in {(d.year, d.month) for d in s}:
        o = _on_or_before(third_friday(y, m), sset)
        if o is not None:
            opex.add(o)
    df = pl.DataFrame({"session": s}, schema={"session": pl.Date}).with_columns(
        pl.col("session").dt.year().alias("y"), pl.col("session").dt.month().alias("m")
    )
    df = df.with_columns(
        (pl.len().over("y", "m") - 1 - pl.int_range(pl.len()).over("y", "m")).alias("i_rev"),
        pl.col("session").dt.week().alias("wk"),
    )
    rus = set(pl.read_parquet(RUSSELL)["effective"].to_list()) if RUSSELL.exists() else set()
    sp = set()
    if SP500.exists():
        sp = set(pl.read_parquet(SP500)["trade_day"].drop_nulls().to_list())
    # ISO weeks need the ISO year: 2012-12-31 is in week 1 of 2013
    weeks_last = df.group_by(pl.col("session").dt.iso_year().alias("iy"), "wk").agg(
        pl.col("session").max().alias("wl")
    )
    fri = set(weeks_last["wl"].to_list())
    return df.with_columns(
        pl.col("session").is_in(list(opex)).alias("opex"),
        (pl.col("session").is_in(list(opex)) & pl.col("m").is_in([3, 6, 9, 12])).alias("quad"),
        (pl.col("i_rev") == 0).alias("month_end"),
        ((pl.col("i_rev") == 0) & pl.col("m").is_in([3, 6, 9, 12])).alias("quarter_end"),
        (pl.col("i_rev") <= 1).alias("last2"),
        ((pl.col("i_rev") == 0) & pl.col("m").is_in([2, 5, 8, 11])).alias("msci"),
        pl.col("session").is_in(list(rus)).alias("russell"),
        pl.col("session").is_in(list(sp)).alias("sp_change"),
        pl.col("session").is_in(list(fri)).alias("fri"),
    ).select("session", "opex", "quad", "month_end", "quarter_end", "last2", "msci", "russell",
             "sp_change", "fri")  # fmt: skip


def lowvol_schedule(sessions, index: str = "SPLV") -> pl.DataFrame:
    """Quarterly reconstitutions of S&P 500 Low Volatility (``"SPLV"``) or High Beta
    (``"SPHB"``) within ``sessions``: ``ref`` (last session of January, April, July,
    October: the data the selection uses end there), ``effective`` (third Friday of the next
    month, or the session before when it is a holiday; the change trades at that close) and
    ``confirmed`` (the schedule was confirmed from closing-auction volume: SPLV only). Only
    quarters whose two dates are both in ``sessions`` are returned."""
    if index not in ("SPLV", "SPHB"):
        raise ValueError("index is 'SPLV' or 'SPHB'")
    s = _sessions(sessions)
    sset = set(s)
    last = {}
    for d in s:
        last[(d.year, d.month)] = max(last.get((d.year, d.month), d), d)
    rows = []
    for y in sorted({d.year for d in s}):
        for rm in (1, 4, 7, 10):
            ref = last.get((y, rm))
            eff = _on_or_before(third_friday(y, rm + 1), sset)
            if ref is not None and eff is not None:
                rows.append((ref, eff))
    return pl.DataFrame(
        {"ref": [r for r, _ in rows], "effective": [e for _, e in rows],
         "confirmed": [index == "SPLV"] * len(rows)},
        schema={"ref": pl.Date, "effective": pl.Date, "confirmed": pl.Boolean},
    )  # fmt: skip


# --------------------------------------------------------------------------- auction cut-offs

# Closing-imbalance publication minute per listing exchange: (first session, minute), fixed
# from ``r2_auction_orders.spike_table`` (the per-minute volume-share jumps; see
# ``reports/intraday/r2_auction_orders.md``). It is the MOC/LOC cut-off for NYSE throughout and
# for Nasdaq until November 2019; from 2019-11-04 Nasdaq publishes an early imbalance at 15:50
# while (as far as we know) the entry cut-off stays at 15:55, so using 15:50 is conservative.
CUTOFFS: dict[int, list[tuple[date, int]]] = {
    NYSE: [(date(2000, 1, 1), hm(15, 45)), (date(2019, 4, 1), hm(15, 50))],
    NASDAQ: [(date(2000, 1, 1), hm(15, 50)), (date(2018, 10, 29), hm(15, 55)),
             (date(2019, 11, 4), hm(15, 50))],
}  # fmt: skip
ARCA_CUTOFF = hm(15, 59)
EARLY_SHIFT = 180  # early closes (13:00): every cut-off three hours earlier


def regime_minute(ex: int, dates: np.ndarray) -> np.ndarray:
    """(T,) the publication minute of exchange ``ex`` (NYSE or Nasdaq) on each session."""
    dates = np.asarray(dates, dtype="datetime64[D]")
    out = np.zeros(len(dates), np.int64)
    for start, minute in CUTOFFS[ex]:
        out = np.where(dates >= np.datetime64(start), minute, out)
    return out


def cutoff_minutes(dates: np.ndarray, lx: np.ndarray, early: np.ndarray) -> np.ndarray:
    """(T, N) minute of day of the closing-imbalance publication (and MOC/LOC cut-off) of each
    name's listing exchange (``CUTOFFS``); NaN for other exchanges and early closes (the
    convention of ``r2_auction_orders``' M1 ladder, which trades NYSE and Nasdaq names only)."""
    out = np.full(np.shape(lx), np.nan, np.float32)
    for ex in CUTOFFS:
        m = regime_minute(ex, dates).astype(np.float32)
        out = np.where(np.asarray(lx) == ex, m[:, None], out)
    out[np.asarray(early, bool)] = np.nan
    return out


def moc_cutoff(dates: np.ndarray, lx: np.ndarray, early: np.ndarray | None = None) -> np.ndarray:
    """(T, N) MOC / LOC entry cut-off (minute of day) for every name: NYSE and NYSE American
    on NYSE's regime, Nasdaq on its own, NYSE Arca 15:59, anything else (including 0 =
    unknown) the earliest NYSE / Nasdaq cut-off of the session. Three hours earlier on early
    closes."""
    lx = np.asarray(lx)
    ny = regime_minute(NYSE, dates).astype(np.float64)[:, None]
    nq = regime_minute(NASDAQ, dates).astype(np.float64)[:, None]
    out = np.broadcast_to(np.minimum(ny, nq), lx.shape).copy()
    out = np.where((lx == NYSE) | (lx == AMEX), ny, out)
    out = np.where(lx == NASDAQ, nq, out)
    out = np.where(lx == ARCA, float(ARCA_CUTOFF), out)
    if early is not None:
        out = out - EARLY_SHIFT * np.asarray(early, bool)[:, None]
    return out


def safe_bucket(dates: np.ndarray, lx: np.ndarray, early: np.ndarray | None = None,
                margin: int = 0, latest: int | None = None) -> np.ndarray:  # fmt: skip
    """(T, N) int: the last 5-minute ``bars`` bucket that ends *strictly* before the name's
    MOC cut-off less ``margin`` minutes (bucket k ends at 09:30 + 5(k + 1)), capped at
    ``latest`` (e.g. the bucket a family's decision used so far). NYSE before 2019-04-01:
    73 (15:40); NYSE after, and Nasdaq: 74 (15:45) or later."""
    from veyra.intraday import minute as M
    from veyra.research.intraday import bars as B

    cut = moc_cutoff(dates, lx, early) - margin
    k = np.ceil((cut - M.REG_OPEN_MIN) / B.BUCKET_MIN).astype(np.int64) - 2
    if latest is not None:
        k = np.minimum(k, latest)
    return k


def decision_minute(dates: np.ndarray, lx: np.ndarray, early: np.ndarray | None = None,
                    latest: str = "15:45") -> np.ndarray:  # fmt: skip
    """(T, N) minute of day of the last bucket end that is strictly before the MOC cut-off,
    no later than ``latest``: 15:40 for NYSE names before 2019-04-01, else 15:45 (on early
    closes three hours earlier)."""
    from veyra.intraday import minute as M
    from veyra.research.intraday import bars as B

    end = M.REG_OPEN_MIN + B.BUCKET_MIN * (safe_bucket(dates, lx, early) + 1)
    h, m = map(int, latest.split(":"))
    lat = np.full(end.shape[0], hm(h, m), np.int64)
    if early is not None:
        lat = lat - EARLY_SHIFT * np.asarray(early, bool)
    return np.minimum(end, lat[:, None])
