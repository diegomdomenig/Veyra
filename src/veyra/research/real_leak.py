"""Look-ahead check of an alpha on the real data: a second world that ends on a chosen day.

``leak.check_alpha`` perturbs synthetic prices, so it cannot test an alpha on filings, news,
events, links or trade features: their tables hold nothing for made-up securities. Here the
alpha runs on the real inputs twice: on everything, and in a world that ends on a session
``c``. A score that uses only what was known on its day is the same in both worlds on every
row up to ``c``. :func:`check` returns the differences as problems (empty = passed).

**The world that ends at c** (:class:`World`)

- *Panel.* It stops ``PAD`` sessions after ``c``, and those rows hold only their dates (the
  trading calendar is known ahead): no bar, no member. For an alpha that decides at 15:30 (``same_day``: ``r2_`` and ``lab_`` names and bare functions) the
  post-15:30 fields of row ``c`` are moved too, consistently, as in ``leak``: the close by a
  random factor per name, the returns and log price with it, high, low, VWAP and volumes at
  random; the 15:30 snapshot stays.
- *Tables.* Every parquet file under the data root is cut to the rows known at ``c``, by the
  rule :data:`RULES` gives for it, or, without a rule, by its ``known`` or ``avail`` column.
  Columns that hold today's value of something that changed later (:class:`Rule`, ``blank``)
  are emptied. A file without a rule and without such a column makes the result
  ``"untestable: reads X without a date of knowledge"``.
- *Caches.* The derived arrays (``derived``, ``fund``, ``snapshot``, dx, rx, ix, r2) go to a
  scratch folder outside the data root that starts empty, so they are computed again from the
  cut inputs; caches inside modules (``_FRAME = {}``, ``functools.cache``) are emptied before
  and after. Nothing is written into the data root: an attempt raises.
- *Per-session arrays from intraday data* (:data:`SESSION_ARRAYS`) take many minutes to
  compute again. They hold row t's value of session t, so the stored array is cut at ``c``
  (and row ``c`` moved where it is not known by 15:30) instead of rebuilt.

**Before a problem is reported** the alpha is computed once more on the full data with empty
caches. When that already differs from the first score, the stored arrays are out of date or
the alpha is not reproducible, and that is what the problem says.

A handful of differences scattered over years far before the cut can also be an alpha that picks
among equal values by the order of the rows in a file (a sort without a second key): not a
look-ahead, but its scores change when the file is written again.

**What it cannot see**: a leak that shows on no row near the chosen cuts (few events that
day); wrong dates or later corrections inside a table (it trusts ``known``); identities (which
CIK, CUSIP or name belongs to a security is known from today's tables); constants chosen with
hindsight in the code; the builders of the arrays in ``SESSION_ARRAYS``; and which securities
become members later (the panel's columns), unless ``future_members=True``.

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
import os
import re
import shutil
import sys
import tempfile
import warnings
from collections import OrderedDict
from collections.abc import Callable, Iterable, Mapping
from contextlib import contextmanager, suppress
from dataclasses import dataclass, fields
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import snapshot
from veyra.research.alphas.base import Alpha, Ctx
from veyra.research.leak import FULL_DAY, SUSPECT_FLIP, SUSPECT_LOG
from veyra.research.panel import Panel

AlphaFn = Callable[[Panel, Ctx], np.ndarray]

MOVE = 0.15  # row c's close moves by up to exp(+-MOVE)
PAD = 25  # empty sessions kept after c: "the next session", "the last session of the month"
RTOL = 1e-5  # differences below RTOL x the row's typical score are rounding
FEW_CHANGES = 20  # a cut on whose session fewer scores change is replaced by a busier one
KEEP_WORLDS = 4  # worlds kept between calls (their caches are files in the scratch folder)


# --------------------------------------------------------------------------- the tables' rules


@dataclass(frozen=True)
class Rule:
    """How a table is cut at session c. ``kind``:

    - ``known``: rows whose date ``col`` is on or before c (the first session that may use them);
    - ``stamp``: rows whose UTC time ``col`` is before c's decision time (15:30 New York);
    - ``filed``: SEC rows with a ``filed`` date: filed before c, or on c and accepted before
      15:30 (looked up by accession in ``filings.parquet``);
    - ``accepted``: ``filings.parquet`` itself, by the same rule;
    - ``via``: rows without a date whose ``col`` is among the rows of ``parent`` known at c;
    - ``vintage``: ``known``, or for backfilled rows ``known_est``; an end after c is unknown;
    - ``bars``: a daily bar per ``col`` session: through c, and c's own bar moved at 15:30;
    - ``session``: intraday sums per ``col`` session: the same, by column name;
    - ``static``: not cut (``why`` says what it is).

    ``blank``: columns that hold today's value, not the value of the day: emptied. ``clip``:
    end dates that move with time: at most c. ``later``: (column, date column, days): emptied
    unless that date plus ``days`` is on or before c."""

    kind: str
    col: str = ""
    parent: str = ""
    blank: tuple[str, ...] = ()
    clip: tuple[str, ...] = ()
    later: tuple[tuple[str, str, int], ...] = ()
    why: str = ""


_ID = "identity map, fitted on the whole history"
# First match wins; patterns are relative to the data root. A table that is not here is cut on
# its ``known`` or ``avail`` column.
RULES: list[tuple[str, Rule]] = [
    # prices and intraday data
    ("clean/bars/*/*.parquet", Rule("bars", "date")),
    ("clean/price_events.parquet", Rule("known", "date")),
    ("clean/delistings.parquet", Rule("known", "first_missing")),
    ("clean/intraday/daily_features.parquet", Rule("session", "session_date")),
    ("clean/intraday/parts/*/*.parquet", Rule("session", "session_date")),
    ("clean/intraday/trades/parts*/*/*.parquet", Rule("session", "session_date")),
    ("raw/dividends.parquet", Rule("dividends")),
    # identities and calendars
    ("clean/security_master.parquet", Rule("static", clip=("last_date",), why=_ID)),
    ("clean/ticker_map.parquet", Rule("static", clip=("end_date",), why=_ID)),
    ("clean/sec/security_ciks.parquet", Rule("static", why=_ID)),
    ("clean/sec/filing_ciks.parquet", Rule("static", why="accession to CIK")),
    ("clean/sec/cusip_map.parquet", Rule("static", why=_ID)),
    ("clean/sec/13f_text/cusip_map_text.parquet", Rule("static", why=_ID)),
    ("clean/sec/adv/adv_13f_map.parquet", Rule("static", why=_ID)),
    ("clean/sec/adv/adv_ciks.parquet", Rule("static", why=_ID)),
    ("clean/links/gvkey_bridge.parquet", Rule("static", why=_ID)),
    ("clean/links/customer_matches.parquet", Rule("static", why="customer name to security")),
    ("clean/alt/gov/name_index.parquet", Rule("static", why=_ID)),
    ("clean/alt/wikipedia/article_map.parquet", Rule("static", why=_ID)),
    ("clean/alt/patents/cpc_titles.parquet", Rule("static", why="names of patent classes")),
    ("clean/alt/patents/wipo_field_titles.parquet", Rule("static", why="names of fields")),
    ("clean/macro/series.parquet", Rule("static", why="list of series")),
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
    ("clean/alt/trials/studies.parquet",
     Rule("known", "first_post_date",
          blank=("status", "why_stopped", "start_date", "primary_completion_date",
                 "primary_completion_type", "completion_date", "enrollment", "enrollment_type",
                 "collaborators", "collaborator_classes", "has_results", "last_update_post_date",
                 "last_update_submit_date", "status_verified_month"),
          later=(("results_first_post_date", "results_first_post_date", 0),
                 ("results_first_submit_date", "results_first_post_date", 0)))),
    ("clean/alt/patents/patent_firms.parquet",
     Rule("known", "known", blank=("cites_total",),
          later=(("xi_nominal", "xi_known", 0), ("xi_real", "xi_known", 0)))),
    ("clean/alt/patents/weekly.parquet",
     Rule("known", "known", later=(("xi_nominal", "xi_known", 0), ("xi_real", "xi_known", 0)))),
    # Benzinga: ``known_best`` corrects ``known`` with the SEC's acceptance time
    ("clean/benzinga/earnings.parquet", Rule("known", "known_best")),
    ("clean/benzinga/news_body/*.parquet",
     Rule("via", "id", parent="clean/benzinga/news.parquet")),
    ("clean/links/mcap_quarter_end.parquet", Rule("known", "period")),
    # tables other research rounds built
    ("research/r2_edgar/typed_events.parquet", Rule("stamp", "ts")),
    ("research/news_jev/*.parquet", Rule("stamp", "published")),
    ("research/intraday/r2_earnings/paths.parquet", Rule("known", "session")),
    ("research/intraday/r2_earnings/analyst_articles.parquet", Rule("stamp_ny", "ny")),
    ("research/dx_ev2/*plan_dates*.parquet",
     Rule("via", "accn", parent="clean/sec/insider_trades.parquet")),
    ("research/fs88/*.parquet", Rule("via", "accn", parent="clean/sec/filings.parquet")),
]  # fmt: skip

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
_IX, _DX = "veyra.research.alphas.ix._ix_data", "veyra.research.alphas.dx."
SESSION_ARRAYS = (
    (_IX, "_cached", ""),  # tr_*, ft_*: the tick-trade summary and the minute-bar features
    (_IX, "bars", "bs_"),
    (_DX + "_px_bars", "stat", "bars_"),
    (_DX + "_px_delay", "stat", "delay_"),
)

# Column names of session tables: known by 15:30, prices that move with the close, and values
# that include trading after the close (not known at the close either)
_BY_1530 = re.compile(
    r"1530|first30|^open|^r_on|official_open|^split|^dividend$|_e$|^r_cut$|^r_pre_cut$|^vs_"
    r"|^vhhi$|^range_cut$|^clv_cut$|_pre$"
)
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


def cutoff_utc(d: date) -> datetime:
    """The decision time of session ``d`` (15:30 New York, 12:30 on an early close) in UTC."""
    from veyra.qa.nyse_calendar import cutoff_minutes

    m = int(np.asarray(cutoff_minutes(np.array([d], dtype="datetime64[D]"))).ravel()[0])
    t = datetime(d.year, d.month, d.day, tzinfo=config.NY) + timedelta(minutes=m)
    return t.astimezone(UTC)


def _before(col: str, dtype, moment: datetime) -> pl.Expr:
    """``col`` (a datetime, with or without a time zone) before ``moment`` (UTC)."""
    lit = pl.lit(moment.replace(tzinfo=None)).cast(pl.Datetime("us"))
    c = pl.col(col)
    if getattr(dtype, "time_zone", None):
        c = c.dt.convert_time_zone("UTC").dt.replace_time_zone(None)
    return c.cast(pl.Datetime("us")) < lit


# --------------------------------------------------------------------------- the cut world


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
    """The 15:30 snapshot of a cut panel: the raw fields cut, the derived ones computed again
    from the cut panel."""

    def __init__(self, world: World, given: Mapping[str, np.ndarray] | None):
        self.w, self.given, self.done = world, given, {}

    def __contains__(self, name) -> bool:
        return name in snapshot.FIELDS and (
            self.given is None or "last_1530" in self.given or name in self.given)  # fmt: skip

    def __iter__(self):
        return iter(n for n in snapshot.FIELDS if n in self)

    def __len__(self) -> int:
        return sum(1 for _ in self)

    def __getitem__(self, name: str) -> np.ndarray:
        if name not in self:
            raise KeyError(name)
        if name not in self.done:
            if name in snapshot.DERIVED:
                raw = {"last_1530": self["last_1530"]}
                for k, v in snapshot.derive(self.w.p, raw).items():
                    self.done[k] = self.w.store(f"snap_{k}", v)
            else:
                src = self.w.base_snapshot() if self.given is None else self.given
                self.done[name] = self.w.rows(src[name], f"snap_{name}")
        return self.done[name]


class World:
    """The inputs as they stood on session row ``c`` of panel ``p`` (see the module docstring).
    ``cut=False`` is the full data with empty caches (the control run); ``uncut`` names tables
    (relative paths) or ``"panel"`` to leave whole (:func:`explain`)."""

    def __init__(self, p: Panel, ctx: Ctx, c: int, same_day: bool, *, cut: bool = True,
                 future_members: bool = False, uncut: Iterable[str] = (), seed: int = 0):  # fmt: skip
        self.base, self.base_ctx = p, ctx
        self.c = int(c)
        self.n = self.c + 1  # rows with data
        self.T = min(self.n + PAD, p.T) if cut else self.n
        self.day: date = p.dates[self.c].astype("datetime64[D]").item()
        self.same_day, self.cut, self.seed = same_day, cut, seed + 1000 * self.c
        self.uncut = set(uncut)
        self.dir = Path(tempfile.mkdtemp(prefix="leak_", dir=_scratch()))
        self.read: dict[str, str] = {}  # tables read -> kind of cut
        self.unmapped: set[str] = set()
        self._f: np.ndarray | None = None
        self._early: pl.Series | None = None
        self._via: dict[tuple[str, str], pl.Series] = {}
        self.gone: np.ndarray | None = None
        if cut and future_members:
            self.gone = ~np.asarray(p.member[: self.T]).any(axis=0)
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

    def store(self, name: str, a: np.ndarray) -> np.ndarray:
        """``a`` as a read-only memory map of a scratch file (not private memory)."""
        f = self.dir / "panel" / f"{name}.npy"
        f.parent.mkdir(exist_ok=True)
        np.save(f, a)
        return np.asarray(_NP_LOAD(f, mmap_mode="r"))

    def rows(self, a: np.ndarray, name: str, last: Callable | None = None) -> np.ndarray:
        """The (T, N) array ``a`` through row c, ``last`` applied to that row, then empty rows;
        with ``future_members`` the columns of later members are empty too."""
        x = np.asarray(a)[: self.n]
        if not self.cut:
            return x
        empty = np.nan if x.dtype.kind == "f" else False if x.dtype.kind == "b" else -1
        y = np.full((self.T, x.shape[1]), empty, dtype=x.dtype)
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
        moved = self.same_day and "panel" not in self.uncut and name in (*FULL_DAY, "suspect")
        return self.rows(a, name, functools.partial(self._moved, name) if moved else None)

    def _moved(self, name: str, r: np.ndarray) -> np.ndarray:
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

    # ---- the context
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

    def base_mcap(self) -> np.ndarray | None:
        """The full panel's market capitalisation, found before the world is entered."""
        k = id(self.base)
        if _MCAPS.get(k, (None,))[0] is not self.base:
            _MCAPS.clear()
            _MCAPS[k] = (self.base, None)
            from veyra.research import fund

            with suppress(Exception), _no_writes():
                f = _scratch() / f"mcap_{k}.npy"
                np.save(f, fund.load(self.base, ["mcap"])["mcap"])
                _MCAPS[k] = (self.base, _NP_LOAD(f, mmap_mode="r"))
        return _MCAPS[k][1]

    def one_company(self, mcap: np.ndarray) -> np.ndarray:
        """``mcap`` with row c of companies with several share classes set to the full data's
        value moved with the line's own close, so that ``mcap_1530`` stays put as for other
        companies. (It holds the other class at its close of that day instead of at 15:30:
        some basis points of the market cap of about 20 names, left out of the check.)"""
        base, co = self.base_mcap(), self.p.company
        if base is None or co is None or not self.same_day or not self.cut:
            return mcap
        here = np.where(np.isfinite(np.asarray(self.p.close[self.c])), co[self.c], -1)
        ids, n = np.unique(here[here >= 0], return_counts=True)
        cols = np.flatnonzero(np.isin(here, ids[n > 1]))
        mcap[self.c, cols] = np.asarray(base[self.c])[cols] * self.factor()[cols]
        return mcap

    def _context(self) -> Ctx:
        b = self.base_ctx
        fund = None
        if b._fund is not None:  # given arrays (tests)
            fund = {
                k: self.rows(v, f"fund_{k}", (lambda x: x * self.factor()) if (
                    k == "mcap" and self.same_day) else None)
                for k, v in b._fund.items()
            }  # fmt: skip
        snap = _Snap(self, b._snapshot)
        return Ctx(self.p, b.start_row, fund=fund, persist=b._persist, snapshot=snap)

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
                          & _before("accepted", t, cutoff_utc(self.day)))
                .select("accn").unique().collect()["accn"]
            )  # fmt: skip
        return self._early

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
        if k == "known":
            t = schema[r.col]
            lf = lf.filter(
                (pl.col(r.col).cast(pl.Date) if t == pl.Datetime else pl.col(r.col)) <= d
            )
        elif k == "formation":
            c = pl.col(r.col)
            # the universe formed at c's close is not known at 15:30
            lf = lf.filter(c < d if self.same_day else c <= d)
        elif k == "stamp":
            lf = lf.filter(_before(r.col, schema[r.col], cutoff_utc(self.day)))
        elif k == "stamp_ny":
            ny = cutoff_utc(self.day).astimezone(config.NY)
            lf = lf.filter(_before(r.col, schema[r.col], ny.replace(tzinfo=None)))
        elif k == "accepted":
            on_time = _before("accepted", schema["accepted"], cutoff_utc(self.day))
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
            lf = lf.filter((pl.col("declaration_date") <= s) | (pl.col("ex_dividend_date") <= s))
        elif k == "fomc":  # the meeting calendar is published ahead, calls and minutes are not
            st, mr = pl.col("statement_date"), pl.col("minutes_released")
            lf = lf.filter((pl.col("type") == "meeting") | (pl.col("meeting_start") <= d))
            lf = lf.with_columns(
                pl.when((pl.col("type") == "meeting") | (st <= d)).then(st).alias("statement_date"),
                pl.when(mr <= d).then(mr).alias("minutes_released"),
            )
        elif k in ("bars", "session"):
            lf = lf.filter(pl.col(r.col) <= d)
            lf = lf.with_columns(self._moved_columns(schema, r))
        elif k != "static":
            raise ValueError(f"unknown rule {k!r} for {rel}")
        out = [pl.lit(None, dtype=schema[b]).alias(b) for b in r.blank if b in schema.names()]
        out += [pl.when(pl.col(b) > d).then(d).otherwise(pl.col(b)).alias(b) for b in r.clip]
        out += [pl.when(pl.col(w) + pl.duration(days=n) <= d).then(pl.col(b)).alias(b)
                for b, w, n in r.later if b in schema.names()]  # fmt: skip
        if "active" in schema.names() and "last_date" in r.clip:
            out.append((pl.col("active") | (pl.col("last_date") > d)).alias("active"))
        return lf.with_columns(out) if out else lf

    def _moved_columns(self, schema, r: Rule) -> list[pl.Expr]:
        """Row c of a daily or intraday table: what is not known yet, moved as in the panel."""
        out = []
        on = pl.col(r.col) == pl.lit(self.day)
        for name, t in schema.items():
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
        if _AFTER.search(name):
            return "free"
        if not self.same_day or _BY_1530.search(name):
            return "keep"
        if name in ("ret", "ret_price", "r_id", "tr_index") or _CLOSE.search(name):
            return "close"
        return "free"

    def session_array(self, a: np.ndarray, name: str) -> np.ndarray:
        """A stored per-session array (``SESSION_ARRAYS``) as known at c."""
        col = re.sub(r"^(tr|ft|bs)_", "", name)
        # the dx_px statistics use the buckets to 15:30 only
        how = "keep" if name.startswith(("bars_", "delay_")) else self._how(col)
        if how == "keep":
            return self.rows(a, f"day_{name}")
        rng = np.random.default_rng(self.seed)
        g = self.factor() if how == "close" else np.exp(rng.uniform(-MOVE, MOVE, a.shape[1]))
        return self.rows(a, f"day_{name}", lambda x: x * g)

    def bars5(self, path: Path, **kw) -> np.ndarray:
        """One array of a year of 5-minute bars, through c (its buckets after 15:30 moved)."""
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
        a[n - 1, (36 if early else 72) :] = np.nan
        return a

    # ---- running
    def score(self, fn: AlphaFn) -> np.ndarray:
        """The alpha's raw score in this world."""
        self.read, self.unmapped = {}, set()
        if self.base_ctx._snapshot is None:
            with suppress(Exception):
                self.base_snapshot()
        if self.base_ctx._fund is None and self.same_day and self.cut:
            self.base_mcap()
        for _ in range(2):
            known = {m for m in sys.modules if m.startswith("veyra.")}
            with _inside(self), np.errstate(all="ignore"), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                out = np.asarray(fn(self.p, self.ctx))
            self.ctx._cache.clear()  # the shared arrays are files in the scratch folder
            new = [m for m in sys.modules if m.startswith("veyra.") and m not in known]
            if not any(_cache_paths(sys.modules[m]) for m in new):
                break  # else a module imported on the way named its cache in the data root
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

