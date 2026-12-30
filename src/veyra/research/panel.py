"""Dense daily panel of universe members for vectorized research.

Rows are NYSE sessions, columns are the securities that were ever universe members. All
arrays are aligned: ``ret[t, i]`` is security i's total return from the close of session t-1
to the close of session t.

Point in time: ``load(end=...)`` drops every bar after ``end`` before anything is computed,
so a development run cannot see the holdout. While the holdout is sealed, ``load`` and
``cached`` refuse an ``end`` past ``SEALED_END`` (or ``None``, all data) with
``PermissionError``, and read the bars through ``prices.scan_research()``, which never opens a
holdout year. Within a run, strategies must use row t only
for decisions taken at the close of session t (see ``backtest``).

Corporate actions and stops (2026-12-16, decision 10):
- A bar whose return cannot be valued (``prices``: ``ret_unknown``) has ``ret`` NaN, and so
  ``r_on``, ``r_id`` and ``r_vwap``: no fake move from an unrecorded spinoff or exchange.
- At an identity break (``identity.IDENTITY_BREAKS``: from this bar the line is another
  company) the security stops being a member until the next formation date, so a position
  held across it closes at the break with no return booked.
- A member whose bars stop for good gets its delisting return (``clean.delistings``: 0 for a
  merger, -30% NYSE / -55% Nasdaq for a performance delisting) in ``ret``, ``r_on`` and
  ``r_vwap`` on its first missing session, which the backtest books for whoever held it at
  the last close. The table covers stops through ``config.SEALED_END``.

Start and precision (2026-12-17, decision 12):
- The panel starts ``LOOKBACK_YEARS`` (4) years before the first evaluated session
  (``default_start``: the earliest start of ``WINDOWS``, so January 2008 for ``is``, ``ex``
  and ``cf``; ``panel_start`` gives the start for any other first session, such as a holdout
  or walk-forward window). No alpha may look back further (``LOOKBACK_SESSIONS``, checked by
  ``veyra.research.leak.assert_lookback_cap``). Securities without a member day on or after
  the start are left out.
- Float fields are single precision (``PRECISION``, float32) except ``logp``, a long
  cumulative sum, which stays float64. ``VEYRA_PANEL_PRECISION=f64`` builds and reads a
  double-precision panel instead (its own cache file), to compare results.
"""

from __future__ import annotations

import hashlib
import logging
import os
import struct
import zipfile
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config, universe
from veyra.clean import delistings, identity, prices

log = logging.getLogger(__name__)

DEV_START = date(2005, 1, 3)  # first session with a universe (formed 2004-12-31)
SEALED_END = config.SEALED_END  # last session before the holdout (2023-12-31 since 2026-12-16)
HOLDOUT_START = config.HOLDOUT_START  # first session of the holdout (2024-01-02)
# The panel's last session: SEALED_END, or the holdout end in open mode (config.HOLDOUT_OPEN).
DEV_END = config.HOLDOUT_END if config.HOLDOUT_OPEN else SEALED_END
# Last month end whose monthly data builders may use (the panel's last November).
LAST_MONTH_END = date(DEV_END.year, 11, 30)

# Alpha research windows (decided 2026-12-16). Earlier sessions are only used as look-back
# history for signals; results are never reported on them. Model selection inside the
# in-sample window is by walk-forward validation; there is no separate pseudo-holdout.
IS_START = date(2012, 1, 3)  # in-sample: exploration, tuning, walk-forward validation
IS_END = SEALED_END
# The 2020-2021 pseudo-holdout of the top-1000 work (2026-12-10 to 12-14) is inside the
# in-sample window now. Its bounds stay for the intraday modules that still name them; "ph" is
# no longer a window, so nothing can run on it.
PH_START = date(2020, 1, 2)
PH_END = date(2021, 12, 31)
# Round-2 alpha implementation (decision 9, 2026-12-16): agents explore on "ex" (2012-2021)
# and check their chosen expressions on "cf" (2022-2023). Every "cf" evaluation is recorded
# in the registry (summary_cf.parquet); every result that shows 2022-2023, on "cf" or "is",
# is also logged as a confirmation view (``veyra.research.views``, registry/cf_views.jsonl).
EX_END = date(2021, 12, 31)
CF_START = date(2022, 1, 3)
WINDOWS = {"is": (IS_START, IS_END), "ex": (IS_START, EX_END), "cf": (CF_START, IS_END)}
if config.HOLDOUT_OPEN:
    WINDOWS["ho"] = (HOLDOUT_START, DEV_END)  # holdout: strategy test runs only, logged

# Look-back cap (decision 12, 2026-12-17): no alpha reads data more than 4 years (1,008
# sessions) before the session it scores, and the panel starts that far before the first
# evaluated session.
LOOKBACK_YEARS = 4
LOOKBACK_SESSIONS = 1008

# Precision of the panel's float fields and of everything computed from them
# (``float_dtype``): "f32" (the default since decision 12) or "f64".
PRECISION = os.environ.get("VEYRA_PANEL_PRECISION", "f32").strip().lower() or "f32"
_FLOATS = {"f32": np.float32, "f64": np.float64}
if PRECISION not in _FLOATS:
    raise ValueError(f"VEYRA_PANEL_PRECISION must be f32 or f64, not {PRECISION!r}")


def float_dtype(precision: str | None = None) -> type:
    """numpy float type of ``precision`` (default ``PRECISION``)."""
    return _FLOATS[precision or PRECISION]


