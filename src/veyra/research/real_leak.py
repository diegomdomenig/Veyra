"""Look-ahead check of an alpha on the real data: a second world that ends on a chosen day.

``leak.check_alpha`` perturbs synthetic prices, so it cannot test an alpha on filings, news,
events, links or trade features: their tables hold nothing for made-up securities. Here the
alpha runs on the real inputs twice: on everything, and in a world that ends on a session
``c``. A score that uses only what was known on its day is the same in both worlds on every
row up to ``c``. :func:`check` returns the differences as problems (empty = passed).

**The world that ends at c** (:class:`World`)

- *Panel.* It stops ``PAD`` sessions after ``c``, and those rows hold only their dates (the
  trading calendar is known ahead): no bar, no member. For an alpha that decides at 15:30
  (``same_day``: ``r2_`` and ``lab_`` names and bare functions) the post-15:30 fields of row
  ``c`` are moved too, consistently, as in ``leak``: the close by a random factor per name,
  the returns and log price with it, high, low, VWAP and volumes at random; the 15:30
  snapshot stays. For an alpha that decides at 09:25 (``Alpha.at == "open"``) every field of
  row ``c`` is moved, the open and ``r_on`` too, and some names have no bar that day; the
  snapshot of 09:25, the splits and dividends of the day and the members stay.
  The ideas of the lab (a context with ``on_time``) decide for the closing auction at 15:45: in
  their world what came out from 15:30 to 15:45 of ``c`` is there too, and the prices of 15:45. In
  the world of 15:30 these prices are empty on ``c``.
- *Tables.* Every parquet file under the data root is cut to the rows known at ``c``, by the
  rule :data:`RULES` gives for it, or, without a rule, by its ``known`` or ``avail`` column.
  Columns that hold today's value of something that changed later (:class:`Rule`, ``blank``)
  are emptied. polars is met where it opens a file (:class:`_Native`), so it does not matter
  by which name a reader was called. At 09:25 the rows of ``c`` itself stay only where
  ``veyra.research.timing`` can tell that they were out by then; the same rules give ideas their
  rows (``ctx.events``). Of ``c``'s rows by session only what is named ``_0925``, the split and the
  dividend stay.
- *Not covered.* What is read but not cut is a problem of the kind ``NOT_COVERED``, never a
  pass: a table without a rule and without such a column, any other format (csv, json, ipc,
  npy, zip, pickle, sqlite, a file through SQL), any file outside the data root, another
  process, a connection, a library that opens files by itself (``_NATIVE_LIBS``), and tables
  a module or a closure already held before the alpha ran (:func:`carried`).
- *Caches.* The derived arrays (``derived``, ``fund``, ``snapshot``, dx, rx, ix, r2) go to a
  scratch folder outside the data root that starts empty, so they are computed again from the
  cut inputs; caches inside modules (``_FRAME = {}``, ``functools.cache``, ``global X``) are
  emptied before and after, also those of an idea of the lab (``veyra.lab._idea*``). Nothing is written into the data root: an attempt raises.
- *Per-session arrays from intraday data* (:data:`SESSION_ARRAYS`) take many minutes to
  compute again. They hold row t's value of session t, so the stored array is cut at ``c``
  (and row ``c`` moved where it is not known by 15:30) instead of rebuilt.
- *The library's helpers* (``alphas/dx``, ``ix``, ``rx``) give rows by the 15:30 rule. In the world
  of 09:25 they are computed from tables cut at 09:25, so their row ``c`` differs from the full
  data's wherever something came out in between: an open alpha that reads them without
  ``ctx.by_now`` (one session later) is found here. ``ctx.fund``, ``ctx.news_count`` and
  ``ctx.macro`` give each kind its own.

**Before a problem is reported** the alpha is computed once more on the full data with empty
caches. When that already differs from the first score, the stored arrays are out of date or
the alpha is not reproducible, and that is what the problem says.

A handful of differences scattered over years far before the cut can also be an alpha that picks
among equal values by the order of the rows in a file (a sort without a second key): not a
look-ahead, but its scores change when the file is written again.

**What it cannot see**

- A leak that shows on no row near the two cuts: rare events, or a fault confined to some
  years, tables or code paths. More ``cuts`` find more.
- Wrong dates and later corrections inside a table: it trusts ``known``. A news article is read
  in its last version (0.1-0.5% are edited more than a day later); an alpha that uses the time
  of that edit is told "not ruled out" when it matters (:func:`_late_edits`). Tables marked
  ``static`` (which CIK, CUSIP or name belongs to a security, release calendars) are read as
  they are today, and so are word lists and stored model answers (``PLAIN_FILES``); what a
  language model remembers of the future is in its answers.
- Hindsight in the code: constants, name lists, periods and signs chosen after seeing results.
- The builders: of the panel (prices, universe), of the clean tables and of the arrays in
  ``SESSION_ARRAYS``.
- Which securities ever become members (the panel's columns), unless ``future_members=True``.
- The names, number and sizes of files in a folder; market cap before the close of a company with two
  share classes, which holds the other class at its close (:meth:`World.one_company`).
- Use of the day's close by an alpha that is neither ``r2_`` nor ``lab_``: those decide at the
  close, so it is allowed to them.

    from veyra.research import real_leak
    p, ctx, _ = library._setup()
    problems = real_leak.check(alphas.get("r2_..."), p, ctx)
    real_leak.explain(alphas.get("r2_..."), p, ctx, "2015-10-30")  # which input does it
"""

from __future__ import annotations

import ast
import atexit
import fnmatch
import functools
import gc
import hashlib
import importlib
import os
import re
import shutil
import sys
import tempfile
import types
import warnings
from collections import OrderedDict
from collections.abc import Callable, Iterable, Iterator, Mapping
from contextlib import contextmanager, suppress
from dataclasses import dataclass, fields
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl
from scipy.stats import rankdata

from veyra import config
from veyra.research import fund_ontime, snapshot, timing
from veyra.research import panel as P
from veyra.research.alphas.base import SNAP_0925, SNAP_1545, Alpha, Ctx
from veyra.research.leak import FULL_DAY, SUSPECT_FLIP, SUSPECT_LOG
from veyra.research.panel import Panel

AlphaFn = Callable[[Panel, Ctx], np.ndarray]

MOVE = 0.15  # row c's close moves by up to exp(+-MOVE)
PAD = 25  # empty sessions kept after c: "the next session", "the last session of the month"
# Differences below RTOL x the row's spread are rounding: in single precision a mean of 2,000 names
# moves by some 1e-5 of it. A smaller leak that decides the order of names counts all the same
# (``_reordered``)
RTOL = 1e-4
SAME_DIGITS = 1e-6  # relative: market caps this close are one value in single precision
MCAP_NOW = {  # key of ``Ctx`` -> (the ideas' market cap, price over the close)
    "mcap_1545": (True, "q_1545"), "mcap_1530_on_time": (True, "q_1530"), "mcap_1530": (False, "q_1530"),
}  # fmt: skip
FEW_CHANGES = 20  # a cut on whose session fewer scores change is replaced by a busier one
NO_BAR = 0.05  # share of names without a bar on row c, in a world of 09:25
# Worlds kept between calls (their caches are files in the scratch folder). An idea for both auctions
# has six: with fewer, each would be thrown away before the next idea needs it
KEEP_WORLDS = 8
# A folder where the fundamentals of a cut world are kept for other processes (the market cap takes 20
# to 30 s to make, and many ideas use it). None: every process makes its own. The lab sets it
SHARED: Path | None = None


# --------------------------------------------------------------------------- the tables' rules


@dataclass(frozen=True)
class Rule:
    """How a table is cut at session c. ``kind``:

    - ``known``: rows whose date ``col`` is on or before c (the first session that may use them),
      at 15:45 also those of the last quarter of an hour (``timing.between``);
    - ``stamp``: rows whose UTC time ``col`` is before c's decision time (15:30 or 15:45 New York);
    - ``filed``: SEC rows with a ``filed`` date: filed before c, or on c and accepted before
      that time (looked up by accession in ``filings.parquet``);
    - ``accepted``: ``filings.parquet`` itself, by the same rule;
    - ``via``: rows without a date whose ``col`` is among the rows of ``parent`` known at c;
    - ``vintage``: ``known``, or for backfilled rows ``known_est``; an end after c is unknown;
    - ``bars``: a daily bar per ``col`` session: through c, and c's own bar moved at 15:30; of
      later ones only a dividend that was declared by c;
    - ``session``: intraday sums per ``col`` session: the same, by column name;
    - ``formation``: made at the close of ``col``, or public by the end of that day: before c, and c
      itself for an alpha that decides at the close;
    - ``dividends``: declared before c, or gone ex by c (on c itself too, as ``formation``);
    - ``static``: not cut (``why`` says what it is).

    At 09:25 the rows of all kinds but the last follow ``timing.TABLES``.

    ``blank``: columns that hold today's value, not the value of the day: emptied. ``clip``:
    end dates that move with time: at most c; a span (``start``: the columns of its beginning)
    that begins after c stays as it is. ``later``: (column, date column, days): emptied unless
    that date plus ``days`` is on or before c. ``basis``: values in the share basis of today
    (``World._<basis>_as_of_c``). ``edited``: (time of the last edit, days until it, date): a later
    edit has not happened yet."""

    kind: str
    col: str = ""
    parent: str = ""
    blank: tuple[str, ...] = ()
    clip: tuple[str, ...] = ()
    start: tuple[str, ...] = ()
    later: tuple[tuple[str, str, int], ...] = ()
    basis: str = ""
    edited: tuple[str, ...] = ()
    why: str = ""


_ID = "identity map, fitted on the whole history"
_CUSIPS = Rule("static", clip=("to_period",), start=("from_period",),
               blank=("n_quarters", "n_ok", "n_both", "value"), why=_ID)  # fmt: skip
# First match wins; patterns are relative to the data root. A table that is not here is cut on
# its ``known`` or ``avail`` column.
RULES: list[tuple[str, Rule]] = [
    # prices and intraday data
    ("clean/bars/*/*.parquet", Rule("bars", "date")),
    ("clean/price_events.parquet", Rule("formation", "date")),
    ("clean/delistings.parquet", Rule("known", "first_missing")),
    ("clean/intraday/daily_features.parquet", Rule("session", "session_date")),
    ("clean/intraday/parts/*/*.parquet", Rule("session", "session_date")),
    ("clean/intraday/premarket*/*.parquet", Rule("session", "session_date")),
    ("clean/intraday/preclose*/*.parquet", Rule("session", "session_date")),
    ("clean/intraday/trades/parts*/*/*.parquet", Rule("session", "session_date")),
    ("raw/dividends.parquet", Rule("dividends", blank=("historical_adjustment_factor",),
                                    basis="dividends")),
    # identities and calendars
    ("clean/security_master.parquet",
     Rule("static", clip=("last_date",), start=("first_date",), blank=("n_bars",),
          basis="tickers", why=_ID)),
    ("clean/ticker_map.parquet",
     Rule("static", clip=("end_date",), start=("start_date",), blank=("n_bars", "n_obs"),
          why=_ID)),
    # (a CIK that files only later belongs to the time after its first filing)
    ("clean/sec/security_ciks.parquet",
     Rule("static", clip=("last",), start=("first", "filer_since"), blank=("months",), why=_ID)),
    ("clean/sec/filing_ciks.parquet", Rule("via", "accn", parent="clean/sec/filings.parquet")),
    ("clean/sec/cusip_map.parquet", _CUSIPS),
    ("clean/sec/13f_text/cusip_map_text.parquet", _CUSIPS),
    ("clean/sec/adv/adv_13f_map.parquet", Rule("static", blank=("n_13f_filings",), why=_ID)),
    ("clean/sec/adv/adv_ciks.parquet",
     Rule("static", clip=("last",), start=("first",), blank=("n",), why=_ID)),
    ("clean/links/gvkey_bridge.parquet", Rule("static", why=_ID)),
    ("clean/links/customer_matches.parquet", Rule("static", why="customer name to security")),
    ("clean/alt/gov/name_index.parquet",
     Rule("static", clip=("last",), start=("first",), why=_ID)),
    ("clean/alt/wikipedia/article_map.parquet",
     Rule("static", clip=("valid_to",), start=("valid_from",), why=_ID)),
    ("clean/alt/patents/cpc_titles.parquet", Rule("static", why="names of patent classes")),
    ("clean/alt/patents/wipo_field_titles.parquet", Rule("static", why="names of fields")),
    ("clean/macro/series.parquet",
     Rule("static", blank=("observation_end", "last_updated", "n_vintages"),
          why="list of series")),
    ("clean/macro/releases.parquet", Rule("static", why="release calendar, published ahead")),
    ("clean/macro/fomc.parquet", Rule("fomc")),
    ("clean/sec/events_russell.parquet", Rule("static", why="calendar, published ahead")),
    ("universe/top*.parquet", Rule("formation", "formation_date")),
    # SEC tables without ``known``
    ("clean/sec/filings.parquet", Rule("accepted")),
    ("clean/sec/facts.parquet", Rule("filed")),
    ("clean/sec/facts_ext.parquet", Rule("filed")),
    ("clean/sec/events_parties.parquet", Rule("filed")),
    ("clean/sec/fsds/statement_values.parquet", Rule("filed")),
    ("clean/sec/stakes_persons.parquet",
     Rule("via", "accn", parent="clean/sec/stakes_filings.parquet")),
    ("clean/sec/events_ipos.parquet", Rule("known", "first_date")),
    ("clean/sec/events_sp500.parquet",
     Rule("known", "known", later=(("trade_day", "trade_day", 1), ("trade_basis", "trade_day", 1),
                                   ("trade_volume_ratio", "trade_day", 1)))),
    ("clean/sec/nport_flows.parquet", Rule("known", "known", blank=("latest",))),
    # macro vintages
    ("clean/macro/vintages.parquet", Rule("vintage")),
    ("clean/macro/finra_margin.parquet", Rule("vintage")),
    # alternative data: today's values
    ("clean/alt/bea/io_links.parquet", Rule("known", "known_est")),
    ("clean/alt/fda/recalls.parquet", Rule("known", "known", blank=("status", "termination_date"))),
    ("clean/alt/trials/events.parquet",
     Rule("known", "known", blank=("status", "enrollment", "primary_completion_date"))),
    # a study's record is the version posted on its last update: public from the day after
    ("clean/alt/trials/studies.parquet",
     Rule("formation", "first_post_date",
          later=(*((k, "last_update_post_date", 1) for k in (
                 "status", "why_stopped", "start_date", "primary_completion_date",
                 "primary_completion_type", "completion_date", "enrollment", "enrollment_type",
                 "collaborators", "collaborator_classes", "has_results", "last_update_post_date",
                 "last_update_submit_date", "status_verified_month")),
                 ("results_first_post_date", "results_first_post_date", 1),
                 ("results_first_submit_date", "results_first_post_date", 1)))),
    ("clean/alt/patents/patent_firms.parquet",
     Rule("known", "known", blank=("cites_total",),
          later=(("xi_nominal", "xi_known", 1), ("xi_real", "xi_known", 1)))),
    ("clean/alt/patents/weekly.parquet",
     Rule("known", "known", later=(("xi_nominal", "xi_known", 1), ("xi_real", "xi_known", 1)))),
    # Benzinga: ``known_best`` corrects ``known`` with the SEC's acceptance time. EPS is in the
    # share basis of a later day (``split_after``); ``sec_eps`` comes with the 10-Q, undated
    ("clean/benzinga/earnings.parquet",
     Rule("known", "known_best", blank=("sec_eps", "split_source"), basis="eps",
          edited=("last_updated", "updated_after_days", "date"),
          later=tuple((k, "sec_known", 0) for k in (
              "sec_accepted", "sec_gap_days", "sec_same_day", "sec_session_agree",
              "sec_known_agree", "sec_minus_bz_minutes", "sec_known")))),
    ("clean/benzinga/news.parquet", Rule("known", "known", edited=("last_updated",))),
    ("clean/benzinga/news_body/*.parquet",
     Rule("via", "id", parent="clean/benzinga/news.parquet")),
    ("clean/links/mcap_quarter_end.parquet", Rule("formation", "period")),
    # tables other research rounds built
    ("research/r2_edgar/typed_events.parquet", Rule("stamp", "ts")),
    ("research/news_jev/*.parquet", Rule("stamp", "published")),
    ("research/intraday/r2_earnings/paths.parquet", Rule("known", "session")),
    ("research/intraday/r2_earnings/analyst_articles.parquet", Rule("stamp_ny", "ny")),
    ("research/dx_ev2/*plan_dates*.parquet",
     Rule("via", "accn", parent="clean/sec/insider_trades.parquet")),
    ("research/fs88/*.parquet", Rule("via", "accn", parent="clean/sec/filings.parquet")),
]  # fmt: skip