_SCAN, _READ, _NP_LOAD = pl.scan_parquet, pl.read_parquet, np.load
_WRITE, _SINK = pl.DataFrame.write_parquet, pl.LazyFrame.sink_parquet
_ACTIVE: dict[str, object] = {"world": None, "own": 0, "guard": 0}
_SCRATCH: dict[str, object] = {}
_SNAPSHOTS: dict[int, tuple] = {}
_MCAPS: dict[int, tuple] = {}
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


def _paths(source) -> list | None:
    if isinstance(source, str | Path):
        return [source]
    if isinstance(source, list | tuple) and source and isinstance(source[0], str | Path):
        return list(source)
    return None


def _scan(source, *a, **kw):
    w: World | None = _ACTIVE["world"]
    ps = _paths(source)
    rel = None if ps is None else _rel(ps[0])
    with _outside():
        lf = _SCAN(source, *a, **kw)
        return lf if w is None or rel is None or _ACTIVE["own"] > 1 else w.cut_table(lf, rel)


def _read(source, *a, columns=None, **kw):
    ps = _paths(source)
    if _ACTIVE["world"] is None or ps is None or _rel(ps[0]) is None or _ACTIVE["own"]:
        return _READ(source, *a, columns=columns, **kw)
    kw = {k: v for k, v in kw.items() if k not in ("use_pyarrow", "memory_map", "pyarrow_options")}
    lf = _scan(source, *a, **kw)
    if columns is not None:
        names = lf.collect_schema().names()
        lf = lf.select([names[c] if isinstance(c, int) else c for c in columns])
    return lf.collect()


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
        w.unmapped.add(rel)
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
    """Python-level file access while a world is active: writes into the data root are refused,
    reads that did not come through the readers above are noted as unmapped."""
    w = _ACTIVE["world"]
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
    rel = _rel(path)
    if rel is not None and not any(fnmatch.fnmatch(rel, g) for g in PLAIN_FILES):
        w.unmapped.add(rel)