def nyse_sessions(start: date, end: date) -> np.ndarray:
    """NYSE sessions from ``start`` through ``end`` (datetime64[D]) by the rule-based holiday
    calendar (``veyra.qa.nyse_calendar``): no data needed, so a cache file can be named
    without reading the bars."""
    from veyra.qa import nyse_calendar

    days = np.arange(np.datetime64(start, "D"), np.datetime64(end, "D") + np.timedelta64(1, "D"))
    off = set(nyse_calendar.holidays_between(start, end))
    keep = [d for d in days.astype(object) if d.weekday() < 5 and d not in off]
    return np.array(keep, dtype="datetime64[D]")


def panel_start(first: date, sessions: np.ndarray | None = None) -> date:
    """First panel session for a run whose first evaluated session is ``first``: the earlier
    of the first session of the same month ``LOOKBACK_YEARS`` years before and the session
    ``LOOKBACK_SESSIONS`` sessions before ``first``, so the panel always holds the whole
    look-back (some 4-year spans have fewer than 1,008 sessions). 2012-01-03 gives
    2008-01-02. ``sessions``: the trading calendar (datetime64[D]); default the rule-based
    NYSE calendar (``nyse_sessions``)."""
    month = date(first.year - LOOKBACK_YEARS, first.month, 1)
    if sessions is None:
        sessions = nyse_sessions(date(first.year - LOOKBACK_YEARS - 1, 1, 1), first)
    sessions = np.asarray(sessions, dtype="datetime64[D]")
    i = int(np.searchsorted(sessions, np.datetime64(first, "D")))  # first's row (or next)
    j = min(int(np.searchsorted(sessions, np.datetime64(month, "D"))), len(sessions) - 1)
    return min(sessions[j], sessions[max(i - LOOKBACK_SESSIONS, 0)]).astype(object)


def first_evaluated() -> date:
    """Earliest first session of the evaluation windows (``WINDOWS``)."""
    return min(a for a, _ in WINDOWS.values())


def default_start() -> date:
    """The panel's first session: ``panel_start`` of the earliest window (``WINDOWS``), so a
    change of windows moves it."""
    return panel_start(first_evaluated())


def research_dir(size: int | None = None) -> Path:
    """Root of the research artefacts built on the universe of ``size`` (default
    ``config.UNIVERSE_SIZE``): panels, derived arrays, fundamentals on the panel, scores, the
    trial registry, forecasts and books. Every universe has its own, so nothing built on one
    is ever read for another: ``data/research`` for the top-1000 work (git tag u1000-final),
    ``data/research/u<size>`` for any other size."""
    size = size or config.UNIVERSE_SIZE
    base = config.DATA_DIR / "research"
    return base if size == 1000 else base / f"u{size}"


@dataclass
class Panel:
    dates: np.ndarray  # (T,) datetime64[D]
    ids: list[str]  # (N,) security_id
    ret: np.ndarray  # (T, N) total return; NaN where the security has no bar (``PRECISION``)
    logp: np.ndarray  # (T, N) log total-return index; NaN where no bar (float64 always)
    dv: np.ndarray  # (T, N) dollar volume; NaN where no bar (``PRECISION``)
    suspect: np.ndarray  # (T, N) bool, ``ret_suspect`` bars
    member: np.ndarray  # (T, N) bool, universe member that session
    primary: np.ndarray  # (T, N) bool, member and the most liquid line of its company
    # (T, N) int16, 2-digit SIC as last known at the formation date (``sic2_asof``); -1 on
    # non-member sessions and before any known code
    sic2: np.ndarray
    cik: list[str | None]  # (N,) latest CIK (every line it ever had: use ``companies`` for
    # "two lines of one company")
    formation: np.ndarray  # (T,) bool, session is a universe formation date
    # Bar detail (float32). Prices are as traded that session (not split-adjusted): use them
    # within a session only, or through the return series below across sessions.
    open: np.ndarray | None = None
    high: np.ndarray | None = None
    low: np.ndarray | None = None
    close: np.ndarray | None = None  # repaired close (``close_clean``)
    vwap: np.ndarray | None = None  # regular session (tick summary); daily bar only as fallback
    volume: np.ndarray | None = None
    trades: np.ndarray | None = None  # number of transactions
    split: np.ndarray | None = None  # new shares per old share taking effect this session
    div: np.ndarray | None = None  # cash dividend per share going ex this session
    # Return decomposition (``PRECISION``). (1 + r_on) * (1 + r_id) = 1 + ret (exactly in
    # float64, to rounding in float32).
    r_on: np.ndarray | None = None  # previous close -> open, with split and dividend
    r_id: np.ndarray | None = None  # open -> close
    r_vwap: np.ndarray | None = None  # previous VWAP -> VWAP, with split and dividend
    # (T, N) int32 point-in-time company (``company_keys``) of the line on each session: equal
    # codes >= 0 are one company that session; -1 - j (column j) a line without a known
    # company. From the formation date governing the session, carried over the sessions the
    # line is not a member (back to its first). Read it through ``companies`` (which falls
    # back to the latest CIK for a panel without it).
    company: np.ndarray | None = None

    @property
    def T(self) -> int:  # noqa: N802
        return len(self.dates)

    @property
    def N(self) -> int:  # noqa: N802
        return len(self.ids)

    @property
    def float_dtype(self) -> np.dtype:
        """Float type of the panel's return fields, which derived arrays follow."""
        return self.ret.dtype

    def index(self, d: date) -> int:
        """Row of the last session on or before d."""
        return int(np.searchsorted(self.dates, np.datetime64(d, "D"), side="right")) - 1