# Articles as last edited: no value of the edit time is right for one edited after the cut. It
# is set to the day after; an alpha that reads the column runs once more without those rows
EDITED = {"clean/benzinga/news.parquet": "last_updated"}

# Folders of data/research that are inputs, not caches of this panel: read through the rules
# above instead of being computed again.
INPUT_DIRS = ("r2_edgar", "news_jev", "llm", "intraday", "dx_ev2", "fs88", "numba_cache")

# Files read by other means than polars or np.load that carry no dates to check
# (word lists; model answers, whose units are dated by the table they are joined to)
PLAIN_FILES = ("raw/sec/text/lm/*", "research/intraday/bars5/*/meta.json", "research/numba_cache/*",
               "research/llm/*")  # fmt: skip

# (module, function, prefix of the stored name): functions of (p, ..., name, ...) returning a
# stored (T, N) array whose row t is a statistic of session t alone, too slow to compute again:
# the stored array is cut
_IX = "veyra.research.alphas.ix._ix_data"
SESSION_ARRAYS = (
    (_IX, "_cached", ""),  # tr_*, ft_*: the tick-trade summary and the minute-bar features
    (_IX, "bars", "bs_"),
)

# Column names of session tables: prices that move with the close, and values that include
# trading after the close (not known at the close either). What is known on the day itself:
# ``timing.known_same_day``
_CLOSE = re.compile(r"close(?!.*(volume|share|time|source))")
_AFTER = re.compile(r"post|_all$")


# --------------------------------------------------------------------------- cutting a table


def _rel(path) -> str | None:
    """Path relative to the data root (posix), None when it is elsewhere."""
    try:
        full = os.path.normcase(os.path.abspath(os.fspath(path)))
    except TypeError:
        return None
    root = os.path.normcase(os.path.abspath(config.DATA_DIR))
    if not full.startswith(root + os.sep):
        return None
    return os.path.abspath(os.fspath(path))[len(root) + 1 :].replace(os.sep, "/")


def rule_of(rel: str, columns: Iterable[str]) -> Rule | None:
    """The rule of a table (relative path) with these columns; None when it has none."""
    for pat, r in RULES:
        if fnmatch.fnmatch(rel, pat):
            return r
    for c in ("known", "avail"):
        if c in columns:
            return Rule("known", c)
    return None


def _factor(ids: pl.Expr, seed: int) -> pl.Expr:
    """exp(u), u uniform in +-MOVE, from the security id: the same in every table."""
    u = ids.hash(seed).cast(pl.Float64) / 2.0**64
    return ((2.0 * u - 1.0) * MOVE).exp()


def _before(col: str, dtype, moment: datetime) -> pl.Expr:
    """``col`` (a datetime, with or without a time zone) before ``moment`` (UTC)."""
    lit = pl.lit(moment.replace(tzinfo=None)).cast(pl.Datetime("us"))
    c = pl.col(col)
    if getattr(dtype, "time_zone", None):
        c = c.dt.convert_time_zone("UTC").dt.replace_time_zone(None)
    return c.cast(pl.Datetime("us")) < lit


# --------------------------------------------------------------------------- the cut world


def _ciks_of(p: Panel) -> list[set[str]]:
    """Every CIK each security of the panel has carried (a tracking stock leaves its parent)."""
    out = [{k} if k else set() for k in p.cik or [None] * p.N]
    f = config.DATA_DIR / "clean" / "sec" / "security_ciks.parquet"
    if f.exists():
        pos = {s: j for j, s in enumerate(p.ids)}
        for s, k in _SCAN(f).select("security_id", "cik").collect().iter_rows():
            if s in pos and k:
                out[pos[s]].add(k)
    return out


def _array_fields() -> tuple[str, ...]:
    return tuple(f.name for f in fields(Panel) if f.name not in ("ids", "cik"))


class CutPanel(Panel):
    """A ``Panel`` whose arrays are cut (and moved) when first read. ``dataclasses.replace``
    and assignment work as on a ``Panel``."""


def _lazy(name: str) -> property:
    def get(self):
        d = self.__dict__
        if name not in d:
            if "_world" not in d:
                raise AttributeError(name)
            d[name] = d["_world"].panel_field(name)
        return d[name]

    def put(self, v):
        self.__dict__[name] = v

    return property(get, put)


for _n in _array_fields():
    setattr(CutPanel, _n, _lazy(_n))


class _Snap(Mapping):
    """The snapshots of a cut panel. 15:30 and 15:45: the raw fields cut, what hangs on the close of c
    computed again from the cut panel; row c is empty in the world of an earlier decision.
    09:25: cut; row c stays, it holds nothing of that day's session."""

    _ALL = SNAP_0925 + SNAP_1545 + snapshot.FIELDS

    def __init__(self, world: World, given: Mapping[str, np.ndarray] | None):
        self.w, self.given, self.done = world, given, {}

    def __contains__(self, name) -> bool:
        if name not in self._ALL:
            return False
        last = "last_" + name[-4:]
        return self.given is None or name in self.given or (last in self.given and "0925" not in last)

    def __iter__(self):
        return iter(n for n in self._ALL if n in self)

    def __len__(self) -> int:
        return sum(1 for _ in self)

    def __getitem__(self, name: str) -> np.ndarray:
        if name not in self:
            raise KeyError(name)
        if name not in self.done:
            self.done[name] = self._cut(name, name[-4:])
        return self.done[name]

    def _cut(self, name: str, hour: str) -> np.ndarray:
        w = self.w
        src = self.given if self.given is not None else (
            w.base_snapshot() if hour == "1530" else w.base_other(hour))  # fmt: skip
        too_late = hour != "0925" and (w.morning or (hour == "1545" and w.when == "close_1530"
                                                     and w.same_day))  # fmt: skip
        if too_late and name in src:
            return w.rows(src[name], f"snap_{name}", lambda x: x * np.nan)
        if name in src and not name.startswith("q_"):  # known then: what the close of c leaves
            return w.rows(src[name], f"snap_{name}")
        v = snapshot.derive(w.p, {"last_1530": self["last_" + hour]})[name.replace(hour, "1530")]
        return w.store(f"snap_{name}", v)