def _add_hook() -> None:
    if not _ACTIVE.get("hook"):
        sys.addaudithook(_hook)
        _ACTIVE["hook"] = True


def _modules():
    for name, m in list(sys.modules.items()):
        if name.startswith("veyra.") and name not in (__name__, "veyra.config") and m is not None:
            yield name, m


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
def _state_names(file: str) -> tuple[str, ...]:
    """Module-level ``_NAME = {}`` (or ``[]``, ``set()``) of a source file: its caches."""
    try:
        tree = ast.parse(Path(file).read_bytes())
    except (OSError, SyntaxError):
        return ()
    out = []
    for n in tree.body:
        t = n.targets[0] if isinstance(n, ast.Assign) and len(n.targets) == 1 else (
            n.target if isinstance(n, ast.AnnAssign) else None)  # fmt: skip
        empty = n.value is not None and ast.unparse(n.value) in ("{}", "[]", "set()", "dict()") if (
            isinstance(t, ast.Name)) else False  # fmt: skip
        if empty and t.id.startswith("_"):
            out.append(t.id)
    return tuple(out)


# caches that hold for both worlds: keyed on the panel object itself, or on files and code
_KEEP_STATE = ("_PRICE_TAGS", "_PANEL_TAGS", "_MODULE_SRC")
_KEEP_FUNCS = ("veyra.research.sources", "veyra.research.alphas.dx._cache", "veyra.config",
               "veyra.qa.nyse_calendar", "veyra.research.fast_kernels")  # fmt: skip