def _wide(long: pl.DataFrame, cal: pl.DataFrame, ids: list[str], col: str) -> pl.DataFrame:
    w = long.pivot(on="security_id", index="date", values=col)
    missing = [i for i in ids if i not in w.columns]
    if missing:
        w = w.with_columns([pl.lit(None, dtype=long[col].dtype).alias(i) for i in missing])
    return cal.join(w, on="date", how="left").select(ids)


def sic2_asof(u: pl.DataFrame) -> pl.DataFrame:
    """Add ``sic2`` to universe rows: the 2-digit SIC, carrying the security's last known
    Massive code forward over formation dates without one (a month without ticker details, or
    a record without a code), -1 before any. Point in time: only earlier rows fill a gap, and
    every candidate row counts, not only member months. Pairs and the rx alphas drop -1."""
    sic = (
        pl.col("sic_code")
        .str.slice(0, 2)
        .cast(pl.Int16, strict=False)
        .forward_fill()
        .over("security_id", order_by="formation_date")
    )
    return u.with_columns(sic.fill_null(-1).alias("sic2"))


def security_ciks() -> pl.DataFrame | None:
    """The (security, CIK) windows of ``sec.ciks`` (``security_ciks.parquet``), or ``None``
    when the table is missing (then ``company_keys`` falls back to the latest CIK)."""
    from veyra.sec import ciks

    if not ciks.PATH.exists():
        log.warning("panel: %s missing; one company per latest CIK", ciks.PATH)
        return None
    cols = pl.read_parquet_schema(ciks.PATH)
    want = ["security_id", "cik", "first", "last", "filer_since"]
    return pl.read_parquet(ciks.PATH, columns=[c for c in want if c in cols])


def company_keys(u: pl.DataFrame, sc: pl.DataFrame | None) -> pl.DataFrame:
    """Add ``company`` to universe rows (formation_date, security_id, cik, rank): the key of
    the issuer each line had on its formation date, so that two lines are one company only
    while they are, not because one later took the other's CIK (old Chubb and ACE, which
    became Chubb Ltd; Johnson Controls and Tyco, which became Johnson Controls
    International; Knight and Swift; IAC and Match).

    ``cik`` is the security's latest CIK, which joins every line of a company and, wrongly,
    lines a merger later joined. Lines of one latest CIK are cut apart on a formation date
    ``f`` by the CIK each carried at ``f``, read from its own windows in ``sc``
    (``security_ciks``: security_id, cik, first, last; the name-checked monthly records and
    the hand-dated ``DATED_CIKS``). A window counts only from its CIK's first EDGAR filing
    (``filer_since``, when present): a CIK cannot be an issuer before it exists (Alphabet's
    before 2015, a record that gives an older line a later company's CIK). The line's CIK
    at ``f`` is, in order:

    1. that of a window holding ``f`` (the latest CIK first, then the latest-starting);
    2. that of the last window ended before ``f`` (the issuer last seen);
    3. its latest CIK, if a window of it starts after ``f`` and no other window holds or
       precedes ``f`` (before the line's first record; SBC Communications, renamed AT&T
       Inc.). Another CIK first seen after ``f`` is no evidence for ``f``: Massive leaves
       many lines without a CIK for years, then gives a related filer's;
    4. that of a window with no dates (a latest CIK no monthly record shows);
    5. unknown: the line joins the line of its latest CIK that holds that CIK at ``f``, or
       else its best-ranked line with a known CIK (GOOGL before its first record, while
       GOOG was still Google Inc.).

    ``company`` is the latest CIK and the CIK at ``f``; null where ``cik`` is null. Without
    ``sc`` (or rows for a line) the line's latest CIK decides, as before. A tracking stock
    (``cik_overrides.TRACKING_STOCKS``) adds its group: Liberty's tracking stocks are
    companies of their own, the classes of one tracking stock one company."""
    if sc is None or sc.height == 0:
        return _tracking(u.with_columns(pl.col("cik").alias("company")))
    since = pl.col("filer_since") if "filer_since" in sc.columns else pl.lit(None, pl.Date)
    w = sc.select(
        "security_id",
        pl.col("cik").alias("_c"),
        pl.col("first").alias("_lo"),
        pl.col("last").alias("_hi"),
        since.alias("_since"),
    )
    f = pl.col("formation_date")
    keys = u.filter(pl.col("cik").is_not_null()).select("formation_date", "security_id", "cik")
    j = (
        keys.unique()
        .join(w, on="security_id")
        .filter(pl.col("_since").is_null() | (pl.col("_since") <= f))
    )
    dated = pl.col("_lo").is_not_null() | pl.col("_hi").is_not_null()
    lo_ok = pl.col("_lo").is_null() | (pl.col("_lo") <= f)
    hi_ok = pl.col("_hi").is_null() | (pl.col("_hi") >= f)
    # step and order within the step (lower sorts first)
    step = (
        pl.when(dated & lo_ok & hi_ok)
        .then(1)
        .when(dated & pl.col("_hi").is_not_null() & (pl.col("_hi") < f))
        .then(2)
        .when(dated & (pl.col("_lo") > f))
        .then(pl.when(pl.col("_c") == pl.col("cik")).then(3))  # other later CIKs: no evidence
        .otherwise(4)
    )
    order = (
        pl.when(pl.col("_step") == 1)
        .then(
            # the latest CIK first, then the latest-starting window
            pl.when(pl.col("_c") == pl.col("cik"))
            .then(-(1 << 40))
            .otherwise(-pl.col("_lo").cast(pl.Int64, strict=False).fill_null(-(1 << 30)))
        )
        .when(pl.col("_step") == 2)
        .then(-pl.col("_hi").cast(pl.Int64))
        .when(pl.col("_step") == 3)
        .then(pl.col("_lo").cast(pl.Int64))
        .otherwise(pl.when(pl.col("_c") == pl.col("cik")).then(0).otherwise(1))
    )
    pit = (
        j.with_columns(step.alias("_step"))
        .filter(pl.col("_step").is_not_null())
        .with_columns(order.alias("_ord"))
        .sort("formation_date", "security_id", "_step", "_ord", "_c")
        .unique(["formation_date", "security_id"], keep="first", maintain_order=True)
        .select("formation_date", "security_id", pl.col("_c").alias("_pit"))
    )
    out = u.join(pit, on=["formation_date", "security_id"], how="left")
    grp = ["formation_date", "cik"]
    holder = (
        pl.when(pl.col("_pit") == pl.col("cik")).then(pl.col("_pit")).max().over(grp)
    )  # the latest CIK, if a line of the group carries it at f
    best = pl.col("_pit").sort_by(pl.col("rank").fill_null(1 << 30)).drop_nulls().first().over(grp)
    pit_or_join = pl.coalesce(pl.col("_pit"), holder, best, pl.col("cik"))
    return (
        out.with_columns(
            pl.when(pl.col("cik").is_null())
            .then(None)
            .otherwise(pl.concat_str(pl.col("cik"), pl.lit("|"), pit_or_join))
            .alias("company")
        )
        .drop("_pit")
        .pipe(_tracking)
    )