class World:
    """The inputs as they stood on session row ``c`` of panel ``p`` (see the module docstring).
    ``at``: the alpha decides at 09:25 of c (``"open"``), else at the close, with ``same_day`` at
    15:30, or at 15:45 when ``ctx`` is the lab's (``Ctx.on_time``). ``cut=False`` is the full data with empty caches (the control run); ``drop_edited`` leaves
    out the articles edited after c (:func:`_late_edits`); ``uncut`` names tables
    (relative paths) or ``"panel"`` to leave whole (:func:`explain`)."""

    def __init__(self, p: Panel, ctx: Ctx, c: int, same_day: bool, *, cut: bool = True,
                 future_members: bool = False, uncut: Iterable[str] = (), seed: int = 0,
                 drop_edited: bool = False, at: str = "close"):  # fmt: skip
        self.base, self.base_ctx = p, ctx
        self.at, self.morning = at, at == "open"
        self.c = int(c)
        self.n = self.c + 1  # rows with data
        self.T = min(self.n + PAD, p.T) if cut else self.n
        self.day: date = p.dates[self.c].astype("datetime64[D]").item()
        # its decision as ``timing`` names it
        self.when = "close" if at == "close" and same_day and ctx.on_time else (
            "open" if self.morning else "close_1530")  # fmt: skip
        self.moment = timing.moment(self.day, self.when)
        self.same_day, self.cut, self.seed = same_day or self.morning, cut, seed + 1000 * self.c
        self.uncut = set(uncut)
        self.drop_edited = drop_edited  # leave out the articles edited after c
        self.dir = Path(tempfile.mkdtemp(prefix="leak_", dir=_scratch()))
        self.read: dict[str, str] = {}  # tables read -> kind of cut
        self.unmapped: set[str] = set()  # tables without a date of knowledge
        self.uncovered: set[str] = set()  # what was read or run past the cut
        self.dated: set[str] = set()  # tables of events the alpha's own code read (``_late_rows``)
        self._f: np.ndarray | None = None
        self._early: pl.Series | None = None
        self._via: dict[tuple[str, str], pl.Series] = {}
        self._keys: dict[str, tuple[pl.Series, pl.Series] | pl.Series] = {}
        self._times: tuple[pl.DataFrame, pl.DataFrame] | None = None
        self.shared_as: str | None = None  # this world in the names of the files in ``SHARED``
        self.made: dict[str, np.ndarray] = {}  # to be written there
        self.gone: np.ndarray | None = None
        if cut and future_members:
            here = np.asarray(p.member[: self.T]).any(axis=0)
            # the other share classes of a member stay: its market cap counts them
            ciks = _ciks_of(p)
            own = {k for ks, m in zip(ciks, here, strict=True) if m for k in ks}
            self.gone = ~here & ~np.array([bool(ks & own) for ks in ciks])
        self.p = CutPanel.__new__(CutPanel)
        self.p.__dict__.update(ids=p.ids, cik=p.cik, _world=self)
        self.ctx = self._context()

    # ---- the panel
    def factor(self) -> np.ndarray:
        """(N,) move of row c's close, by security id."""
        if self._f is None:
            ids = pl.DataFrame({"i": pl.Series(self.base.ids, dtype=pl.String)})
            self._f = ids.select(_factor(pl.col("i"), self.seed).alias("f"))["f"].to_numpy()
        return self._f

    def no_bar(self) -> np.ndarray:
        """(N,) names without a bar on row c in a world of 09:25: nobody knows then who trades."""
        ids = pl.DataFrame({"security_id": pl.Series(self.base.ids, dtype=pl.String)})
        return ids.select(self._no_bar())["security_id"].to_numpy()

    def _no_bar(self) -> pl.Expr:
        return pl.col("security_id").hash(self.seed + 1) < int(NO_BAR * 2.0**64)

    def store(self, name: str, a: np.ndarray) -> np.ndarray:
        """``a`` read-only: a memory map of a scratch file (not private memory) unless small."""
        if a.nbytes < 1 << 20:
            a = np.array(a)
            a.flags.writeable = False
            return a
        f = self.dir / "panel" / f"{name}.npy"
        f.parent.mkdir(exist_ok=True)
        if f.exists():  # it may still be mapped, and Windows would refuse the write
            f = f.with_name(f"{name}_{len(os.listdir(f.parent))}.npy")
        np.save(f, a)
        return np.asarray(_NP_LOAD(f, mmap_mode="r"))

    def rows(self, a: np.ndarray, name: str, last: Callable | None = None) -> np.ndarray:
        """The (T, N) array ``a`` through row c, ``last`` applied to that row, then empty rows;
        with ``future_members`` the columns of later members are empty too."""
        x = np.asarray(a)[: self.n]
        if not self.cut:
            return x
        empty = np.nan if x.dtype.kind == "f" else False if x.dtype.kind == "b" else -1
        # (in the order of the original: a mean over a row of single precision adds its numbers in
        # that order, and another one rounds otherwise)
        fortran = x.flags.f_contiguous or np.asarray(a).flags.f_contiguous
        y = np.full((self.T, x.shape[1]), empty, dtype=x.dtype, order="F" if fortran else "C")
        y[: self.n] = x
        if name == "company":  # who owns a line is carried on, as in the panel
            y[self.n :] = x[-1]
        elif self.gone is not None:
            y[:, self.gone] = empty
        if last is not None:
            y[self.c] = last(y[self.c])
        return self.store(name, y)

    def panel_field(self, name: str) -> np.ndarray | None:
        a = getattr(self.base, name)
        if a is None:
            return None
        if np.ndim(a) == 1:  # the sessions and the formation dates: a calendar
            return np.asarray(a)[: self.T]
        late = (*FULL_DAY, "suspect", *(("open", "r_on") if self.morning else ()))
        moved = self.same_day and "panel" not in self.uncut and name in late
        return self.rows(a, name, functools.partial(self._moved, name) if moved else None)

    def _moved(self, name: str, r: np.ndarray) -> np.ndarray:
        if self.morning:
            return self._moved_all(name, r)
        f = self.factor()
        with np.errstate(all="ignore"):
            if name == "close":
                return (r.astype(np.float64) * f).astype(r.dtype)
            if name in ("ret", "r_id"):
                return ((1.0 + r.astype(np.float64)) * f - 1.0).astype(r.dtype)
            if name == "logp":
                return r + np.log(f)
            rng = np.random.default_rng(self.seed + sum(map(ord, name)))
            if name == "suspect":
                big = np.abs(np.log1p(np.asarray(self.p.ret[self.c], np.float64))) > SUSPECT_LOG
                return (r | big) ^ (rng.random(r.size) < SUSPECT_FLIP)
            g = np.exp(rng.uniform(-MOVE, MOVE, r.size))
            if name == "r_vwap":
                return ((1.0 + r.astype(np.float64)) * g - 1.0).astype(r.dtype)
            return (r.astype(np.float64) * g).astype(r.dtype)

    def _moved_all(self, name: str, r: np.ndarray) -> np.ndarray:
        """Row c of a field in a world of 09:25: every price, return and volume of the day."""
        f, rng = self.factor(), np.random.default_rng(self.seed + sum(map(ord, name)))
        g = np.exp(np.random.default_rng(self.seed + 7).uniform(-MOVE, MOVE, r.size))  # the open's
        by = {"close": f, "ret": f, "logp": f, "r_id": f / g, "open": g, "r_on": g}.get(name)
        if name == "suspect":
            return (r ^ (rng.random(r.size) < SUSPECT_FLIP)) & ~self.no_bar()
        if by is None:
            by = np.exp(rng.uniform(-MOVE, MOVE, r.size))
        x = r.astype(np.float64)
        with np.errstate(all="ignore"):
            if name == "logp":
                x = x + np.log(by)
            elif name in ("ret", "r_id", "r_on", "r_vwap"):
                x = (1.0 + x) * by - 1.0
            else:
                x = x * by
        return np.where(self.no_bar(), np.nan, x).astype(r.dtype)

    # ---- the context
    def base_other(self, hour: str) -> Mapping[str, np.ndarray]:
        """The full panel's snapshot of 09:25 or 15:45, found before the world is entered."""
        k = (id(self.base), hour)
        if _SNAPSHOTS.get(k, (None,))[0] is not self.base:
            from veyra.research import closing, opening

            source = opening if hour == "0925" else closing
            with _outside(), _no_writes():
                _SNAPSHOTS[k] = (self.base, source.snapshot_arrays(self.base))
        return _SNAPSHOTS[k][1]

    def base_snapshot(self) -> Mapping[str, np.ndarray]:
        """The full panel's snapshot (memory maps), found before the world is entered."""
        k = id(self.base)
        if _SNAPSHOTS.get(k, (None,))[0] is not self.base:
            _SNAPSHOTS.clear()
            try:
                with _no_writes():
                    _SNAPSHOTS[k] = (self.base, snapshot.arrays(self.base))
            except Exception as e:  # noqa: BLE001 - raised if the alpha asks for it
                _SNAPSHOTS[k] = (self.base, e)
        v = _SNAPSHOTS[k][1]
        if isinstance(v, Exception):
            raise v
        return v

    def base_mcap(self, own: bool = False) -> np.ndarray | None:
        """The full panel's market capitalisation, found before the world is entered. ``own``: the
        ideas' (``fund_ontime``)."""
        k = (id(self.base), own)
        if _MCAPS.get(k, (None,))[0] is not self.base:
            for old in [x for x, v in _MCAPS.items() if v[0] is not self.base]:
                del _MCAPS[old]
            _MCAPS[k] = (self.base, None)
            from veyra.research import fund

            with suppress(Exception), _no_writes():
                f = _scratch() / f"mcap_{k[0]}{'_own' if own else ''}.npy"
                np.save(f, fund_ontime.load(self.base, "mcap", "close") if own
                        else fund.load(self.base, ["mcap"])["mcap"])  # fmt: skip
                _MCAPS[k] = (self.base, _NP_LOAD(f, mmap_mode="r"))
        return _MCAPS[k][1]

    def _shared_as(self) -> str | None:
        """This world in ``SHARED``: all that its fundamentals come from, the panel, the tables, the
        cut and the code. None for a world that is not the usual one."""
        odd = (not self.cut or self.gone is not None or self.uncut or self.drop_edited
               or self.base_ctx._fund is not None)  # fmt: skip
        if SHARED is None or odd:
            return None
        from veyra.research import fund, sources
        from veyra.sec import filings, fundamentals

        code = ("veyra.research.real_leak", "veyra.research.timing", "veyra.research.fund_ontime",
                "veyra.research.panel", "veyra.sec.ciks", "veyra.sec.filings")  # fmt: skip
        with _outside():
            tables = [fundamentals.FACTS_PATH, filings.FILINGS_PATH, filings.FILING_CIKS_PATH]
            key = (fund._dir(self.base).name, fund._stamp(), fund._stamp(tables), sources.own_code(code),
                   self.c, self.T, self.when, self.same_day, self.seed)  # fmt: skip
        return f"{self.day}_{self.at}_{hashlib.blake2b(repr(key).encode(), digest_size=8).hexdigest()}"

    def shared(self, name: str, make: Callable[[], np.ndarray]) -> np.ndarray:
        """``make()``, read-only, or what another process wrote of the same world."""
        if self.shared_as is None:
            return make()
        with _outside(), suppress(OSError, ValueError):
            return _NP_LOAD(SHARED / f"{name}_{self.shared_as}.npy", mmap_mode="r")
        self.made[name] = out = make()
        return out

    def _keep_made(self) -> None:
        """Write what was made, once the world is left: inside it nothing writes into the data. What
        older tables or code gave of the same name and cut goes (40-70 MB each)."""
        made, self.made = self.made, {}
        for name, a in made.items():
            f = SHARED / f"{name}_{self.shared_as}.npy"
            tmp = f.with_name(f"{f.stem}.{os.getpid()}.tmp.npy")
            with suppress(OSError):  # (another process was first, or the disk is full)
                f.parent.mkdir(parents=True, exist_ok=True)
                np.save(tmp, a)
                os.replace(tmp, f)
            for old in f.parent.glob(f"{f.stem.rsplit('_', 1)[0]}_*.npy"):
                if old != f and ".tmp" not in old.name:
                    with suppress(OSError):  # (another process still has it open)
                        old.unlink()

    def one_company(self, mcap: np.ndarray, own: bool = False) -> np.ndarray:
        """``mcap`` with row c of companies with several share classes set to the full data's
        value moved with the line's own close, so that ``mcap_1530`` stays put as for other
        companies. (It holds the other class at its close of that day instead of at 15:30:
        some basis points of the market cap of about 20 names, left out of the check.)"""
        base, co = self.base_mcap(own), self.p.company
        if base is None or co is None or not self.same_day or not self.cut or self.morning:
            return mcap
        here = np.where(np.isfinite(np.asarray(self.p.close[self.c])), co[self.c], -1)
        ids, n = np.unique(here[here >= 0], return_counts=True)
        cols = np.flatnonzero(np.isin(here, ids[n > 1]))
        mcap[self.c, cols] = np.asarray(base[self.c])[cols] * self.factor()[cols]
        return mcap

    def same_digits(self, key: str, mcap: np.ndarray) -> np.ndarray:
        """``mcap``, the market cap at a decision (``MCAP_NOW``), with the full data's digits on row
        c where the two agree. It is the close times the price over the close: another close rounds
        otherwise, and a yield less its own average shows that as a change of the score."""
        own, q = MCAP_NOW[key]
        if not (self.cut and self.same_day) or self.morning or self.base_ctx._fund is not None:
            return mcap
        src, base = self.base_ctx._snapshot, self.base_mcap(own)
        if src is None:
            src = self.base_snapshot() if q == "q_1530" else self.base_other(q[2:])
        if base is None or q not in src:
            return mcap
        full = np.asarray(np.asarray(base[self.c], self.p.ret.dtype) * src[q][self.c], mcap.dtype)
        mcap = np.array(mcap)
        same = np.abs(mcap[self.c] - full) <= SAME_DIGITS * np.abs(full)
        mcap[self.c, same] = full[same]
        return mcap

    def _context(self) -> Ctx:
        b = self.base_ctx
        fund = None
        if b._fund is not None:  # given arrays (tests)
            # (at 09:25 row c of all but those as known at 09:25, too)
            late = {"mcap"}
            if self.morning:
                late |= {k for k in b._fund if not k.endswith("__open")}
            fund = {
                k: self.rows(v, f"fund_{k}", (lambda x: x * self.factor()) if (
                    k in late and self.same_day) else None)
                for k, v in b._fund.items()
            }  # fmt: skip
        snap = _Snap(self, b._snapshot)
        # of the same class: the lab's keeps what an idea stores under a name apart from others'
        out = type(b.view("close"))(self.p, b.start_row, fund=fund, persist=b._persist,
                                    snapshot=snap)  # fmt: skip
        out._digits = self.same_digits
        return out.view(self.at)

    # ---- tables
    def early(self) -> pl.Series:
        """Accessions filed on session c and accepted before its decision time."""
        if self._early is None:
            f = config.DATA_DIR / "clean" / "sec" / "filings.parquet"
            if not f.exists():
                self._early = pl.Series([], dtype=pl.String)
                return self._early
            lf = _SCAN(f)
            t = lf.collect_schema()["accepted"]
            self._early = (
                lf.filter((pl.col("filed") == self.day)
                          & _before("accepted", t, self.moment))
                .select("accn").unique().collect()["accn"]
            )  # fmt: skip
        return self._early

    def keys(self, table: str, key: str, day: date) -> tuple[pl.Series, pl.Series]:
        """``timing.early_keys``, read once."""
        if table not in self._keys:
            self._keys[table] = timing.early_keys(table, key, day)
        return self._keys[table]

    def keys_between(self, table: str, key: str, day: date) -> pl.Series:
        """``timing.keys_between``, read once."""
        if table not in self._keys:
            self._keys[table] = timing.keys_between(table, key, day)
        return self._keys[table]

    def times(self) -> tuple[pl.DataFrame, pl.DataFrame]:
        """When each report and earnings release was accepted (``fund_ontime.on_time``), from the full
        table: read once for all worlds (3 s each time), and again when the table was written anew."""
        from veyra.sec import filings

        if self._times is None:
            with _outside():
                files = filings.FILINGS_PATH, filings.FILING_CIKS_PATH
                at = tuple((str(f), f.stat().st_mtime_ns, f.stat().st_size) for f in files if f.exists())
                if _FILED.get("at") != at:
                    _FILED.update(at=at, times=(_TIMES[0](), _TIMES[1]()))
                self._times = _FILED["times"]
        return self._times

    def _out_by_0925(self, lf: pl.LazyFrame, rel: str, k: str) -> pl.LazyFrame:
        """The rows of ``rel`` (a rule of the kind ``k``) that were out at 09:25 of c."""
        if timing.by_report(rel):
            return timing.usable(lf, rel, self.day, times=self.times())
        schema = lf.collect_schema()
        keep = timing.usable_expr(schema, rel, self.day, keys=self.keys)
        if k != "vintage":
            return lf.filter(keep)
        ends = [(c, None if c == "known_end" else date(9999, 12, 31))
                for c in ("known_end", "realtime_end") if c in schema]  # fmt: skip
        if "known_est" in schema:
            by = timing.usable_expr(schema, rel, self.day, "known_est", self.keys)
            keep = keep | (pl.col("backfill") & by)
        # a value ends when the next one comes: on c itself only if that is out by 09:25
        next_out = timing.usable_expr(schema, rel, self.day, "known_end", self.keys)
        next_out = next_out & pl.col("known_end").is_not_null()
        return lf.filter(keep).with_columns(
            pl.when(next_out).then(pl.col(c)).otherwise(pl.lit(v, dtype=pl.Date)).alias(c)
            for c, v in ends)  # fmt: skip

    def _filed(self, lf: pl.LazyFrame, cols: Iterable[str]) -> pl.Expr:
        keep = pl.col("filed") < self.day
        if "accn" in cols:
            keep = keep | ((pl.col("filed") == self.day)
                           & pl.col("accn").is_in(self.early().implode()))  # fmt: skip
        return keep

    def _parents(self, r: Rule) -> pl.Series:
        k = (r.parent, r.col)
        if k not in self._via:
            f = config.DATA_DIR / r.parent
            self._via[k] = (
                self.cut_table(_SCAN(f), r.parent).select(r.col).unique().collect()[r.col]
            )
        return self._via[k]

    def note(self, path) -> None:
        """A file that is read as it is today."""
        rel = _rel(path)
        if _ordinary(os.fspath(path)):  # also a table this world wrote itself
            return
        if rel is None:
            self.uncovered.add(f"{Path(os.path.abspath(path)).as_posix()} (outside the data root)")
        elif not any(fnmatch.fnmatch(rel, g) for g in PLAIN_FILES):
            self.unmapped.add(rel)

    def cut_files(self, lf: pl.LazyFrame, paths: list) -> pl.LazyFrame:
        """``cut_table`` for a scan of several files, folders or patterns: they must all have the
        same rule."""
        rels = [_rel(f) for f in paths]
        for f, rel in zip(paths, rels, strict=True):
            if rel is None:
                self.note(f)
        if None in rels:
            self.unmapped.update(r for r in rels if r is not None)
            return lf
        names = lf.collect_schema().names()
        files = [g for rel in rels for g in timing.files(rel)]
        if len({rule_of(g, names) for g in files}) > 1:
            self.unmapped.update(rels)
            return lf
        return self.cut_table(lf, rels[0])

    def cut_table(self, lf: pl.LazyFrame, rel: str) -> pl.LazyFrame:
        """The rows (and values) of table ``rel`` as they stood at the decision of session c."""
        schema = lf.collect_schema()
        r = rule_of(rel, schema.names())
        if r is None:
            self.unmapped.add(rel)
            return lf
        self.read[rel] = r.kind
        if not self.cut or rel in self.uncut:
            return lf
        d, k = pl.lit(self.day), r.kind
        if self.morning and k not in ("static", "via", "fomc", "bars", "session"):
            lf = self._out_by_0925(lf, rel, k)
        elif k == "known" and timing.by_report(rel):
            # from the acceptance (``ctx.fund``) or, as the library's arrays have it, a day later
            lf = fund_ontime.on_time(lf, self.when, self.times())
            lf = lf.filter((pl.col("_day") <= d) | (pl.col(r.col) <= d)).drop("_day")
        elif k == "known":
            t = schema[r.col]
            keep = (pl.col(r.col).cast(pl.Date) if t == pl.Datetime else pl.col(r.col)) <= d
            if self.when == "close":
                keep = keep | timing.between(schema, rel, self.day, self.keys_between)
            if self.day == timing.EDGAR_CLOSED and schema.get("filed") == pl.Date:
                keep = keep & (pl.col("filed") != d).fill_null(True)
            lf = lf.filter(keep)
        elif k == "formation":
            c = pl.col(r.col)
            lf = lf.filter(c < d if self.same_day else c <= d)
        elif k == "stamp":
            lf = lf.filter(_before(r.col, schema[r.col], self.moment))
        elif k == "stamp_ny":
            ny = self.moment.astimezone(config.NY)
            lf = lf.filter(_before(r.col, schema[r.col], ny.replace(tzinfo=None)))
        elif k == "accepted":
            on_time = _before("accepted", schema["accepted"], self.moment)
            lf = lf.filter(
                pl.when(pl.col("accepted").is_not_null())
                .then(on_time & (pl.col("filed") <= d))
                .otherwise(pl.col("filed") < d)
            )
        elif k == "filed":
            lf = lf.filter(self._filed(lf, schema.names()))
        elif k == "via":
            lf = lf.filter(pl.col(r.col).is_in(self._parents(r).implode()))
        elif k == "vintage":
            keep = pl.col("known") <= d
            if "known_est" in schema.names():
                keep = keep | (pl.col("backfill") & (pl.col("known_est") <= d))
            lf = lf.filter(keep)
            end = pl.col("known_end")
            lf = lf.with_columns(pl.when(end > d).then(None).otherwise(end).alias("known_end"))
            if "realtime_end" in schema.names():
                e = pl.col("realtime_end")
                lf = lf.with_columns(
                    pl.when(e >= d).then(pl.lit(date(9999, 12, 31))).otherwise(e)
                    .alias("realtime_end")
                )  # fmt: skip
        elif k == "dividends":  # ISO dates as text; declared, or at the latest gone ex
            s = self.day.isoformat()
            said = pl.col("declaration_date")
            lf = lf.filter((said < s if self.same_day else said <= s) | (pl.col("ex_dividend_date") <= s))
        elif k == "fomc":  # the meeting calendar is published ahead, calls and minutes are not
            st, mr = pl.col("statement_date"), pl.col("minutes_released")
            if self.morning:  # statements and minutes come at 14:00
                d = pl.lit(self.day - timedelta(days=1))
            lf = lf.filter((pl.col("type") == "meeting") | (pl.col("meeting_start") <= d))
            lf = lf.with_columns(
                pl.when((pl.col("type") == "meeting") | (st <= d)).then(st).alias("statement_date"),
                pl.when(mr <= d).then(mr).alias("minutes_released"),
            )
            d = pl.lit(self.day)
        elif k in ("bars", "session"):
            later = lf
            lf = lf.filter(pl.col(r.col) <= d)
            if self.morning and not any(c.endswith("_0925") for c in schema):
                lf = lf.filter((pl.col(r.col) < d) | ~self._no_bar())
            lf = lf.with_columns(self._moved_columns(schema, r))
            if k == "bars" and {"security_id", "ticker", "dividend"} <= set(schema.names()):
                lf = pl.concat([lf, self._declared(later, schema, r.col)])
        elif k != "static":
            raise ValueError(f"unknown rule {k!r} for {rel}")
        if self.drop_edited and rel in EDITED and r.edited[0] in schema.names():
            t = r.edited[0]
            lf = lf.filter(_before(t, schema[t], self.moment).fill_null(True))
        if r.basis:
            lf = getattr(self, f"_{r.basis}_as_of_c")(lf)
        begun = pl.max_horizontal([pl.col(b) for b in r.start if b in schema.names()] or [d]) <= d
        begun = begun.fill_null(True)
        out = [pl.lit(None, dtype=schema[b]).alias(b) for b in r.blank if b in schema.names()]
        out += [pl.when(begun & (pl.col(b) > d)).then(d).otherwise(pl.col(b)).alias(b)
                for b in r.clip if b in schema.names()]  # fmt: skip
        out += self._unedited(schema, r)
        out += [pl.when(self._shown(schema, w, n)).then(pl.col(b)).alias(b)
                for b, w, n in r.later if b in schema.names()]  # fmt: skip
        if "active" in schema.names() and "last_date" in r.clip:
            out.append((pl.col("active") | (pl.col("last_date") > d)).alias("active"))
        return lf.with_columns(out) if out else lf

    def _shown(self, schema, day: str, days: int) -> pl.Expr:
        """Whether what counts from the date ``day`` plus ``days`` is known at c. At 09:25 from the
        day after that date, or on it when the 8-K was in by then (``sec_known``)."""
        d = pl.lit(self.day)
        if not self.morning:
            out = pl.col(day) + pl.duration(days=days) <= d
            if day == "sec_known" and self.when == "close":  # by the 8-K, which was in by 15:45
                out = out | _before("sec_accepted", schema["sec_accepted"], self.moment)
            return out
        out = pl.col(day) + pl.duration(days=max(days, 1)) <= d
        if day == "sec_known":
            out = out | ((pl.col(day) == d)
                         & _before("sec_accepted", schema["sec_accepted"], self.moment))  # fmt: skip
        return out

    def _declared(self, lf: pl.LazyFrame, schema, day: str) -> pl.LazyFrame:
        """The bars after c on which a stock goes ex a dividend declared by c: the company named
        the day and the amount (an alpha reads them from the bars). Nothing else of these rows."""
        f = config.DATA_DIR / "raw" / "dividends.parquet"
        if not f.exists():
            return lf.filter(False)
        s = self.day.isoformat()
        ex, said = pl.col("ex_dividend_date"), pl.col("declaration_date")
        known = (
            _SCAN(f).filter((said < s if self.same_day else said <= s) & (ex > s))
            .select("ticker", ex.str.to_date(strict=False).alias(day)).unique()
        )  # fmt: skip
        keep = (day, "security_id", "ticker", "dividend")
        return (
            lf.filter((pl.col(day) > self.day) & (pl.col("dividend") > 0))
            .join(known, on=["ticker", day], how="semi", maintain_order="left")
            .select(pl.col(n) if n in keep else pl.lit(None, dtype=t).alias(n)
                    for n, t in schema.items())
        )  # fmt: skip

    def _unedited(self, schema, r: Rule) -> list[pl.Expr]:
        """The time of the last edit: one after c lies in the future: the day after."""
        if not r.edited or r.edited[0] not in schema.names():
            return []
        col, *days = r.edited
        cutoff = self.moment
        zone = getattr(schema[col], "time_zone", None)
        lit = pl.lit((cutoff + timedelta(days=1)).replace(tzinfo=None)).cast(pl.Datetime("us"))
        if zone:
            lit = lit.dt.replace_time_zone("UTC").dt.convert_time_zone(zone)
        late = ~_before(col, schema[col], cutoff).fill_null(True)
        out = [pl.when(late).then(lit.cast(schema[col])).otherwise(pl.col(col)).alias(col)]
        if days and days[0] in schema.names():
            n, since = days
            so_far = (pl.lit(self.day) - pl.col(since)).dt.total_days().cast(schema[n])
            out.append(pl.when(late).then(so_far).otherwise(pl.col(n)).alias(n))
        return out

    # ---- values in the share basis of today
    def _eps_as_of_c(self, lf: pl.LazyFrame) -> pl.LazyFrame:
        """Benzinga's EPS in the share basis of c: a stock's rows are divided by the splits its
        last release known at c still had before it. One factor per stock, so a surprise or a
        growth rate stays what it is, and ``split_after`` x EPS stays the EPS of the day."""
        names = lf.collect_schema().names()
        if "split_after" not in names:
            return lf
        k = (pl.col("split_after").sort_by("known_best", "benzinga_id").last()
             .over("security_id").fill_null(1.0))  # fmt: skip
        eps = [c for c in ("actual_eps", "estimated_eps", "previous_eps", "eps_surprise")
               if c in names]  # fmt: skip
        return lf.with_columns(pl.col("split_after") / k, *[pl.col(c) * k for c in eps])

    def _dividends_as_of_c(self, lf: pl.LazyFrame) -> pl.LazyFrame:
        """Split-adjusted dividends in the share basis of a ticker's last one known at c."""
        adj, cash = pl.col("split_adjusted_cash_amount"), pl.col("cash_amount")
        if not {"split_adjusted_cash_amount", "cash_amount"} <= set(lf.collect_schema().names()):
            return lf
        k = (cash / adj).sort_by("ex_dividend_date", "id").last().over("ticker")
        return lf.with_columns(adj * pl.when(k.is_finite()).then(k).otherwise(1.0))

    def _tickers_as_of_c(self, lf: pl.LazyFrame) -> pl.LazyFrame:
        """``tickers`` of the security master: those a security had by c (all of them for one
        that starts later)."""
        f = config.DATA_DIR / "clean" / "ticker_map.parquet"
        if "tickers" not in lf.collect_schema().names() or not f.exists():
            return lf
        m = _SCAN(f).select("security_id", "ticker", "start_date").collect()
        later = (
            m.filter(pl.col("start_date").min().over("security_id") <= self.day)
            .group_by("security_id", "ticker").agg(pl.col("start_date").min())
            .filter(pl.col("start_date") > self.day)
            .group_by("security_id").agg(pl.col("ticker").alias("_later"))
        )  # fmt: skip
        order = lf.collect_schema().names()
        return (
            lf.join(later.lazy(), on="security_id", how="left", maintain_order="left")
            .with_columns(
                pl.when(pl.col("_later").is_not_null())
                .then(pl.col("tickers").list.set_difference(pl.col("_later")))
                .otherwise(pl.col("tickers")).alias("tickers")
            )
            .select(order)
        )  # fmt: skip

    def _moved_columns(self, schema, r: Rule) -> list[pl.Expr]:
        """Row c of a daily or intraday table: what is not known yet, moved as in the panel."""
        out = []
        on = pl.col(r.col) == pl.lit(self.day)
        for name, t in schema.items():
            if self.morning and (t == pl.Boolean or t.is_temporal()) and name not in (
                    r.col, "known") and not timing.known_same_day(name, "open"):  # fmt: skip
                out.append(pl.when(~on).then(pl.col(name)).alias(name))
            if not t.is_numeric() or name in ("year", "gap_cal_days"):
                continue
            how = self._how(name)
            if how == "keep":
                continue
            x = pl.col(name).cast(pl.Float64)
            f = _factor(pl.col("security_id"), self.seed)
            if how == "free":
                f = _factor(pl.col("security_id") + name, self.seed)
            y = (1.0 + x) * f - 1.0 if name in ("ret", "ret_price", "r_id") else x * f
            y = y.round() if t.is_integer() else y
            out.append(
                pl.when(on).then(y.cast(t, strict=False)).otherwise(pl.col(name)).alias(name)
            )
        return out

    def _how(self, name: str) -> str:
        """``keep``, ``close`` (moves with the close) or ``free`` for a column of session c."""
        if self.morning:
            return "keep" if timing.known_same_day(name, "open") else "free"
        if _AFTER.search(name):
            return "free"
        if not self.same_day or timing.known_same_day(name, self.when):
            return "keep"
        if name in ("ret", "ret_price", "r_id", "tr_index") or _CLOSE.search(name):
            return "close"
        return "free"

    def session_array(self, a: np.ndarray, name: str) -> np.ndarray:
        """A stored per-session array (``SESSION_ARRAYS``) as known at c."""
        col = re.sub(r"^(tr|ft|bs)_", "", name)
        # the dx_px statistics use the buckets to 15:30 only
        by_1530 = name.startswith(("bars_", "delay_")) and not self.morning
        how = "keep" if by_1530 else self._how(col)
        if how == "keep":
            return self.rows(a, f"day_{name}")
        rng = np.random.default_rng(self.seed)
        g = self.factor() if how == "close" else np.exp(rng.uniform(-MOVE, MOVE, a.shape[1]))
        return self.rows(a, f"day_{name}", lambda x: x * g)

    def bars5(self, path: Path, **kw) -> np.ndarray:
        """One array of a year of 5-minute bars, through c (its buckets after the decision empty; at
        09:25 all of them, the first starts at 9:30)."""
        self.read["research/intraday/bars5"] = "session"
        if not self.cut or "research/intraday/bars5" in self.uncut:
            return _NP_LOAD(path, **kw)
        days = _NP_LOAD(path.parent / "dates.npy").astype("datetime64[D]")
        n = int(np.searchsorted(days, np.datetime64(self.day), side="right"))
        moved = self.same_day and n and days[n - 1] == np.datetime64(self.day)
        if path.stem in ("dates", "early") or not moved:
            return _NP_LOAD(path, **kw)[:n]
        a = _NP_LOAD(path, mmap_mode="c")[:n]  # copy on write: only the last session is private
        early = bool(_NP_LOAD(path.parent / "early.npy")[n - 1])
        last = 0 if self.morning else (36 if early else 72) + timing.LATER[self.when] // 5
        a[n - 1, last:] = np.nan
        return a

    # ---- running
    def score(self, fn: AlphaFn) -> np.ndarray:
        """The alpha's raw score in this world."""
        self.read, self.unmapped, self.uncovered, self.dated = {}, set(), set(), set()
        if self.base_ctx._snapshot is None:
            with suppress(Exception):
                self.base_snapshot()
        for hour in ("0925", "1545"):  # (an older alpha has never heard of them)
            if self.base_ctx._snapshot is None and (
                    self.when != "close_1530" or "veyra.research.opening" in sys.modules):  # fmt: skip
                with suppress(Exception):  # (raised again if the alpha asks for it)
                    self.base_other(hour)
        if self.base_ctx._fund is None and self.same_day and self.cut and not self.morning:
            self.base_mcap()
            if self.ctx.on_time:
                self.base_mcap(own=True)
        self.shared_as = self._shared_as()
        for _ in range(2):
            known = set(sys.modules)
            try:
                with _inside(self), np.errstate(all="ignore"), warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    out = np.asarray(fn(self.p, self.ctx))
            finally:
                self.ctx._cache.clear()  # the shared arrays are files in the scratch folder
                self._keep_made()
                new = _import_again(known)
            if not any(_cache_paths(m) for m in new):
                break  # else once more: such a module kept no cache of this world's own
        if out.shape != (self.T, self.base.N):
            raise ValueError(f"score shape {out.shape}, panel {(self.T, self.base.N)}")
        return out

    def close(self) -> None:
        self.p.__dict__.clear()
        self.ctx._cache.clear()
        _DEAD.add(self.dir)
        for d in list(_DEAD):  # Windows keeps a file that someone still maps: again next time
            shutil.rmtree(d, ignore_errors=True)
            if not d.exists():
                _DEAD.discard(d)