def forget() -> None:
    """Empty the caches the research modules keep in memory (they are filled again on use)."""
    for name, m in _modules():
        if name.startswith("veyra.lab"):
            continue
        for k in _state_names(getattr(m, "__file__", None) or ""):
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
        old.append((obj, name, getattr(obj, name)))
        setattr(obj, name, value)

    def cut_reader(orig, prefix):
        def f(p, *a, **kw):
            name = prefix + next(x for x in a if isinstance(x, str))
            hit = None
            if p is w.p:
                with _outside():
                    hit = _stored(orig, w.base, name)
            return orig(p, *a, **kw) if hit is None else w.session_array(hit, name)

        return f

    def load(p, items):
        out = load_fund(p, items)
        if p is w.p and "mcap" in out:
            out["mcap"] = w.one_company(out["mcap"])
        return out

    from veyra.research import fund

    load_fund = fund.load
    swap = {id(_RESEARCH_DIR): research_dir, id(load_fund): load}
    for mod, fn, prefix in SESSION_ARRAYS:
        if mod in sys.modules:
            orig = getattr(sys.modules[mod], fn)
            swap[id(orig)] = cut_reader(orig, prefix)
    ev = sys.modules.get(_DX + "_ev_common")
    if ev is not None:  # "the table reaches the panel's end" does not hold in a cut world
        swap[id(ev.require_through)] = lambda df, *a, **kw: df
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
        for obj, k, v in ((pl, "scan_parquet", _scan), (pl, "read_parquet", _read),
                          (np, "load", _load), (pl.DataFrame, "write_parquet", _write_parquet),
                          (pl.LazyFrame, "sink_parquet", _sink_parquet)):  # fmt: skip
            put(obj, k, v)
        _ACTIVE["world"] = w
        yield w
    finally:
        _ACTIVE["world"] = None
        for obj, k, v in reversed(old):
            setattr(obj, k, v)
        forget()