def _tracking(u: pl.DataFrame) -> pl.DataFrame:
    """``company`` with the tracking-stock group of the line on its formation date added."""
    from veyra.clean import cik_overrides

    t = cik_overrides.tracking()
    if t.height == 0:
        return u
    f = pl.col("formation_date")
    grp = (
        u.select("formation_date", "security_id").unique()
        .join(t, on="security_id")
        .filter((pl.col("first") <= f) & (f <= pl.col("last")))
        .select("formation_date", "security_id", pl.col("group").alias("_grp"))
    )  # fmt: skip
    return (
        u.join(grp, on=["formation_date", "security_id"], how="left")
        .with_columns(
            pl.when(pl.col("_grp").is_not_null() & pl.col("company").is_not_null())
            .then(pl.concat_str(pl.col("company"), pl.lit("|"), pl.col("_grp")))
            .otherwise(pl.col("company"))
            .alias("company")
        )
        .drop("_grp")
    )


def check_end(end: date | None) -> None:
    """``PermissionError`` if a panel through ``end`` (``None``: all data) would reach the
    sealed holdout: any ``end`` after ``SEALED_END`` while ``config.HOLDOUT_OPEN`` is off."""
    if config.HOLDOUT_OPEN:
        return
    if end is None or end > SEALED_END:
        raise PermissionError(
            f"a panel through {end or 'the last bar'} reaches the holdout: data after "
            f"{SEALED_END} is sealed (VEYRA_HOLDOUT=open, its own data root, opens it)"
        )