# --------------------------------------------------------------------------- entering a world

_SCAN, _NP_LOAD = pl.scan_parquet, np.load
_WRITE, _SINK = pl.DataFrame.write_parquet, pl.LazyFrame.sink_parquet
_ACTIVE: dict[str, object] = {"world": None, "own": 0, "guard": 0, "late": None}
_SCRATCH: dict[str, object] = {}
_SNAPSHOTS: dict[object, tuple] = {}
_MCAPS: dict[int, tuple] = {}
_FILED: dict[str, tuple] = {}  # ``World.times`` and the files they came from
_DEAD: set[Path] = set()  # folders of closed worlds that are not deleted yet


def _scratch() -> Path:
    """This process's scratch folder (system temporary folder), removed at exit; folders left
    by processes that were killed are removed too (a live one holds its ``lock`` open)."""
    if "dir" not in _SCRATCH:
        for old in Path(tempfile.gettempdir()).glob("veyra_real_leak_*"):
            with suppress(OSError):
                (old / "lock").unlink(missing_ok=True)
                shutil.rmtree(old, ignore_errors=True)
        d = _SCRATCH["dir"] = Path(tempfile.mkdtemp(prefix="veyra_real_leak_"))
        _SCRATCH["lock"] = open(d / "lock", "w")  # noqa: SIM115 - held until the process ends
        atexit.register(_remove_scratch)
    return _SCRATCH["dir"]