_RESEARCH_DIR = P.research_dir


def _stored(orig, p: Panel, name: str) -> np.ndarray | None:
    """The array ``name`` stored for the full panel ``p``, None when it is not there."""
    g = orig.__globals__
    if orig.__module__ == _IX:
        f = _RESEARCH_DIR() / "ix" / g["_key"](p) / f"{name}.npy"
    else:
        f = _RESEARCH_DIR() / "dx_px" / g["U"].panel_key(p, g["VERSION"]) / f"{name}.npy"
    return np.asarray(_NP_LOAD(f, mmap_mode="r")) if f.exists() else None


# --------------------------------------------------------------------------- choosing the cuts


def default_cuts(p: Panel, seed: int = 0) -> list[int]:
    """Two sessions of 2012-2021 on which much becomes known: the last session of a January,
    April, July or October (a month end, a universe formation and the earnings season) of the
    first half, and a random session of the second or third week of the month after (10-Q
    and 13F filings, no month end) of the second half. The later one costs more: the alpha
    runs on every session before it."""
    rng = np.random.default_rng(seed)
    lo, hi = P.IS_START, P.EX_END
    d = p.dates.astype("datetime64[D]")
    mid = np.datetime64(date(lo.year + (hi.year - lo.year + 1) // 2, 1, 1))
    ok = (d >= np.datetime64(lo)) & (d <= np.datetime64(hi))
    m = d.astype("datetime64[M]")
    month = m.astype(int) % 12 + 1
    dom = (d - m.astype("datetime64[D]")).astype(int) + 1
    last = np.r_[m[1:] != m[:-1], True]
    a = np.flatnonzero(ok & last & np.isin(month, (1, 4, 7, 10)) & (d < mid))
    b = np.flatnonzero(ok & (dom >= 8) & (dom <= 16) & np.isin(month, (2, 5, 8, 11)) & (d >= mid))
    out = [int(rng.choice(x)) for x in (a, b) if x.size]
    if out:
        return out
    # a short panel (tests): a month end and a session inside a month of the last half
    x = np.flatnonzero(last[:-1])
    x = x[x >= p.T // 2]
    return sorted({int(x[0]) if x.size else p.T // 2, int(p.T * 0.8)})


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


def choose_cuts(p: Panel, x: np.ndarray, seed: int = 0) -> list[int]:
    """``default_cuts``, except that a session on which fewer than ``FEW_CHANGES`` scores move
    gives way to the busiest session of 2012-2021 (an alpha on rare events shows a look-ahead of
    a day or two only near an event)."""
    cuts = default_cuts(p, seed)
    quiet = [c for c in cuts if _changes(x, p.primary, c, c + 1)[c] < FEW_CHANGES]
    if not quiet:
        return cuts
    lo, hi = max(p.index(P.IS_START), 1), p.index(P.EX_END)
    if hi - lo < 20:
        lo, hi = p.T // 2, p.T - 2
    n = _changes(x, p.primary, lo, hi + 1)
    n[hi + 1 :] = 0
    out = [c for c in cuts if c not in quiet]
    for c in quiet:
        best = int(np.argmax(n))
        out.append(best if n[best] > n[c] else c)
        n[max(best - 21, 0) : best + 22] = 0  # a second one elsewhere
    return sorted(set(out))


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
        return (f"{self.cells:,} of {self.compared:,} scores differ, on {len(self.rows):,} sessions "
                f"from {d[0]} to {d[1]}; e.g. {p.ids[i]} on {p.dates[t]}: {a:.6g} with the full "
                f"data, {b:.6g} without the later data")  # fmt: skip


def compare(full: np.ndarray, cut: np.ndarray, cells: np.ndarray, start: int = 0,
            rtol: float = RTOL) -> Difference | None:  # fmt: skip
    """Where ``cut`` (T' rows) differs from the same rows of ``full`` on the name-sessions
    ``cells`` (the universe: the evaluator reads no other score): a value more than ``rtol`` x
    (its own size or the row's median size) away, or missing in one of them."""
    differ = compared = 0
    rows, worst, top = [], None, -1.0
    for t in range(start, cut.shape[0]):
        ok = cells[t]
        a, b = np.asarray(full[t][ok], np.float64), np.asarray(cut[t][ok], np.float64)
        fa, fb = np.isfinite(a), np.isfinite(b)
        n = int(np.count_nonzero(fa | fb))
        if not n:
            continue
        compared += n
        size = np.abs(a[fa])
        med = float(np.median(size)) if size.size else 0.0
        with np.errstate(invalid="ignore"):
            gap = np.abs(a - b)
            bad = (fa != fb) | (fa & fb & (gap > rtol * np.maximum(np.abs(a), med) + 1e-12))
        if bad.any():
            differ += int(bad.sum())
            rows.append(t)
            score = np.where(bad, np.where(fa & fb, gap / max(med, 1e-12), 1.0), -1.0)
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


def world(p: Panel, ctx: Ctx, c: int, same_day: bool, future_members: bool = False) -> World:
    """The world of (panel, cut), kept between calls: its shared arrays (market cap, style
    exposures, ...) are built once for all the alphas checked in this process."""
    k = (id(p), id(ctx), int(c), same_day, future_members)
    if k in _WORLDS and _WORLDS[k].base is p:
        _WORLDS.move_to_end(k)
        return _WORLDS[k]
    while len(_WORLDS) >= KEEP_WORLDS:
        _WORLDS.popitem(last=False)[1].close()
    _WORLDS[k] = World(p, ctx, c, same_day, future_members=future_members)
    return _WORLDS[k]


def close_worlds() -> None:
    """Delete the kept worlds and their scratch files."""
    while _WORLDS:
        _WORLDS.popitem()[1].close()


def decides_at_1530(alpha: Alpha | AlphaFn) -> bool:
    """Round-2 and lab alphas (and bare functions) decide at 15:30, the others at the close."""
    return not isinstance(alpha, Alpha) or alpha.name.startswith(("r2_", "lab_"))


def _error(e: BaseException) -> str:
    return f"{type(e).__name__}: {e}".replace("\n", " ")[:300]


def _unmapped(names: Iterable[str]) -> str:
    s = sorted(names)
    more = f" and {len(s) - 3} more" if len(s) > 3 else ""
    return f"untestable: reads {', '.join(s[:3])}{more} without a date of knowledge"


def check(
    alpha: Alpha | AlphaFn,
    p: Panel,
    ctx: Ctx,
    *,
    cuts: Iterable | None = None,
    raw: np.ndarray | None = None,
    same_day: bool | None = None,
    future_members: bool = False,
    rtol: float = RTOL,
    seed: int = 0,
    info: dict | None = None,
) -> list[str]:
    """Look-ahead problems of one alpha on the real data: empty when its scores up to each cut
    are the same without anything known later; ``"untestable: ..."`` when nothing could be
    compared; ``"error: ..."`` when the alpha failed. Never raises for the alpha's sake.

    ``cuts``: rows or dates (default: ``choose_cuts``). ``raw``: the alpha's score on ``p`` when
    the caller has it already (saves one run). ``same_day``: the alpha decides at 15:30
    (default ``decides_at_1530``). ``future_members``: also empty the columns of securities
    that join the universe only after the cut. ``info``: filled with the cuts, the tables read
    and the number of scores compared.

    Cost: one run of the alpha per cut on the sessions before it, with empty caches, and one
    more run on everything when a difference is found."""
    fn = alpha.fn if isinstance(alpha, Alpha) else alpha
    same_day = decides_at_1530(alpha) if same_day is None else same_day
    info = {} if info is None else info
    info.update(cuts=[], read={}, compared=0)
    if raw is None:
        try:
            raw = _full_score(fn, p, ctx)
        except Exception as e:  # noqa: BLE001 - reported
            return [f"error: on the full data: {_error(e)}"]
    raw = np.asarray(raw)
    if raw.shape != p.ret.shape:
        return [f"error: score shape {raw.shape}, panel {p.ret.shape}"]
    rows = choose_cuts(p, raw, seed) if cuts is None else _rows(p, cuts)
    info["cuts"] = [str(p.dates[c]) for c in rows]
    out: list[str] = []
    tested, unmapped = 0, set()
    control: World | None = None
    fresh: np.ndarray | None = None
    for c in sorted(rows):
        day = p.dates[c]
        if not _varies(raw[max(c - 252, 0) : c + 1]):
            continue  # nothing to compare in the year before this cut
        w = world(p, ctx, c, same_day, future_members)
        try:
            x = w.score(fn)
        except Exception as e:  # noqa: BLE001
            out.append(f"error: in the world that ends on {day}: {_error(e)}")
            continue
        info["read"].update(w.read)
        unmapped |= w.unmapped
        x = x[: c + 1]
        d = compare(raw, x, p.primary, rtol=rtol)
        tested += 1
        info["compared"] += int(np.count_nonzero(np.isfinite(raw[: c + 1]) & p.primary[: c + 1]))
        if d is None:
            continue
        if fresh is None:
            control = control or World(p, ctx, p.T - 1, same_day, cut=False)
            try:
                fresh = control.score(fn)
            except Exception as e:  # noqa: BLE001
                out.append(f"error: on the full data with empty caches: {_error(e)}")
                fresh = raw
        d2 = compare(fresh, x, p.primary, rtol=rtol)
        if d2 is None:
            out.append(f"stale: the scores change when the stored arrays are computed again "
                       f"({d.text(p)}); without them no look-ahead at {day}")  # fmt: skip
        else:
            what = "after 15:30 of that day" if same_day else "after that day"
            out.append(f"look-ahead: with nothing known {what}, scores up to {day} change: "
                       f"{d2.text(p)}")  # fmt: skip
    if control is not None:
        control.close()
    if unmapped:
        out.append(_unmapped(unmapped))
    if not tested and not out:
        return ["untestable: no score that varies across names in the year before the cuts "
                f"({', '.join(info['cuts'])})"]  # fmt: skip
    return out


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
            w = World(p, ctx, p.T - 1, False, cut=False)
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
    raw = _full_score(fn, p, ctx) if raw is None else np.asarray(raw)
    c = _rows(p, [cut])[0]

    def run(**kw):
        w = World(p, ctx, c, same_day, **kw)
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