def load(
    end: date | None = DEV_END, size: int = universe.SIZE, start: date | None = None,
    precision: str | None = None,
) -> Panel:  # fmt: skip
    """The panel from ``start`` (default ``default_start()``: 4 years before the first
    evaluated session) through ``end`` (default: the end of the development period; ``None``
    for all data, which includes the holdout, and is refused while it is sealed:
    ``check_end``), over the securities that are members on at least one of its sessions.
    Float fields in ``precision`` (default ``PRECISION``), except ``logp`` (float64)."""
    check_end(end)
    flt = float_dtype(precision)
    cal = identity.load_calendar().select("date")
    if start is None:
        start = default_start()
    cal = cal.filter(pl.col("date") >= start)
    if end is not None:
        cal = cal.filter(pl.col("date") <= end)
    first = cal["date"].min()

    u = universe.load(size).pipe(sic2_asof).filter(pl.col("member"))
    if end is not None:
        u = u.filter(pl.col("effective_start") <= end)
    # One line per company: where two classes of one company are members (GOOG/GOOGL,
    # BRK.A/BRK.B), only the better-ranked one is "primary". The company is point in time
    # (``company_keys``): two lines that later came to share a CIK through a merger stay two.
    u = company_keys(u, security_ciks()).with_columns(
        (
            pl.col("company").is_null()
            | (pl.col("rank") == pl.col("rank").min().over("formation_date", "company"))
        ).alias("primary"),
        (pl.col("company").rank("dense") - 1).cast(pl.Int32).alias("company_code"),
    )
    days = universe.daily(size).filter(pl.col("date").is_between(first, cal["date"].max()))
    mem = days.join(
        u.select("formation_date", "security_id", "primary", "sic2", "company_code"),
        on=["formation_date", "security_id"],
    ).with_columns(pl.lit(True).alias("member"))
    # the securities with a member day in the panel's sessions (none before ``start`` counts)
    ids = sorted(mem["security_id"].unique().to_list())
    u = u.filter(pl.col("security_id").is_in(ids))
    log.info("panel: %d sessions from %s, %d securities members on one of them", cal.height,
             first, len(ids))  # fmt: skip

    bars = (
        prices.scan_research()  # never a sealed holdout bar
        .filter(
            pl.col("security_id").is_in(ids) & pl.col("date").is_between(first, cal["date"].max())
        )
        .join(
            _session_vwap(ids, first, cal["date"].max(), end),
            on=["security_id", "date"],
            how="left",
        )
        .with_columns(pl.coalesce("_rth_vwap", "vwap").alias("vwap"))
        .sort("security_id", "date")
        .with_columns(
            pl.col("close_clean").shift(1).over("security_id").alias("_pc"),
            pl.col("vwap").shift(1).over("security_id").alias("_pv"),
            pl.when(pl.col("open") > 0).then(pl.col("open")).alias("_o"),
        )
        .with_columns(
            # No partial returns where the bar's return is unknown (``ret_unknown``).
            pl.when(pl.col("ret").is_not_null())
            .then((pl.col("_o") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pc") - 1)
            .alias("r_on"),
            pl.when(pl.col("ret").is_not_null())
            .then(
                (pl.col("vwap") * pl.col("split_factor") + pl.col("dividend")) / pl.col("_pv") - 1
            )
            .alias("r_vwap"),
        )
        .with_columns(((1 + pl.col("ret")) / (1 + pl.col("r_on")) - 1).alias("r_id"))
        .select(
            "date",
            "security_id",
            "ret",
            pl.col("tr_index").log().alias("logp"),
            "dollar_volume",
            "ret_suspect",
            "open",
            "high",
            "low",
            pl.col("close_clean").alias("close"),
            "vwap",
            "volume",
            pl.col("transactions").cast(pl.Float64).alias("trades"),
            pl.col("split_factor").alias("split"),
            pl.col("dividend").alias("div"),
            "r_on",
            "r_id",
            "r_vwap",
            pl.col("identity_break").fill_null(False),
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

    ret = arr(bars, "ret", flt, None)
    logp = arr(bars, "logp", np.float64, None)  # a long cumulative sum: double precision
    dv = arr(bars, "dollar_volume", flt, None)
    suspect = arr(bars, "ret_suspect", bool, False)
    member = arr(mem, "member", bool, False)
    primary = arr(mem, "primary", bool, False)
    sic2 = arr(mem, "sic2", np.int16, -1)
    company = company_fill(arr(mem, "company_code", np.int32, -1))

    cik_of = dict(
        u.sort("formation_date").group_by("security_id").agg(pl.col("cik").last()).iter_rows()
    )
    forms = set(u["formation_date"].unique().to_list())
    dates = cal["date"].to_numpy().astype("datetime64[D]")
    formation = np.array([d in forms for d in cal["date"].to_list()])
    extra = {c: arr(bars, c, np.float32, None) for c in BAR_COLS}
    extra |= {c: arr(bars, c, flt, None) for c in RET_COLS}
    end_membership_at_breaks(member, primary, arr(bars, "identity_break", bool, False), formation)
    add_delisting_returns(dates, ids, ret, extra, delistings.load())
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
        company=company,
        **extra,
    )


def company_fill(code: np.ndarray) -> np.ndarray:
    """In place on (T, N) int32 company codes, -1 on non-member sessions: each -1 takes the
    line's last code before it (its first code before its first membership); a line never
    with a code gets -1 - j. Returns ``code``."""
    T, N = code.shape
    if T == 0:
        return code
    has = code >= 0
    idx = np.where(has, np.arange(T)[:, None], 0)
    np.maximum.accumulate(idx, axis=0, out=idx)
    filled = np.take_along_axis(code, idx, axis=0)
    first = np.argmax(has, axis=0)
    lead = np.arange(T)[:, None] < first[None, :]
    filled = np.where(lead, code[first, np.arange(N)][None, :], filled)
    filled = np.where(has.any(axis=0)[None, :], filled, -1 - np.arange(N, dtype=np.int32)[None, :])
    code[:] = filled
    return code


def companies(p: Panel) -> np.ndarray:
    """(T, N) company codes of ``p`` (``Panel.company``): lines with the same code on a session
    are one company then. A panel without it (an old file, a synthetic panel) gets the latest
    CIK's, the same on every session (a read-only view)."""
    co = getattr(p, "company", None)
    if co is not None:
        return co
    key: dict[str, int] = {}
    row = np.array([key.setdefault(c, len(key)) if c else -1 - j for j, c in enumerate(p.cik)],
                   dtype=np.int32)  # fmt: skip
    return np.broadcast_to(row, (len(p.dates), len(row)))


def company_row(p: Panel, t: int) -> np.ndarray:
    """(N,) int64 company codes on session ``t`` (clipped to the panel)."""
    C = companies(p)
    return C[min(max(int(t), 0), C.shape[0] - 1)].astype(np.int64)


def company_at(p: Panel, rows: np.ndarray, cols: np.ndarray) -> np.ndarray:
    """int64 company code of each (row, column), rows clipped to the panel."""
    C = companies(p)
    r = np.clip(np.asarray(rows, dtype=np.int64), 0, C.shape[0] - 1)
    return C[r, np.asarray(cols, dtype=np.int64)].astype(np.int64)


def company_groups(p: Panel) -> list[np.ndarray]:
    """Column groups that are one company on some session (lines of one latest CIK, the
    widest a company can be); refine with ``companies`` per session."""
    by: dict[str, list[int]] = {}
    for j, c in enumerate(p.cik):
        if c:
            by.setdefault(c, []).append(j)
    return [np.array(v, dtype=np.int64) for v in by.values() if len(v) > 1]


def company_cols(p: Panel, rows: np.ndarray, codes: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(event index, column) of every line whose company code on the event's row (clipped
    to the panel) is the event's ``codes``, sorted by event then column."""
    C = companies(p)
    rows = np.clip(np.asarray(rows, dtype=np.int64), 0, C.shape[0] - 1)
    codes = np.asarray(codes, dtype=np.int64)
    # the (code, column) pairs that occur: where a column's code changes, and on row 0
    t, j = np.nonzero(np.vstack([np.ones((1, C.shape[1]), bool), C[1:] != C[:-1]]))
    pc = np.unique(np.stack([C[t, j].astype(np.int64), j.astype(np.int64)], axis=1), axis=0)
    lo = np.searchsorted(pc[:, 0], codes, side="left")
    n = np.searchsorted(pc[:, 0], codes, side="right") - lo
    e = np.repeat(np.arange(len(codes), dtype=np.int64), n)
    off = np.arange(len(e), dtype=np.int64) - np.repeat(np.cumsum(n) - n, n)
    c = pc[np.repeat(lo, n) + off, 1]
    keep = C[rows[e], c] == codes[e]
    return e[keep], c[keep]


def company_spread(p: Panel, rows: np.ndarray, cols: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """(event index, column) of every line of the same company as each event's column on
    the event's row (``rows`` clipped to the panel for the company): an event on one share
    class counts for every class of the company then. Includes the event's own column;
    columns < 0 are dropped. Sorted by event then column."""
    cols = np.asarray(cols, dtype=np.int64)
    ev = np.flatnonzero(cols >= 0)
    rows = np.asarray(rows, dtype=np.int64)[ev]
    e, c = company_cols(p, rows, company_at(p, rows, cols[ev]))
    return ev[e], c


def company_spread_df(p: Panel, df: pl.DataFrame, row: str, col: str = "col") -> pl.DataFrame:
    """``df`` with each row repeated for every line of the company of its column ``col`` on
    its row ``row`` (``company_spread``), ``col`` set to that line; same columns, in event
    order."""
    e, c = company_spread(p, df[row].to_numpy(), df[col].to_numpy())
    pick = pl.DataFrame({"_e": e.astype(np.int64), "_c": c.astype(np.int64)})
    return (
        df.with_row_index("_e")
        .with_columns(pl.col("_e").cast(pl.Int64))
        .join(pick, on="_e", maintain_order="right")
        .with_columns(pl.col("_c").cast(df.schema[col]).alias(col))
        .select(df.columns)
    )


def company_reduce(p: Panel, x: np.ndarray, how: str = "sum") -> np.ndarray:
    """In place on (T, N) ``x``: each entry replaced by the sum (``how="sum"``) or maximum
    (``"max"``) over the lines of its company that session (NaN propagates). Returns ``x``."""
    C = companies(p)
    fill, red = {"sum": (0.0, np.sum), "max": (-np.inf, np.max)}[how]
    for g in company_groups(p):
        sub = x[:, g].copy()
        cg = C[:, g]
        for a in range(len(g)):
            x[:, g[a]] = red(np.where(cg == cg[:, [a]], sub, fill), axis=1)
    return x


def share_splits(p: Panel) -> np.ndarray:
    """(T, N) float64 factors by which each session changes the number of shares held: 1 where
    ``Panel.split`` is a spin-off's price factor. Share counts of different sessions are compared
    through these, prices through ``Panel.split`` (rule and exceptions: ``sec.caps``)."""
    from veyra.sec import caps

    split = np.ones(p.ret.shape) if p.split is None else p.split
    return caps.share_splits(split, p.dates, p.ids)


def company_best(p: Panel, x: np.ndarray, liq: np.ndarray, has: np.ndarray) -> np.ndarray:
    """In place on (T, N) ``x``: on each session each line of a company of two or more lines
    takes the value of the company's line with the highest ``liq`` that session (the first
    such line on a tie), NaN where ``has`` is false. Returns ``x``."""
    C = companies(p)
    T = x.shape[0]
    for g in company_groups(p):
        sub, lq, cg = x[:, g].copy(), liq[:, g], C[:, g]
        for a in range(len(g)):
            same = cg == cg[:, [a]]
            best = np.argmax(np.where(same, lq, -np.inf), axis=1)
            x[:, g[a]] = np.where(has[:, g[a]], sub[np.arange(T), best], np.nan)
    return x


def end_membership_at_breaks(
    member: np.ndarray, primary: np.ndarray, breaks: np.ndarray, formation: np.ndarray
) -> None:
    """In place: a security stops being a member from an identity-break bar through the next
    formation date (its membership was decided on the other company)."""
    forms = np.flatnonzero(formation)
    for t, i in zip(*np.nonzero(breaks), strict=True):
        k = np.searchsorted(forms, t)
        stop = forms[k] + 1 if k < len(forms) else member.shape[0]
        member[t:stop, i] = False
        primary[t:stop, i] = False


def add_delisting_returns(
    dates: np.ndarray, ids: list[str], ret: np.ndarray, extra: dict, table: pl.DataFrame | None
) -> int:
    """In place: each stop's delisting return on its first missing session, in ``ret`` and
    in ``r_on`` and ``r_vwap`` (``r_id`` 0), where that session has no return. Returns the
    number placed."""
    if table is None or table.height == 0:
        return 0
    col = {s: j for j, s in enumerate(ids)}
    n = 0
    for s, d, r in table.select("security_id", "first_missing", "dlret").iter_rows():
        j = col.get(s)
        if j is None or d is None:
            continue
        t = int(np.searchsorted(dates, np.datetime64(d, "D")))
        if t >= len(dates) or dates[t] != np.datetime64(d, "D") or np.isfinite(ret[t, j]):
            continue
        ret[t, j] = r
        for c, v in (("r_on", r), ("r_vwap", r), ("r_id", 0.0)):
            if extra.get(c) is not None:
                extra[c][t, j] = v
        n += 1
    return n


def _session_vwap(ids: list[str], first: date, last: date, end: date | None) -> pl.LazyFrame:
    """Regular-session VWAP (09:30 to the close, closing auction included, price-eligible
    trades only) from the tick-trade summary. The daily bar's ``vwap`` also weights after-hours
    trades, which are not known at the close: the panel uses it only where this has no row.
    A row counts only under the ticker of the security's clean bar that day: features keyed
    to a security id from before an identity re-cut hold another company's trades (the old
    IR@2004-01-02 features held Ingersoll Rand's IR in 2022, that line's bars being TT)."""
    from veyra.intraday import trades as tr

    # ``tr.scan()`` includes the holdout parts only when the holdout is open; the sealed
    # parts (``tr.scan_holdout``) are never read here, nor sealed bars (``scan_research``)
    check_end(end)
    # matched on a 64-bit hash of (security, session, ticker): a few hundred MB less than
    # the strings over a full panel
    key = pl.struct(
        pl.col("security_id").cast(pl.String),
        pl.col("session_date").cast(pl.Date),
        pl.col("ticker").cast(pl.String),
    ).hash(seed=0)
    bar_keys = (
        prices.scan_research()
        .filter(pl.col("security_id").is_in(ids) & pl.col("date").is_between(first, last))
        .select("security_id", pl.col("date").alias("session_date"), "ticker")
        .select(key.alias("_k"))
    )
    return (
        tr.scan()
        .select("security_id", "session_date", "ticker", "vwap")
        .filter(
            pl.col("security_id").is_in(ids)
            & pl.col("session_date").is_between(first, last)
            & (pl.col("vwap") > 0)
        )
        .with_columns(key.alias("_k"))
        .join(bar_keys, on="_k", how="semi")
        .select(
            "security_id", pl.col("session_date").alias("date"), pl.col("vwap").alias("_rth_vwap")
        )
    )


BAR_COLS = ("open", "high", "low", "close", "vwap", "volume", "trades", "split", "div")
RET_COLS = ("r_on", "r_id", "r_vwap")
# 7 (2026-12-16): unknown corporate-action returns NaN, identity breaks end membership,
# delisting returns, and the input stamp in the file name.
# 8 (2026-12-17, decision 12): starts 4 years before the first evaluated session (2008),
# securities without a member day from then on left out, float fields float32 (``PRECISION``).
# 11 (2026-12-19): the company of ``primary`` is point in time (``company_keys``), from
# ``security_ciks``, which is now an input of the stamp.
# 12 (2026-12-19): ``Panel.company``, the point-in-time company per session; Liberty's
# tracking stocks are companies of their own (``cik_overrides.TRACKING_STOCKS``).
CACHE_VERSION = 12  # bump when the panel's content changes


def input_stamp(end: date | None = DEV_END, size: int = universe.SIZE, ticks: bool = True) -> str:
    """Short hash of the panel's inputs, so rebuilding one of them names a new cache file: the
    clean bars (path, size and modification time of every part through ``end``'s year), the
    tick-trade summary parts the session VWAP reads (path, size and modification time of the
    monthly files of the years ``trades.scan`` opens, through ``end``'s year: a re-keyed or
    rebuilt part changes the stamp), the universe file, the delisting table and the security
    CIKs (``company_keys``), and the
    tick-trade manifest (its rows through ``end``: session, spec, status, fetch time). Missing
    inputs hash as missing. ``ticks=False`` leaves the manifest out (the file-name stamp, see
    ``cache_path``), not the parts."""
    h = hashlib.blake2b(digest_size=4)
    last = (end or config.HOLDOUT_END).year

    def stat(p: Path) -> None:
        try:
            st = p.stat()
            h.update(f"{p.as_posix()}|{st.st_size}|{st.st_mtime_ns}\n".encode())
        except OSError:
            h.update(f"{p.as_posix()}|missing\n".encode())

    for p in sorted(prices.BARS_DIR.glob("*/*.parquet")):
        if p.parent.name.isdigit() and int(p.parent.name) <= last:
            stat(p)
    from veyra.intraday import trades as tr

    # the parts ``_session_vwap`` reads: ``tr.scan`` opens research years only while sealed
    stop = config.HOLDOUT_END.year + 1 if config.HOLDOUT_OPEN else tr.HOLDOUT_START_YEAR
    for y in range(2004, min(stop, last + 1)):
        for p in sorted(tr.parts_dir(y, tr.OUT_DIR).glob("*.parquet")):
            stat(p)

    man = tr.read_manifest() if ticks else pl.DataFrame()
    if man.height:
        if end is not None:
            man = man.filter(pl.col("session_date") <= end)
        cols = [c for c in ("session_date", "spec", "status", "fetched_at") if c in man.columns]
        h.update(man.select(cols).sort("session_date").write_csv().encode())
    stat(config.universe_path(size))
    stat(delistings.PATH)
    from veyra.sec import ciks

    stat(ciks.PATH)
    return h.hexdigest()


def cache_path(
    end: date | None = DEV_END, size: int = universe.SIZE, start: date | None = None,
    precision: str | None = None,
) -> Path:  # fmt: skip
    """File of ``cached(end, size, start, precision)``: under the universe's
    ``research_dir``, named by the panel's first and last sessions, the ``input_stamp`` of its
    inputs and, for a double-precision panel, ``_f64``."""
    first = (start or default_start()).isoformat()
    tag = "all" if end is None else end.isoformat()
    stamp = input_stamp(end, size, ticks=False)
    prec = "" if (precision or PRECISION) == "f32" else f"_{precision or PRECISION}"
    return research_dir(size) / f"panel_v{CACHE_VERSION}_{first}_{tag}_{stamp}{prec}.npz"


def tick_stamp(end: date | None = DEV_END, size: int = universe.SIZE) -> str:
    """``input_stamp`` with the tick-trade manifest: written beside the cache file (``.inputs``)
    when the panel is built, and compared on every load."""
    return input_stamp(end, size, ticks=True)


def cached(
    end: date | None = DEV_END, size: int = universe.SIZE, start: date | None = None,
    precision: str | None = None,
) -> Panel:  # fmt: skip
    """``load(end, size, start, precision)``, read from ``cache_path(...)`` (same arguments)
    if it was built before, else built and saved there. A rebuild of the clean bars, the tick-trade summary, the universe
    or the delisting table changes the file name, so a stale cache is never read (old files
    are left in place); bump ``CACHE_VERSION`` when the panel's code changes."""
    check_end(end)
    path = cache_path(end, size, start, precision)
    side = path.with_suffix(".inputs")
    if path.exists():
        now = tick_stamp(end, size)
        built = side.read_text().strip() if side.exists() else "?"
        if built != now:
            # The tick-trade summary changes on every session the download fetches, so it is
            # not in the file name (a running download would force a 16-minute rebuild per
            # call). The session VWAP of this file may be out of date: rebuild after downloads.
            log.warning(
                "panel cache %s was built from another tick-trade summary (%s, now %s): its "
                "session VWAP may be stale; delete the file to rebuild",
                path.name,
                built,
                now,
            )
        return load_file(path)
    stamp = tick_stamp(end, size)
    p = load(end, size, start, precision)
    path.parent.mkdir(parents=True, exist_ok=True)
    save(p, path)
    side.write_text(stamp)
    return p


def market_return(p: Panel, mask: np.ndarray | None = None) -> np.ndarray:
    """Equal-weighted return of the members held at the previous close: the benchmark for
    beta. Row t is the return earned over session t by the members of session t-1."""
    held = p.member if mask is None else mask
    prev = np.zeros_like(held)
    prev[1:] = held[:-1]
    r = np.where(prev, np.nan_to_num(p.ret), 0.0)
    n = prev.sum(axis=1)
    s = r.sum(axis=1, dtype=np.float64)  # summed in double precision (float64 result)
    return np.divide(s, n, out=np.zeros(p.T), where=n > 0)


_ARRAYS = ("dates", "ret", "logp", "dv", "suspect", "member", "primary", "sic2", "formation")


def save(p: Panel, path) -> None:
    """Write the panel to an .npz file (for worker processes and the cache)."""
    opt = {k: getattr(p, k) for k in BAR_COLS + RET_COLS + ("company",)
           if getattr(p, k) is not None}  # fmt: skip
    np.savez(
        path,
        **{k: getattr(p, k) for k in _ARRAYS},
        **opt,
        ids=np.array(p.ids),
        cik=np.array(["" if c is None else c for c in p.cik]),
    )


def load_file(path) -> Panel:
    """The panel of a ``save`` file. Its arrays are memory-mapped read-only (``_mapped``):
    processes share one copy through the page cache, and writing to one fails."""
    z = np.load(path, allow_pickle=False)
    m = _mapped(path)

    def get(k):
        return m[k] if k in m else z[k]

    opt = {k: get(k) for k in BAR_COLS + RET_COLS + ("company",) if k in z.files}
    return Panel(
        **{k: get(k) for k in _ARRAYS},
        **opt,
        ids=[str(i) for i in z["ids"]],
        cik=[str(c) or None for c in z["cik"]],
    )


def _mapped(path) -> dict[str, np.ndarray]:
    """Read-only memory maps of the numeric members of an .npz written by ``np.savez``, which
    stores each member uncompressed as a .npy file: the array starts after the member's zip
    local header and its .npy header. (Most start at an offset that is not a multiple of
    their item size; numpy handles such unaligned arrays, a little more slowly.)"""
    out = {}
    with zipfile.ZipFile(path) as zf, open(path, "rb") as fh:
        for info in zf.infolist():
            if info.compress_type != zipfile.ZIP_STORED or not info.filename.endswith(".npy"):
                continue
            fh.seek(info.header_offset)
            head = fh.read(30)
            if head[:4] != b"PK\x03\x04":
                continue
            name_len, extra_len = struct.unpack("<HH", head[26:30])
            fh.seek(info.header_offset + 30 + name_len + extra_len)
            version = np.lib.format.read_magic(fh)
            if version not in ((1, 0), (2, 0)):
                continue
            read = np.lib.format.read_array_header_1_0 if version == (1, 0) else (
                np.lib.format.read_array_header_2_0)  # fmt: skip
            shape, fortran, dtype = read(fh)
            if dtype.hasobject or dtype.kind not in "biufcmM" or 0 in shape:
                continue
            mm = np.memmap(path, dtype=dtype, mode="r", offset=fh.tell(), shape=shape,
                           order="F" if fortran else "C")  # fmt: skip
            out[info.filename[:-4]] = np.asarray(mm)  # a plain read-only ndarray view
    return out