def _remove_scratch() -> None:
    close_worlds()
    gc.collect()  # memory maps that are still open cannot be deleted on Windows
    _SCRATCH["lock"].close()
    shutil.rmtree(_SCRATCH["dir"], ignore_errors=True)


@contextmanager
def _outside():
    """Reads by the checker itself, not the alpha."""
    _ACTIVE["own"] += 1
    try:
        yield
    finally:
        _ACTIVE["own"] -= 1


def _paths(v) -> list:
    """The paths among the sources given to a reader (bytes and open files hold none; python
    opened those itself, which ``_hook`` sees)."""
    if isinstance(v, str | os.PathLike):
        return [v]
    return [q for x in v for q in _paths(x)] if isinstance(v, list | tuple) else []


class _Native:
    """Stands for the compiled class (``PyLazyFrame``, ``PyDataFrame``) through which a module
    of polars opens files. Every polars reader ends there, whatever name it was called by, so
    a reader bound by name (``from polars import scan_parquet``), kept in a dict or given as
    a default argument is met as well as ``pl.scan_parquet``."""

    def __init__(self, real):
        self._real = real

    def __getattr__(self, name):
        f = getattr(self._real, name)
        opens = name.startswith(("new_from_", "read_", "scan_", "deserialize"))
        return functools.partial(_native, name, f) if opens else f

    def __call__(self, *a, **kw):
        return self._real(*a, **kw)

    def __instancecheck__(self, x):
        return isinstance(x, self._real)


def _native(name: str, f, /, *a, **kw):
    """A compiled reader of polars: a parquet table is cut, any other file noted."""
    w: World | None = _ACTIVE["world"]
    late: Callable | None = _ACTIVE["late"]
    if (w is None and late is None) or _ACTIVE["own"]:
        return f(*a, **kw)
    given = [kw[k] for k in ("source", "sources", "path", "paths") if k in kw] or list(a[:2])
    paths = _paths(given)
    mine = _events_of(paths) if name == "new_from_parquet" and _own_read() else []
    if w is None:
        out = f(*a, **kw)
        with _outside():
            return late(pl.LazyFrame._from_pyldf(out), mine)._ldf if mine else out
    w.dated.update(mine)
    if name == "new_from_expand_paths":  # names of files, not their content
        return f(*a, **kw)
    with _outside():
        out = f(*a, **kw)
        if name == "new_from_parquet" and paths:
            return w.cut_files(pl.LazyFrame._from_pyldf(out), paths)._ldf
    for q in paths:
        w.note(q)
    if name in ("new_from_dataset_object", "new_from_external_reader_builder"):
        w.uncovered.add("a data set opened by another library")
    return out


# Library modules that hand out whole tables of events, and keep nothing of them on the disk
_GIVE_TABLES = ("veyra.macro.asof", "veyra.links.common")


def _own_read() -> bool:
    """Whether the alpha's own code opens a file, by itself or through ``timing.events``; not a
    helper of the library, whose arrays may be kept."""
    f = sys._getframe(2)
    while f is not None:
        name = f.f_globals.get("__name__", "")
        if name == timing.__name__:
            return f.f_code.co_name == "events"  # (else it looks up when filings came out)
        if not name.startswith(("polars.", "veyra.lab.guard")) and name not in ("polars", __name__):
            return not name.startswith("veyra.") or name.startswith((_IDEA, *_GIVE_TABLES))
        f = f.f_back
    return False


def _events_of(paths: list) -> list[str]:
    """Those of ``paths`` (relative) whose rows become known one by one. Of bars and features by
    session every day has rows, so any cut meets them."""
    rels = [rel for rel in map(_rel, paths) if rel]
    return [r for r in rels if (t := timing.table_of(r, ("known",))) and t.rule != "day"]


_POLARS_IO = ("avro", "csv.functions", "database._scan", "delta.functions", "external_reader.api",
              "iceberg.functions", "ipc.functions", "json.read", "lines", "ndjson",
              "parquet.functions")  # fmt: skip
_SQL_FILE = re.compile(r"\b(read|scan)_\w+\s*\(|\bfrom\s+'", re.I)


def _patches() -> list[tuple[object, str, object]]:
    """(object, name, replacement) for polars' and numpy's readers and writers."""
    import polars._plr as plr
    import polars.io.parquet.functions as pq

    out = []
    for m in (plr, *(importlib.import_module(f"polars.io.{x}") for x in _POLARS_IO)):
        for k in ("PyLazyFrame", "PyDataFrame"):
            if k in vars(m):
                out.append((m, k, _Native(vars(m)[k])))

    def with_pyarrow(source, *a, **kw):
        for q in _paths(source):
            _ACTIVE["world"].note(q)
        return arrow(source, *a, **kw)

    arrow = pq._read_parquet_with_pyarrow
    out.append((pq, "_read_parquet_with_pyarrow", with_pyarrow))

    def deserializer(f):
        def deserialize(cls, source, *a, **kw):
            for q in _paths(source):
                _ACTIVE["world"].note(q)
            return f(cls, source, *a, **kw)

        return classmethod(deserialize)

    for cls in (pl.LazyFrame, pl.DataFrame):
        out.append((cls, "deserialize", deserializer(vars(cls)["deserialize"].__func__)))

    def execute(self, query, *a, **kw):
        if _SQL_FILE.search(query):
            _ACTIVE["world"].uncovered.add("a file through SQL")
        return sql(self, query, *a, **kw)

    sql = pl.SQLContext.execute
    out.append((pl.SQLContext, "execute", execute))
    return [*out, (np, "load", _load), (pl.DataFrame, "write_parquet", _write_parquet),
            (pl.LazyFrame, "sink_parquet", _sink_parquet)]  # fmt: skip


def _load(file, *a, **kw):
    w: World | None = _ACTIVE["world"]
    rel = _rel(file) if isinstance(file, str | Path) else None
    if w is None or rel is None or _ACTIVE["own"]:
        return _NP_LOAD(file, *a, **kw)
    with _outside():
        if fnmatch.fnmatch(rel, "research/intraday/bars5/*/*.npy"):
            if a:
                kw["mmap_mode"] = a[0]
            return w.bars5(Path(file), **kw)
        w.note(file)
        return _NP_LOAD(file, *a, **kw)


def _no_write(path) -> None:
    if _rel(path) is not None and not (_rel(path) or "").startswith("research/numba_cache"):
        raise PermissionError(f"real_leak: a write into the data root was refused: {path}")


def _write_parquet(self, file, *a, **kw):
    if isinstance(file, str | Path):
        _no_write(file)
    return _WRITE(self, file, *a, **kw)


def _sink_parquet(self, path, *a, **kw):
    if isinstance(path, str | Path):
        _no_write(path)
    return _SINK(self, path, *a, **kw)


def _hook(event: str, args: tuple) -> None:
    """What python itself opens while a world is active (``np.load``, ``np.memmap``, zip, json,
    pickle, sqlite, ...): writes into the data root are refused, reads are noted, and so are
    processes and connections, whose reads nobody here sees."""
    w = _ACTIVE["world"]
    if event in _BEYOND:
        if w is not None and not _ACTIVE["own"]:
            w.uncovered.add(_BEYOND[event])
        if event == "sqlite3.connect" and w is not None:
            for q in _paths(args[0]):
                w.note(q)
        return
    if (w is None and not _ACTIVE["guard"]) or event not in (
        "open",
        "os.mkdir",
        "os.rename",
        "os.remove",
        "shutil.rmtree",
    ):
        return
    path = args[1] if event == "os.rename" else args[0]
    if not isinstance(path, str | bytes | os.PathLike):
        return
    path = os.fsdecode(path)
    if event != "open":
        if not (event == "os.mkdir" and os.path.isdir(path)):
            _no_write(path)
        return
    mode, flags = args[1], args[2]
    if any(ch in mode for ch in "wax+") if isinstance(mode, str) else (
        isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)
    ):  # fmt: skip
        _no_write(path)
        return
    if w is None or _ACTIVE["own"]:
        return
    if not _ordinary(path):
        w.note(path)


_BEYOND = {
    "subprocess.Popen": "another process", "_winapi.CreateProcess": "another process",
    "os.system": "another process", "os.startfile": "another process",
    "os.posix_spawn": "another process", "os.fork": "another process",
    "socket.connect": "a network connection", "sqlite3.connect": "a database",
}  # fmt: skip


@functools.cache
def _own_folders() -> tuple[str, ...]:
    """Folders of the program itself: python, its packages, veyra's code, compiled loops, this
    module's scratch folder."""
    dirs = [sys.prefix, sys.base_prefix, Path(config.__file__).parent, _scratch()]
    dirs.append(os.environ.get("NUMBA_CACHE_DIR"))
    return tuple(os.path.normcase(os.path.abspath(d)) + os.sep for d in dirs if d)


def _ordinary(path: str) -> bool:
    """A file of the program (code, packages, scratch), not data."""
    if path.lower().endswith((".py", ".pyc", ".pyd", ".dll", ".nbi", ".nbc")):
        return True
    if path.lower() in ("nul", "\\\\.\\nul", "/dev/null"):
        return True
    return os.path.normcase(os.path.abspath(path)).startswith(_own_folders())


def _add_hook() -> None:
    if not _ACTIVE.get("hook"):
        sys.addaudithook(_hook)
        _ACTIVE["hook"] = True


def _modules():
    for name, m in list(sys.modules.items()):
        if name.startswith("veyra.") and name not in (__name__, "veyra.config") and m is not None:
            yield name, m


def _import_again(known: set[str]) -> list[types.ModuleType]:
    """The modules of ours imported since ``known``, inside a world, imported anew outside it.
    They took their cache folders and readers from that world: kept, they would hand its tables
    to the next one and to whatever this process computes afterwards."""
    new = [m for m in sys.modules if m.startswith("veyra.") and m not in known]
    for name in new:
        m = sys.modules.pop(name)
        parent, _, leaf = name.rpartition(".")
        if getattr(sys.modules.get(parent), leaf, None) is m:
            delattr(sys.modules[parent], leaf)
    out = []
    for name in new:
        with suppress(Exception):  # then it is imported when it is needed, and dropped again
            out.append(importlib.import_module(name))
    return out


def _cache_paths(m) -> dict[str, Path]:
    """Module constants that name a cache under ``data/research`` (not ``INPUT_DIRS``)."""
    root = Path(config.DATA_DIR) / "research"
    out = {}
    for k, v in vars(m).items():
        if isinstance(v, Path):
            try:
                rel = v.relative_to(root)
            except ValueError:
                continue
            if rel.parts and rel.parts[0] not in INPUT_DIRS:
                out[k] = rel
    return out


@functools.cache
def _module_names(file: str) -> dict[str, str]:
    """Module-level ``NAME = value`` of a source file whose value starts out empty: name ->
    ``"{}"`` (a dict, list or set) or ``"None"`` (filled by a function that says ``global``)."""
    try:
        tree = ast.parse(Path(file).read_bytes())
    except (OSError, SyntaxError):
        return {}
    pairs = []
    for n in tree.body:
        for t in n.targets if isinstance(n, ast.Assign) else [getattr(n, "target", None)]:
            v = getattr(n, "value", None)
            both = isinstance(t, ast.Tuple) and isinstance(v, ast.Tuple)
            pairs += zip(t.elts, v.elts, strict=False) if both else [(t, v)]
    out = {}
    empty = [t for t, v in pairs if isinstance(v, ast.Constant) and v.value is None]
    nodes = ast.walk(tree) if empty else ()
    filled = {k for n in nodes if isinstance(n, ast.Global) for k in n.names}
    for t, v in pairs:
        if isinstance(t, ast.Name) and isinstance(v, ast.expr):
            text = ast.unparse(v)
            if text in ("{}", "[]", "set()", "dict()", "list()", "OrderedDict()"):
                out[t.id] = "{}"
            elif text == "None" and t.id in filled:
                out[t.id] = "None"
    return out


def _state_names(file: str, every: bool = False) -> tuple[str, ...]:
    """The caches among them that are containers: names with an underscore (``every``: all)."""
    names = _module_names(file).items()
    return tuple(k for k, v in names if v == "{}" and (every or k.startswith("_")))


# caches that hold for both worlds: keyed on the panel object itself, or on files and code
_KEEP_STATE = ("_PRICE_TAGS", "_PANEL_TAGS", "_MODULE_SRC")
_KEEP_FUNCS = ("veyra.research.sources", "veyra.research.alphas.dx._cache", "veyra.config",
               "veyra.qa.nyse_calendar", "veyra.research.fast_kernels")  # fmt: skip


# modules that evaluate or drive a run: their memos are no inputs of an alpha
_DRIVERS = ("veyra.lab", "veyra.research.shared_inputs", "veyra.research.library",
            "veyra.research.evaluate", "veyra.research.fast_eval")  # fmt: skip


# The module of an idea of the lab, whatever number or suffix it carries
_IDEA = "veyra.lab._idea"


def forget() -> None:
    """Empty the caches the research modules keep in memory (they are filled again on use)."""
    for name, m in _modules():
        idea = name.startswith(_IDEA)
        if name.startswith(_DRIVERS) and not idea:
            continue
        file = getattr(m, "__file__", None) or ""
        if idea or name.startswith("veyra.research.alphas."):
            for k, v in _module_names(file).items():
                if v == "None":
                    setattr(m, k, None)
        for k in _state_names(file, idea):
            v = getattr(m, k, None)
            if k not in _KEEP_STATE and isinstance(v, dict | list | set):
                v.clear()
        if name in _KEEP_FUNCS:
            continue
        for v in list(vars(m).values()):
            if isinstance(v, functools._lru_cache_wrapper) and v.__name__ != "_tag":
                v.cache_clear()


@contextmanager
def _inside(w: World):
    """Everything the alpha reads comes from world ``w``; undone on exit."""
    if _ACTIVE["world"] is not None:
        raise RuntimeError("a world is already active in this process")
    _add_hook()
    scratch = w.dir / "research"
    size = config.UNIVERSE_SIZE

    def research_dir(n: int | None = None) -> Path:
        n = n or size
        return scratch if n == 1000 else scratch / f"u{n}"

    old: list[tuple[object, str, object]] = []

    def put(obj, name, value):
        old.append((obj, name, vars(obj)[name]))
        setattr(obj, name, value)

    def cut_reader(orig, prefix):
        def f(p, *a, **kw):
            name = prefix + next(x for x in a if isinstance(x, str))
            if p is not w.p:
                return orig(p, *a, **kw)
            with _outside():
                hit = _stored(orig, w.base, name)
            if hit is None:
                raise NotBuilt(f"the stored array {name} is not built for this panel")
            return w.session_array(hit, name)

        return f

    def load(p, items):
        if p is not w.p or "mcap" not in items:
            return load_fund(p, items)
        out = load_fund(p, [x for x in items if x != "mcap"])
        mcap = w.shared("library_mcap", lambda: load_fund(p, ["mcap"])["mcap"])
        return out | {"mcap": w.one_company(np.array(mcap, dtype=p.ret.dtype))}

    def load_on_time(p, item, at, *a):
        if p is not w.p:
            return load_own(p, item, at, *a)
        out = w.shared(f"{item}_{at}", lambda: load_own(p, item, at, *a))
        out = out.astype(p.ret.dtype, copy=False)
        return w.one_company(np.array(out), own=True) if item == "mcap" and at == "close" else out

    def whole_spans(ids):  # (who a stock was is no secret of the day; its end is cut in the tables)
        with _outside():
            return companies(ids)

    from veyra.research import fund

    companies = fund_ontime.companies
    load_fund, load_own = fund.load, fund_ontime.load
    swap = {id(_RESEARCH_DIR): research_dir, id(load_fund): load, id(load_own): load_on_time,
            id(companies): whole_spans}
    # a report whose time is long after its date would else look like one without a time
    swap |= {id(fund_ontime.reports): lambda: w.times()[0],
             id(fund_ontime.releases): lambda: w.times()[1],
             id(_NP_LOAD): _load}
    for mod, fn, prefix in SESSION_ARRAYS:
        if mod in sys.modules:
            orig = getattr(sys.modules[mod], fn)
            swap[id(orig)] = cut_reader(orig, prefix)
    bars5 = sys.modules.get("veyra.research.intraday.bars")
    if bars5 is not None:
        built = bars5.years_built
        swap[id(built)] = lambda *a: [y for y in built(*a) if y <= w.day.year]
    forget()
    try:
        for _, m in _modules():
            for k, rel in _cache_paths(m).items():
                put(m, k, scratch / rel)
            for k, v in list(vars(m).items()):
                if id(v) in swap:
                    put(m, k, swap[id(v)])
        for obj, k, v in _patches():
            put(obj, k, v)
        _ACTIVE["world"] = w
        yield w
    finally:
        _ACTIVE["world"] = None
        for obj, k, v in reversed(old):
            setattr(obj, k, v)
        forget()


_RESEARCH_DIR = P.research_dir
_TIMES = (fund_ontime.reports, fund_ontime.releases)


def _stored(orig, p: Panel, name: str) -> np.ndarray | None:
    """The array ``name`` stored for the full panel ``p``, None when it is not there."""
    g = orig.__globals__
    f = _RESEARCH_DIR() / "ix" / g["_key"](p) / f"{name}.npy"
    return np.asarray(_NP_LOAD(f, mmap_mode="r")) if f.exists() else None


# --------------------------------------------------------------------------- choosing the cuts


def default_cuts(p: Panel, seed: int = 0) -> list[int]:
    """Two sessions of 2012-2023 on which much becomes known: the last session of a January,
    April, July or October (a month end, a universe formation and the earnings season) of the
    first half, and a random session inside a calendar week, month, quarter and year
    (:func:`_mid_week`; the second or third week of a February, May, August or November: 10-Q and
    13F filings) of the second half: a table summed over a calendar period and laid on every
    day of the period shows only when the period goes on after the cut. The later one costs
    more: the alpha runs on every session before it."""
    rng = np.random.default_rng(seed)
    lo, hi = P.IS_START, P.IS_END
    d = p.dates.astype("datetime64[D]")
    mid = np.datetime64(date(lo.year + (hi.year - lo.year + 1) // 2, 1, 1))
    ok = (d >= np.datetime64(lo)) & (d <= np.datetime64(hi))
    m = d.astype("datetime64[M]")
    month = m.astype(int) % 12 + 1
    dom = (d - m.astype("datetime64[D]")).astype(int) + 1
    last = np.r_[m[1:] != m[:-1], True]
    a = np.flatnonzero(ok & last & np.isin(month, (1, 4, 7, 10)) & (d < mid))
    b = np.flatnonzero(ok & (dom >= 8) & (dom <= 16) & np.isin(month, (2, 5, 8, 11)) & (d >= mid)
                       & _mid_week(p))  # fmt: skip
    out = [int(rng.choice(x)) for x in (a, b) if x.size]
    if out:
        return out
    # a short panel (tests): a month end and a session inside a month of the last half
    x = np.flatnonzero(last[:-1])
    x = x[x >= p.T // 2]
    y = np.flatnonzero(_mid_week(p))
    near = int(y[np.argmin(np.abs(y - int(p.T * 0.8)))]) if y.size else int(p.T * 0.8)
    return sorted({int(x[0]) if x.size else p.T // 2, near})


def january(p: Panel) -> list[int]:
    """The second Monday of January 2023, a third cut (none when it is not one of the panel's
    sessions): a rule that looks ahead in some months, on some days of the week or in late
    years only (2022 and 2023 come from files of their own) passes on all other days. What works
    in December or before a holiday alone still passes."""
    k = np.flatnonzero(p.dates.astype("datetime64[D]") == np.datetime64("2023-01-09"))
    return [int(x) for x in k if 0 < x < p.T - 1]


def _mid_week(p: Panel) -> np.ndarray:
    """(T,) sessions inside a calendar week (a Tuesday or Wednesday with a session the day
    before and two after in the same week) and at least three sessions from a month's ends."""
    d = p.dates.astype("datetime64[D]")
    day = d.astype(int) + 3  # 1970-01-01 was a Thursday; weeks from Monday
    week, m = day // 7, d.astype("datetime64[M]").astype(int)

    def same(a, k):  # the group of the session k rows on (or back) is this one's
        out = np.zeros(len(a), dtype=bool)
        if k > 0:
            out[:-k] = a[k:] == a[:-k]
        else:
            out[-k:] = a[:k] == a[-k:]
        return out

    ok = np.isin(day % 7, (1, 2)) & same(week, -1) & same(week, 1) & same(week, 2)
    return ok & same(m, -3) & same(m, 3)


def _rows(p: Panel, cuts) -> list[int]:
    out = []
    for c in cuts:
        r = int(c) if isinstance(c, int | np.integer) else p.index(
            np.datetime64(str(c), "D").astype(object))  # fmt: skip
        if not 0 <= r < p.T - 1:
            raise ValueError(f"cut {c} leaves nothing after it on the panel")
        if not config.HOLDOUT_OPEN and p.dates[r] >= np.datetime64(config.HOLDOUT_START):
            raise ValueError(f"cut {c} is in the holdout")
        out.append(r)
    return out


def _changes(x: np.ndarray, univ: np.ndarray, lo: int = 1, hi: int | None = None) -> np.ndarray:
    """(T,) names of the universe whose score differs from the session before."""
    n = np.zeros(x.shape[0], dtype=np.int64)
    for t in range(max(lo, 1), hi or x.shape[0]):
        a, b = x[t], x[t - 1]
        n[t] = np.count_nonzero(univ[t] & (a != b) & ~((a != a) & (b != b)))
    return n


def choose_cuts(p: Panel, x: np.ndarray, seed: int = 0, new_year: bool = False) -> list[int]:
    """``default_cuts``, except that a session on which fewer than ``FEW_CHANGES`` scores move
    gives way to the busiest session of 2012-2023 (an alpha on rare events shows a look-ahead of
    a day or two only near an event); one inside a week and a month to another such one. With ``new_year`` also
    :func:`january`."""
    more = january(p) if new_year else []
    cuts = default_cuts(p, seed)
    quiet = [c for c in cuts if _changes(x, p.primary, c, c + 1)[c] < FEW_CHANGES]
    if not quiet:
        return sorted({*cuts, *more})
    lo, hi = max(p.index(P.IS_START), 1), p.index(P.IS_END)
    if hi - lo < 20:
        lo, hi = p.T // 2, p.T - 2
    n = _changes(x, p.primary, lo, hi + 1)
    n[hi + 1 :] = 0
    out, inside = [c for c in cuts if c not in quiet], _mid_week(p)
    for c in sorted(quiet, key=lambda c: not inside[c]):
        best = int(np.argmax(n * inside)) if inside[c] else int(np.argmax(n))
        out.append(best if n[best] > n[c] else c)
        n[max(best - 21, 0) : best + 22] = 0  # a second one elsewhere
    return sorted({*out, *more})


# --------------------------------------------------------------------------- comparing


@dataclass
class Difference:
    """Rows up to the cut on which two scores differ."""

    cells: int  # name-sessions that differ
    compared: int  # name-sessions with a score in either
    rows: np.ndarray  # rows with a difference
    worst: tuple[int, int, float, float]  # row, column, full score, cut score

    def text(self, p: Panel) -> str:
        t, i, a, b = self.worst
        d = [str(p.dates[r]) for r in (self.rows[0], self.rows[-1])]
        a, b = (f"{v:.6g}" if f"{self.worst[2]:.6g}" != f"{self.worst[3]:.6g}" else f"{v:.17g}"
                for v in (a, b))  # fmt: skip
        return (f"{self.cells:,} of {self.compared:,} scores differ, on {len(self.rows):,} sessions "
                f"from {d[0]} to {d[1]}; e.g. {p.ids[i]} on {p.dates[t]}: {a} with the full "
                f"data, {b} without the later data")  # fmt: skip


def _spread(v: np.ndarray) -> tuple[float, float, float]:
    """(median, typical distance from it, median size) of a row's finite values. The distance is
    the median one; where most names share a value, the standard deviation."""
    if not v.size:
        return 0.0, 0.0, 0.0
    mid = float(np.median(v))
    s = 1.4826 * float(np.median(np.abs(v - mid)))
    return mid, s or float(np.std(v - mid)), float(np.median(np.abs(v)))


def _typical(x: np.ndarray, cells: np.ndarray, start: int, stop: int) -> float:
    """Median size of the non-zero scores on some rows: what a zero row is small against."""
    out = []
    for t in range(start, stop, max((stop - start) // 60, 1)):
        v = np.abs(np.asarray(x[t][cells[t]], np.float64))
        v = v[np.isfinite(v) & (v > 0)]
        if v.size:
            out.append(float(np.median(v)))
    return float(np.median(out)) if out else 0.0


def _swapped(a: np.ndarray, b: np.ndarray, tie: np.ndarray) -> np.ndarray:
    """Names of a row that stand, by more than ``tie``, above (below) some name in ``a`` and not
    in ``b``."""
    n = a.size
    o = np.argsort(a, kind="stable")
    s, t = a[o], b[o]
    top = np.r_[-np.inf, np.maximum.accumulate(t)]  # the largest b of the first k names
    low = np.r_[np.minimum.accumulate(t[::-1])[::-1], np.inf]  # the smallest from the k-th on
    under = np.searchsorted(s, a - tie, side="left")  # names below by more than ``tie``
    over = np.searchsorted(s, a + tie, side="right")
    return ((under > 0) & (top[under] >= b)) | ((over < n) & (low[over] <= b))


def _reordered(a: np.ndarray, b: np.ndarray, eps: float, whole: float) -> np.ndarray:
    """Names whose order within the row changes by more than rounding can explain. A score made
    of a wide group term and something small (industry code x 10,000 + tomorrow's return) keeps
    its distances and loses its order inside the groups. Names whose scores differ by the last
    digits only are equal, a name that is only overtaken has not changed, and rounding swaps
    neighbours, here and there: a swap counts when the name moves by more than a hundredth of
    the row, or when one name in twenty is swapped."""
    n = a.size
    if n < 10 or np.array_equal(a, b):
        return np.zeros(n, dtype=bool)
    last = (32 if eps > 1e-10 else 1024) * eps
    tie = last * np.maximum(np.abs(a), max(float(np.median(np.abs(a))), whole))
    bad = (np.abs(a - b) > tie) & (_swapped(a, b, tie) | _swapped(b, a, tie))
    if np.count_nonzero(bad) >= max(5, n / 20):
        return bad
    return bad & (np.abs(rankdata(a) - rankdata(b)) > max(5, n / 100))


def compare(full: np.ndarray, cut: np.ndarray, cells: np.ndarray, start: int = 0,
            rtol: float = RTOL) -> Difference | None:  # fmt: skip
    """Where ``cut`` (T' rows) differs from the same rows of ``full`` on the name-sessions
    ``cells`` (the universe: the evaluator reads no other score): a value missing in one of
    them, or away by more than rounding. Scores count by their order and distance within a
    session, so rounding is measured against the row's spread, not its level (1 + a millionth
    of tomorrow's return ranks like tomorrow's return): ``rtol`` x (the value's distance from
    the median, or the row's typical distance). Closer values count where their order changes
    (:func:`_reordered`)."""
    differ = compared = 0
    single = np.float32 in (full.dtype, cut.dtype)
    eps = float(np.finfo(np.float32 if single else np.float64).eps)
    whole = _typical(full, cells, start, cut.shape[0])
    rows, worst, top = [], None, -1.0
    for t in range(start, cut.shape[0]):
        ok = cells[t]
        a, b = np.asarray(full[t][ok], np.float64), np.asarray(cut[t][ok], np.float64)
        fa, fb = np.isfinite(a), np.isfinite(b)
        n = int(np.count_nonzero(fa | fb))
        if not n:
            continue
        compared += n
        if single:
            a, b = (x.astype(np.float32).astype(np.float64) for x in (a, b))
        mid, spread, size = _spread(a[fa])
        # The last digits of a value are noise, unless they are all that tells the names apart
        # (then they are the score); a row that is zero but for cancellation is noise too
        noise = 2.0 * eps * np.abs(a) if not 0 < spread < 50 * eps * size else 0.0
        if size < 1e-3 * whole:
            noise = 32.0 * eps * whole
        med = max(spread, 1e-6 * size)
        with np.errstate(invalid="ignore"):
            gap = np.abs(a - b)
            bad = (fa != fb) | (
                fa & fb & (gap > np.maximum(rtol * np.maximum(np.abs(a - mid), spread), noise))
            )
        both = np.flatnonzero(fa & fb & ~bad)
        bad[both] |= _reordered(a[both], b[both], eps, whole)
        if bad.any():
            differ += int(bad.sum())
            rows.append(t)
            score = np.where(bad, np.where(fa & fb, gap / (med or 1.0), 1.0), -1.0)
            i = int(np.argmax(score))
            if score[i] >= top:
                top = float(score[i])
                worst = (t, int(np.flatnonzero(ok)[i]), float(a[i]), float(b[i]))
    return Difference(differ, compared, np.array(rows), worst) if differ else None


def _varies(x: np.ndarray) -> bool:
    for r in x[::-1]:
        v = r[np.isfinite(r)]
        if v.size > 1 and v.min() < v.max():
            return True
    return False


# --------------------------------------------------------------------------- the check

_WORLDS: OrderedDict[tuple, World] = OrderedDict()


def world(p: Panel, ctx: Ctx, c: int, same_day: bool, future_members: bool = False,
          at: str = "close") -> World:  # fmt: skip
    """The world of (panel, cut), kept between calls: its shared arrays (market cap, style
    exposures, ...) are built once for all the alphas checked in this process."""
    k = (id(p), id(vars(ctx)), int(c), same_day, future_members, at)  # (views share their state)
    if k in _WORLDS and _WORLDS[k].base is p:
        _WORLDS.move_to_end(k)
        return _WORLDS[k]
    while len(_WORLDS) >= KEEP_WORLDS:
        _WORLDS.popitem(last=False)[1].close()
    _WORLDS[k] = World(p, ctx, c, same_day, future_members=future_members, at=at)
    return _WORLDS[k]


def close_worlds() -> None:
    """Delete the kept worlds and their scratch files."""
    while _WORLDS:
        _WORLDS.popitem()[1].close()


def decides_at_1530(alpha: Alpha | AlphaFn) -> bool:
    """Whether an alpha decides before the close: round-2 alphas (and bare functions) at 15:30, lab
    alphas at 15:45, those of the opening auction (``Alpha.at``) in the morning."""
    return not isinstance(alpha, Alpha) or alpha.at == "open" or (
        alpha.name.startswith(("r2_", "lab_")))  # fmt: skip


def kind(alpha: Alpha | AlphaFn) -> str:
    return alpha.at if isinstance(alpha, Alpha) else "close"


LOOK_AHEAD, STALE, ERROR = "look-ahead", "stale", "error"
NOT_COVERED = "not covered"  # a part of the inputs was not cut: a look-ahead is not ruled out
NO_SCORE = "no score"  # nothing to compare near the cuts
NOT_BUILT = "not built"  # a stored array the alpha needs is missing


class Problem(str):
    """A problem in words. ``kind`` is one of ``LOOK_AHEAD``, ``STALE``, ``ERROR``,
    ``NOT_COVERED``, ``NO_SCORE``, ``NOT_BUILT``; the last three begin with ``untestable:``."""

    kind: str = ""

    def __new__(cls, text: str, kind: str = "") -> Problem:
        x = super().__new__(cls, text)
        x.kind = kind
        return x


class NotBuilt(Exception):
    """An array of ``SESSION_ARRAYS`` is missing: computing it for each cut takes too long."""


def _error(e: BaseException) -> str:
    return f"{type(e).__name__}: {e}".replace("\n", " ")[:300]


def _some(names: Iterable[str]) -> str:
    s = sorted(names)
    return ", ".join(s[:3]) + (f" and {len(s) - 3} more" if len(s) > 3 else "")


# ---- what an alpha brings along or opens in a way nobody here sees

# Libraries whose compiled code opens files by itself
_NATIVE_LIBS = ("duckdb", "pyarrow", "h5py", "tables", "ctypes", "cffi", "connectorx", "deltalake",
                "adbc_driver_manager")  # fmt: skip
BIG = 5000  # elements from which an array kept by a function counts as data


@functools.cache
def _native_libs(file: str) -> tuple[str, ...]:
    """The ``_NATIVE_LIBS`` a source file imports or names."""
    try:
        tree = ast.parse(Path(file).read_bytes())
    except (OSError, SyntaxError):
        return ()
    names = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            names |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            names.add(n.module or "")
        elif isinstance(n, ast.Constant) and isinstance(n.value, str) and len(n.value) < 60:
            names.add(n.value)
    return tuple(sorted({k.split(".")[0] for k in names} & set(_NATIVE_LIBS)))


def _code_names(code) -> set[str]:
    out = set(code.co_names)
    for c in code.co_consts:
        if hasattr(c, "co_names"):
            out |= _code_names(c)
    return out


def carried(fn: AlphaFn) -> list[str]:
    """Tables and arrays the alpha's function already holds before it runs (module variables
    filled at import, closures, default arguments): they are not cut."""
    out, seen = set(), set()

    def look(v, name: str, depth: int) -> None:
        if id(v) in seen or depth > 6:
            return
        seen.add(id(v))
        if isinstance(v, pl.DataFrame | pl.LazyFrame | pl.Series | Panel | Ctx) or (
            isinstance(v, np.ndarray) and v.size >= BIG
        ):  # fmt: skip
            out.add(name)
        elif isinstance(v, dict):
            for k, x in list(v.items())[:1000]:
                look(x, name if depth else str(k), depth + 1)
        elif isinstance(v, list | tuple | set):
            for x in list(v)[:1000]:
                look(x, name, depth + 1)
        elif isinstance(v, functools.partial):
            look([v.func, v.args, v.keywords], name, depth + 1)
        elif isinstance(v, functools._lru_cache_wrapper):
            look(v.__wrapped__, name, depth)
        elif isinstance(v, types.FunctionType) and v.__module__ == home:
            look([v.__defaults__, v.__kwdefaults__], name, depth + 1)
            for k, c in zip(v.__code__.co_freevars, v.__closure__ or (), strict=False):
                with suppress(ValueError):  # an empty cell
                    look(c.cell_contents, k, depth + 1)
            for k in _code_names(v.__code__):
                if k in v.__globals__:
                    look(v.__globals__[k], k, depth + 1)

    f = fn
    while isinstance(f, functools.partial):
        f = f.func
    home = getattr(f, "__module__", None)
    look(fn, getattr(f, "__name__", "the function"), 0)
    return sorted(out)


def _beforehand(fn: AlphaFn) -> set[str]:
    """What the cut cannot reach in this alpha, from its function and source file."""
    out = {f"{k}, filled before the alpha ran" for k in carried(fn)}
    m = sys.modules.get(getattr(fn, "__module__", None) or "")
    file = getattr(m, "__file__", None)
    if file and m.__name__.startswith("veyra."):
        out |= {f"files through {k}" for k in _native_libs(file)}
    return out


def check(
    alpha: Alpha | AlphaFn,
    p: Panel,
    ctx: Ctx,
    *,
    cuts: Iterable | None = None,
    raw: np.ndarray | None = None,
    same_day: bool | None = None,
    at: str | None = None,
    events: bool = True,
    future_members: bool = False,
    rtol: float = RTOL,
    seed: int = 0,
    new_year: bool = True,
    info: dict | None = None,
) -> list[str]:
    """Look-ahead problems of one alpha on the real data: empty when its scores up to each cut
    are the same without anything known later; ``"untestable: ..."`` when nothing could be
    compared; ``"error: ..."`` when the alpha failed. Never raises for the alpha's sake.
    Each is a :class:`Problem`, a string with a ``kind``: ``NOT_COVERED`` (some input was not cut,
    so a look-ahead is not ruled out) is another thing than ``NO_SCORE`` (nothing near the cuts).

    ``cuts``: rows or dates (default: ``choose_cuts``, ``new_year`` with its third one). ``raw``: the alpha's score on ``p`` when
    the caller has it already (saves one run). ``same_day``: the alpha decides before the close, at
    15:30, or at 15:45 with a context of the lab (default ``decides_at_1530``). ``at``: ``"open"`` for one that decides at 09:25 (default: the
    alpha's own kind; a bare function is of the close). ``future_members``: also empty the columns of securities
    that join the universe only after the cut. ``events``: also look for a use of events before their
    session (:func:`_late_rows`), when the cuts found none. ``info``: filled with the cuts, the tables read
    the inputs not covered and the number of scores compared.

    Cost: one run of the alpha per cut on the sessions before it, with empty caches, and one
    more run on everything when a difference is found. An alpha that reads tables of events runs
    once to three times more, with the shared arrays at hand."""
    fn = alpha.fn if isinstance(alpha, Alpha) else alpha
    same_day = decides_at_1530(alpha) if same_day is None else same_day
    at = at or kind(alpha)
    ctx = ctx.view(at)
    info = {} if info is None else info
    info.update(cuts=[], read={}, compared=0, not_covered=[])
    if raw is None:
        try:
            raw = _full_score(fn, p, ctx)
        except NotBuilt as e:
            return [Problem(f"untestable: {e}", NOT_BUILT)]
        except Exception as e:  # noqa: BLE001 - reported
            return [Problem(f"error: on the full data: {_error(e)}", ERROR)]
    raw = np.asarray(raw)
    if raw.shape != p.ret.shape:
        return [Problem(f"error: score shape {raw.shape}, panel {p.ret.shape}", ERROR)]
    rows = choose_cuts(p, raw, seed, new_year) if cuts is None else _rows(p, cuts)
    info["cuts"] = [str(p.dates[c]) for c in rows]
    out: list[str] = []
    forget()  # what is still held after this was not filled on use
    tested, unmapped, uncovered, dated = 0, set(), _beforehand(fn), set()
    control: World | None = None
    fresh: np.ndarray | None = None
    for c in sorted(rows):
        day = p.dates[c]
        if not _varies(raw[max(c - 252, 0) : c + 1]):
            continue  # nothing to compare in the year before this cut
        w = world(p, ctx, c, same_day, future_members, at)
        try:
            x = w.score(fn)
        except NotBuilt as e:
            return [Problem(f"untestable: {e}", NOT_BUILT)]
        except Exception as e:  # noqa: BLE001
            unmapped |= w.unmapped
            uncovered |= w.uncovered
            out.append(Problem(f"error: in the world that ends on {day}: {_error(e)}", ERROR))
            continue
        info["read"].update(w.read)
        dated |= w.dated
        unmapped |= w.unmapped
        uncovered |= w.uncovered
        x = x[: c + 1]
        d = compare(raw, x, p.primary, rtol=rtol)
        if d is None:
            del x  # (before the next world needs the room)
        tested += 1
        info["compared"] += int(np.count_nonzero(np.isfinite(raw[: c + 1]) & p.primary[: c + 1]))
        if d is None:
            continue
        if fresh is None:
            control = control or World(p, ctx, p.T - 1, same_day, cut=False, at=at)
            try:
                fresh = control.score(fn)
            except Exception as e:  # noqa: BLE001
                text = f"error: on the full data with empty caches: {_error(e)}"
                out.append(Problem(text, ERROR))
                fresh = raw
        d2 = compare(fresh, x, p.primary, rtol=rtol)
        if d2 is None:
            out.append(Problem(
                "stale: the scores change when the stored arrays are computed again "
                f"({d.text(p)}); without them no look-ahead at {day}", STALE))  # fmt: skip
        else:
            what = "after that day"
            if at == "open" or same_day:
                hour = {"open": "09:25", "close": "15:45"}.get(w.when, "15:30")
                what = f"after {hour} of that day"
            out.append(Problem(
                f"look-ahead: with nothing known {what}, scores up to {day} change: "
                f"{d2.text(p)}", LOOK_AHEAD))  # fmt: skip
    if not out and dated and events and same_day:
        try:
            out += _late_rows(fn, p, ctx, raw, rtol, at, info)
        except Exception as e:  # noqa: BLE001 - reported
            out.append(Problem(f"error: with a part of the events left out: {_error(e)}", ERROR))
    if not out and set(EDITED) & set(info["read"]) and _reaches(fn, set(EDITED.values())):
        uncovered |= _late_edits(fn, p, ctx, rows, same_day, future_members, raw, rtol, at)
    if control is not None:
        control.close()
    info["not_covered"] = sorted(unmapped | uncovered)
    if unmapped:
        text = f"untestable: reads {_some(unmapped)} without a date of knowledge"
        out.append(Problem(text, NOT_COVERED))
    if uncovered:
        text = f"untestable: not covered: reads {_some(uncovered)}; a look-ahead is not ruled out"
        out.append(Problem(text, NOT_COVERED))
    if not tested and not any(m.kind == ERROR for m in out):
        text = "untestable: no score that varies across names in the year before the cuts"
        out.append(Problem(f"{text} ({', '.join(info['cuts'])})", NO_SCORE))
    return out


# ---- events before their session

GAP = 3  # every third session's events are left out
RARE = 5000  # scores that change without them, below which the other sessions have their turn
SUSPECTS = 2  # days looked at of each kind


@contextmanager
def _leaving_out(at: str, late: Callable[[pl.Expr], pl.Expr], tables: dict):
    """While it is active, what the alpha's own code reads of tables of events lacks the rows whose
    first day ``late`` is true for. Everything else is as it is, arrays already made included.
    ``tables`` gets the files of each table read as keys."""
    forget()
    new = [(o, k, v) for o, k, v in _patches() if isinstance(v, _Native)]
    old = [(o, k, vars(o)[k]) for o, k, _ in new]

    def cut(lf, rels):
        tables.setdefault(tuple(rels), None)
        return timing.without(lf, rels, at, late)

    _ACTIVE["late"] = cut
    for o, k, v in new:
        setattr(o, k, v)
    try:
        yield
    finally:
        _ACTIVE["late"] = None
        for o, k, v in old:
            setattr(o, k, v)
        forget()


def _first_days(p: Panel, rows: np.ndarray) -> pl.Series:
    """The days, weekends and holidays included, whose first session from then on is one of ``rows``."""
    d = p.dates.astype("datetime64[D]")
    one = np.timedelta64(1, "D")
    out = [np.arange(d[t - 1] + one, d[t] + one) for t in rows if t > 0]
    return pl.Series(np.concatenate(out) if out else np.empty(0, "datetime64[D]")).cast(pl.Date)


def _late_rows(fn: AlphaFn, p: Panel, ctx: Ctx, raw: np.ndarray, rtol: float, at: str,
               info: dict) -> list[Problem]:  # fmt: skip
    """Events used before the session from which on they may be (``timing``): ``known`` read as it
    stands by an alpha of the opening auction, a date of publication without the day after. A cut
    meets such a use only where an event came late on its very day, and most days have none.

    So the alpha runs once more without the events of every third session. A score may
    change from that session on. Where changes begin the day before, the alpha runs again without
    any event that counts only after that day: a score up to it that changes now is a look-ahead,
    which no honest use can show. Sessions in the other two thirds have their turn when few scores
    changed, or when there were such days: a score that goes by the week also changes days after
    an event, and by chance on these. So those days come first on which a row of the tables read
    has a date and counts from the next session on (``timing.late_days``)."""
    what = ctx.view(at).decides
    own = type(ctx.view("close"))(p, ctx.start_row, fund=ctx._fund, persist=ctx._persist,
                                  snapshot=ctx._snapshot)  # fmt: skip
    shared = {k: v for k, v in dict.items(ctx._cache) if ctx._SHARED.match(k)}

    tables: dict[tuple, np.ndarray | None] = {}  # those read: their late days

    def run(late):
        own._cache = dict(shared)
        with _leaving_out(what, late, tables), _no_writes(), np.errstate(all="ignore"), \
                warnings.catch_warnings():  # fmt: skip
            warnings.simplefilter("ignore")
            return np.asarray(fn(p, own.view(at)))

    lo, hi = max(p.index(P.IS_START), 2), min(p.index(P.IS_END), p.T - 2)
    if hi - lo < 20:
        lo, hi = 2, p.T - 2
    seen: list[int] = []
    for k in range(GAP):
        gone = np.arange(lo + k, hi, GAP)
        days = _first_days(p, gone)
        changed, *begin = _begins(raw, run(lambda d, days=days: d.is_in(days.implode())), p.primary, gone)
        suspects = []
        if any(begin):
            for rels in [r for r, n in tables.items() if n is None]:
                tables[rels] = timing.late_days(p.dates, list(rels), what)
            late = sum(tables.values(), np.zeros(p.T))
            suspects = _most(begin, set(np.flatnonzero(late)))
            if k == 0:  # (a date moved by the alpha itself)
                suspects += [c for c in _most(begin) if c not in suspects]
        for c in suspects:
            seen.append(c)
            day = p.dates[c].astype("datetime64[D]").item()
            after = lambda d, day=day: d > day  # noqa: E731
            x = run(after)[: c + 1]
            if compare(raw, x, p.primary, rtol=rtol) is None:
                continue
            whole = run(lambda d: pl.lit(False))  # (else the stored arrays are out of date)
            if (d := compare(whole, x, p.primary, rtol=rtol)) is not None:
                info["events"] = [str(p.dates[c]) for c in seen]
                hour = {"open": "09:25", "close": "15:45"}.get(what, "15:30")
                return [Problem(
                    f"look-ahead: uses events before their session: without the rows that came out after "
                    f"{hour} of {day}, scores up to that day change: {d.text(p)}", LOOK_AHEAD)]  # fmt: skip
        if changed > RARE and not any(begin):
            break
    info["events"] = [str(p.dates[c]) for c in seen]
    return []


def _begins(full: np.ndarray, less: np.ndarray, univ: np.ndarray,
            gone: np.ndarray) -> tuple[int, dict[int, int], dict[int, int]]:  # fmt: skip
    """(scores that differ; per day before one of ``gone``, how many begin to; how many begin to by
    much: where every score moves a little with each event, as with ranks)."""
    at = np.unique(np.concatenate([gone - 2, gone - 1]))
    total, little, much = 0, {}, {}
    was = None
    for t in range(at[0], at[-1] + 1):
        a, b = np.asarray(full[t], np.float64), np.asarray(less[t], np.float64)
        fa, fb = np.isfinite(a), np.isfinite(b)
        _, spread, size = _spread(a[fa & univ[t]])
        gap = np.where(fa & fb, np.abs(a - b), np.where(fa != fb, np.inf, 0.0))
        unit = spread or size or 1.0
        now = gap > RTOL * unit, gap > 0.1 * unit
        total += int((now[0] & univ[t]).sum())
        if was is not None:  # (a name that has just joined the universe does not begin to change)
            little[t], much[t] = (int((n & ~w & univ[t]).sum()) for n, w in zip(now, was, strict=True))
        was = now
    return total, *({int(t): n[t] for t in gone - 1 if n.get(t)} for n in (little, much))


def _most(begin: list[dict[int, int]], among: set[int] | None = None) -> list[int]:
    """The ``SUSPECTS`` days of each count on which the most scores begin to change."""
    return list(dict.fromkeys(
        t for n in begin for t in sorted((t for t in n if among is None or t in among),
                                         key=lambda t: -n[t])[:SUSPECTS]))  # fmt: skip


def _codes(fn: AlphaFn) -> Iterator[types.CodeType]:
    """The code of the alpha's function and of those it calls by name, in its own module or the
    alpha library (also behind a wrapper: ``functools.partial``, ``__wrapped__``)."""
    todo, seen, home = [fn], set(), None
    while todo:
        f = todo.pop()
        while isinstance(f, functools.partial) or hasattr(f, "__wrapped__"):
            f = f.func if isinstance(f, functools.partial) else f.__wrapped__
        if id(f) in seen or not isinstance(f, types.FunctionType):
            continue
        seen.add(id(f))
        home = home or f.__module__
        if f.__module__ != home and not str(f.__module__).startswith("veyra.research.alphas"):
            continue
        yield f.__code__
        names = _code_names(f.__code__)
        found = [f.__globals__[k] for k in names if k in f.__globals__]
        mods = [m for m in found if isinstance(m, types.ModuleType)]
        found += [getattr(m, k) for m in mods for k in names if hasattr(m, k)]
        for c in f.__closure__ or ():
            with suppress(ValueError):  # an empty cell
                found.append(c.cell_contents)
        todo += found


def _texts(code: types.CodeType) -> set[str]:
    """The text constants of a function."""
    out = set()
    for v in code.co_consts:
        if isinstance(v, types.CodeType):
            out |= _texts(v)
        elif isinstance(v, str):
            out.add(v)
        elif isinstance(v, tuple | frozenset):
            out |= {x for x in v if isinstance(x, str)}
    return out


def _reaches(fn: AlphaFn, words: set[str]) -> bool:
    """Whether the alpha holds one of ``words`` as a text constant (a column name)."""
    return any(words & _texts(c) for c in _codes(fn))


CALENDAR = re.compile(r"month|year|holiday|calendar|weekday|season|quarter|january|december|"
                      r"datetime64\[[MYW]\]", re.I)  # fmt: skip


def by_calendar(fn: AlphaFn) -> bool:
    """Whether the alpha's code goes by the calendar, as far as its names and short constants tell
    (years, months, holidays): such a rule can look ahead at one time of the year only. The
    library's ``YEAR`` is a number of sessions."""
    return any(w != "YEAR" and CALENDAR.search(w) for c in _codes(fn)
               for w in _code_names(c) | {t for t in _texts(c) if " " not in t})  # fmt: skip


def _late_edits(fn, p: Panel, ctx: Ctx, rows, same_day, future_members, raw, rtol,
                at: str = "close") -> set[str]:  # fmt: skip
    """What to report when a score depends on articles edited after the cut: at the cut nobody
    knew that they would be. An alpha that waits for the last edit does not depend on them."""
    for c in sorted(rows):
        w = World(p, ctx, c, same_day, future_members=future_members, drop_edited=True, at=at)
        try:
            d = compare(raw, w.score(fn)[: c + 1], p.primary, rtol=rtol)
        except Exception as e:  # noqa: BLE001 - reported
            return {f"news edited later ({_error(e)})"}
        finally:
            w.close()
        if d is not None:
            return {f"news edited after {p.dates[c]} ({d.text(p)})"}
    return set()


def _full_score(fn: AlphaFn, p: Panel, ctx: Ctx) -> np.ndarray:
    """The score on everything, as the evaluation computes it (stored arrays read); when that
    needs a cache file that is not there, computed in a scratch folder instead."""
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        keep = ctx.cached_keys()
        try:
            with _no_writes():
                return np.asarray(fn(p, ctx))
        except PermissionError:
            w = World(p, ctx, p.T - 1, False, cut=False, at=ctx.at)
            try:
                return w.score(fn)
            finally:
                w.close()
        finally:
            ctx.evict(keep)


@contextmanager
def _no_writes():
    """Refuse writes into the data root outside a world."""
    _add_hook()
    _ACTIVE["guard"] += 1
    pl.DataFrame.write_parquet, pl.LazyFrame.sink_parquet = _write_parquet, _sink_parquet
    try:
        yield
    finally:
        _ACTIVE["guard"] -= 1
        if not _ACTIVE["guard"] and _ACTIVE["world"] is None:
            pl.DataFrame.write_parquet, pl.LazyFrame.sink_parquet = _WRITE, _SINK


def explain(alpha: Alpha | AlphaFn, p: Panel, ctx: Ctx, cut, *, same_day: bool | None = None,
            raw: np.ndarray | None = None) -> list[str]:  # fmt: skip
    """Which input makes the scores differ at ``cut``: the alpha runs again in the same world
    with one table left whole at a time (one run per table read, each with empty caches). An
    input with which the difference is gone or smaller is named."""
    fn = alpha.fn if isinstance(alpha, Alpha) else alpha
    same_day = decides_at_1530(alpha) if same_day is None else same_day
    at = kind(alpha)
    ctx = ctx.view(at)
    raw = _full_score(fn, p, ctx) if raw is None else np.asarray(raw)
    c = _rows(p, [cut])[0]

    def run(**kw):
        w = World(p, ctx, c, same_day, at=at, **kw)
        try:
            return compare(raw, w.score(fn)[: c + 1], p.primary), dict(w.read)
        finally:
            w.close()

    d, read = run()
    if d is None:
        return []
    out = [f"all inputs cut: {d.text(p)}"]
    for t in sorted(k for k, v in read.items() if v != "static") + ["panel"] * same_day:
        e, _ = run(uncut=(t,))
        n = 0 if e is None else e.cells
        if n < d.cells:
            out.append(f"with {t} left whole: {n:,} differ")
    return out
