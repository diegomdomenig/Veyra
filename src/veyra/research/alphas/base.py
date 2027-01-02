"""Alpha registry and the shared context alphas are computed from.

An alpha is a function ``fn(p, ctx) -> (T, N) array``: a raw score per session and security,
where row t may use panel rows up to and including t only (decided on day t). Larger
means "buy". The evaluator (``veyra.research.evaluate``) restricts it to the universe, ranks
and neutralises it, so alphas need not do that themselves.

``Ctx`` caches quantities many alphas share (market return, industries, betas, residual
returns), each computed from data up to row t only.

Precision (decision 12): on a float32 panel (the default) the context keeps its (T, N) panels
in float32 (``Ctx.get``), and the ``ops`` helpers keep float32 inputs in float32. Alphas
work in float32 and take float64 locally where precision matters (long cumulative sums);
an alpha that upcasts to float64 still works, with more memory.

**Two kinds** (docs/lab/open_close.md). ``Alpha.at`` says when an alpha decides and trades:

- ``"close"``: at 15:45 of day t, for the closing auction of t (its orders must be in before 15:50).
  That is the hour of a context with ``Ctx.on_time``, the lab's; in any other an alpha decides at
  15:30, as the library did before 2027;
- ``"open"``: at 09:25 of day t, for the opening auction of t. Of day t it knows the trades
  before 09:25 (``ctx.snap("last_0925")`` ...), what was published by then, and which splits and
  dividends take effect. Not the open, ``r_on`` or anything of the panel's row t.

Row t of the score is the decision of day t in both. ``@alpha(..., at="both")`` makes one of each
from one function (``NAME`` and ``NAME__open``), which is called with the context of its kind
(``Ctx.view``). Such a function reads ``ctx.r_now``, ``ctx.logp_now``, ``ctx.mcap_now`` and
``ctx.by_now(x)`` and needs no case of its own; ``ctx.at`` is there when it does.
"""

from __future__ import annotations

import functools
import gc
import hashlib
import mmap
import os
import re
import sys
from collections import OrderedDict
from collections.abc import Callable
from dataclasses import dataclass, field, replace

import numpy as np

from veyra.research import ops
from veyra.research.panel import Panel, market_return

EVEN = 1e-6  # a return of less is that of an unchanged price: what rounding leaves of it
_PRICE_TAGS: dict[int, tuple[np.ndarray, str]] = {}


def price_tag(p: Panel) -> str:
    """Short hash of the panel's closes and returns. A disk cache built from prices must
    put it in its key: a panel with the same dates and ids but other prices (a 15:30
    panel) must not read the close panel's files."""
    hit = _PRICE_TAGS.get(id(p.close))
    if hit is not None and hit[0] is p.close:
        return hit[1]
    h = hashlib.blake2b(digest_size=6)
    h.update(np.ascontiguousarray(p.close).view(np.uint8))
    h.update(np.ascontiguousarray(p.ret).view(np.uint8))
    tag = h.hexdigest()
    _PRICE_TAGS[id(p.close)] = (p.close, tag)
    return tag


@dataclass(frozen=True)
class Alpha:
    name: str
    family: str  # catalogue family letter, see docs/research_ideas.md
    idea: str  # catalogue id(s), e.g. "A1"
    description: str
    fn: Callable[[Panel, Ctx], np.ndarray] = field(repr=False)
    # Neutralisation applied by the evaluator: "industry" demeans within 2-digit SIC; "market"
    # only demeans, for alphas whose bet is on industries themselves. "+style" also regresses
    # out beta, volatility and size (veyra.research.risk), the library default since
    # 2026-12-10: it helped momentum and low-risk alphas and made the library less redundant.
    neutral: str = "industry+style"
    horizon: str = ""
    # Position sizing: "rank" holds the neutralised rank score; "vol" divides it by each
    # name's 63-session volatility first, so names contribute similar risk
    # (veyra.research.evaluate.weights).
    scale: str = "rank"
    # Cross-sectional transform of the raw score before neutralising: "rank" (the default)
    # or "z", a z-score of the score winsorised at the 1st/99th percentiles and clipped at
    # +-3 (veyra.research.evaluate.prepare). Lets an alpha be tested in both forms.
    transform: str = "rank"
    # The thesis is itself a style (a risk premium: low volatility, low beta, idiosyncratic
    # volatility and the like). Such an alpha is judged on its industry-only version (or
    # market-only, for "market" alphas), with the style-neutral version beside it; every
    # other alpha is judged style-neutral with industry-only beside it (decision 5 of
    # docs/alpha_research/decisions.md, ``veyra.research.evaluate.neutral_pair``).
    style_thesis: bool = False
    # Conditioning on a subset (``ops.gate``): the score is NaN outside the subset on
    # purpose. With ``gated`` the evaluator gives every universe name without a score the
    # neutral transformed score 0 instead of no position, and leaves names at exactly 0 out
    # of the neutralisation: they hold zero weight unsmoothed, and a name that leaves the
    # subset fades out with the smoothing instead of being dropped at once
    # (``veyra.research.evaluate.prepare`` and ``weights``).
    gated: bool = False
    # When it decides and trades: "close" (15:45 in the lab, else 15:30; closing auction) or "open"
    # (09:25, opening auction of the same day). See the module docstring.
    at: str = "close"


REGISTRY: dict[str, Alpha] = {}
SCALES = ("rank", "vol")
TRANSFORMS = ("rank", "z")
KINDS = ("close", "open")
SNAP_0925 = (
    "last_0925", "high_0925", "low_0925", "vwap_0925", "volume_0925", "trades_0925",
    "n_minutes_0925", "r_0925", "logp_0925",
)  # fmt: skip
SNAP_1545 = (
    "last_1545", "high_1545", "low_1545", "vwap_1545", "volume_1545", "trades_1545",
    "n_minutes_1545", "q_1545", "r_1545", "logp_1545", "r_id_1545",
)  # fmt: skip
TWIN = "__open"  # what the open alpha of ``at="both"`` has behind its name


class TooEarly(ValueError):
    """A value of 15:30 or 15:45 asked for by an alpha that decides at 09:25."""


def alpha(
    name: str, family: str, idea: str, description: str, neutral: str | None = None,
    horizon: str = "", scale: str = "rank", transform: str = "rank",
    style_thesis: bool = False, gated: bool = False, at: str = "close",
):  # fmt: skip
    """Register ``fn`` as an alpha. ``neutral`` is the headline neutralisation: by default
    ``"industry+style"``, or for a ``style_thesis`` the same without the styles
    (``"industry"``; a styled ``neutral`` given with ``style_thesis`` is stripped to its
    base), so that everything reading ``Alpha.neutral`` uses the version the alpha is
    judged on. ``gated``: see ``Alpha.gated``. ``at``: ``"close"``, ``"open"``, or ``"both"`` for
    the two alphas ``name`` (close) and ``name__open`` of one function."""
    if scale not in SCALES:
        raise ValueError(f"unknown scale {scale!r}")
    if transform not in TRANSFORMS:
        raise ValueError(f"unknown transform {transform!r}")
    if at not in (*KINDS, "both"):
        raise ValueError(f'unknown kind {at!r}: at is "close", "open" or "both"')
    if neutral is None:
        neutral = "industry+style"
    if style_thesis:
        neutral = neutral.partition("+")[0]

    def deco(fn):
        a = Alpha(
            name, family, idea, description, fn, neutral, horizon, scale, transform,
            style_thesis, gated, "open" if at == "open" else "close",
        )  # fmt: skip
        made = [a, replace(a, name=name + TWIN, at="open")] if at == "both" else [a]
        for x in made:
            if x.name in REGISTRY:
                raise ValueError(f"alpha {x.name} registered twice")
        REGISTRY.update((x.name, x) for x in made)
        return fn

    return deco


def get(name: str) -> Alpha:
    if name not in REGISTRY:
        raise KeyError(f"unknown alpha {name!r}; known: {', '.join(sorted(REGISTRY))}")
    if on_get is not None:
        on_get(name)
    return REGISTRY[name]


on_get: Callable[[str], None] | None = None  # told of every ``get`` (``shared_inputs``)


def private_bytes(v, depth: int = 0) -> int:
    """Memory that ``v`` (an array, a frame, or a container or object of ours holding them) has
    by itself: memory maps, shared by all processes, count as nothing, nor does the panel."""
    if isinstance(v, np.ndarray):
        while isinstance(v.base, np.ndarray):
            v = v.base
        return 0 if isinstance(v.base, mmap.mmap | memoryview) else v.nbytes
    if isinstance(v, type):  # (a class: the frames' has ``estimated_size``, too)
        return 0
    if hasattr(v, "estimated_size"):  # a polars frame
        return v.estimated_size()
    if depth < 4 and isinstance(v, dict | list | tuple):
        return sum(private_bytes(x, depth + 1) for x in (v.values() if isinstance(v, dict) else v))
    if type(v).__module__.startswith(("veyra.", "scipy.")) and not isinstance(
        v, Panel | Ctx | type
    ):
        held = [getattr(v, k, None) for k in getattr(type(v), "__slots__", ())]  # (a dataclass)
        return private_bytes([*held, *getattr(v, "__dict__", {}).values()], depth)
    return 0


# Modules whose memos (module-level dicts and lists, ``functools`` caches) hold loaded tables
_MEMO_MODULES = ("veyra.research.alphas.", "veyra.research.relations", "veyra.research.intraday.",
                 "veyra.sec.", "veyra.links.", "veyra.benzinga.", "veyra.alt.")  # fmt: skip
MEMO_LEAST = 1 << 20
MEMO_BYTES = 256 << 20  # what they may hold together between two ideas (``trim_memos``)


def trim_memos(limit: int = MEMO_BYTES) -> int:
    """Empty the memos of the alphas' modules, the largest first, until they hold ``limit`` bytes
    or less (they are filled again on use). Returns what they held. Call it between two
    alphas, not inside one."""
    held = []
    for name, m in list(sys.modules.items()):
        if m is None or not name.startswith(_MEMO_MODULES):
            continue
        for v in list(vars(m).values()):
            if isinstance(v, functools._lru_cache_wrapper):
                # its table of results; a bounded cache refers to each result by itself
                size = sum(map(private_bytes, gc.get_referents(v)))
                held.append((size, id(v), v.cache_clear))
            elif type(v) in (dict, OrderedDict, list):
                held.append((private_bytes(v), id(v), v.clear))
    held = list({i: (size, drop) for size, i, drop in held}.values())  # one imported twice
    total = left = sum(size for size, _ in held)
    for size, drop in sorted(held, key=lambda h: -h[0]):
        if left <= limit or size < MEMO_LEAST:  # (small: a table of names, not a memo)
            break
        drop()
        left -= size
    return total


class Ctx:
    """Lazily computed, cached derived panels. ``start_row`` lets expensive alphas skip rows
    that no evaluation window needs.

    Round-2 alphas decide at 15:30 (``veyra.research.snapshot``): row t of their score may
    use the 15:30 snapshot of t (``snap``, ``r_1530``, ``logp_1530``, ``r_id_1530``,
    ``mcap_1530``), the open and ``r_on`` of t, and full daily bars of rows before t only.
    The return-based quantities below (``lr``, ``beta``, ``vol63``, ...) include row t's
    close, so a 15:30 alpha uses them delayed one session
    (``veyra.research.leak.assert_no_same_day_leak`` checks this).

    ``style_lag``: sessions by which the evaluator delays the close-based exposures it builds
    weights from (style exposures for neutralisation, volatility for ``scale="vol"``):
    a weight for session t is decided at 15:30 of t (decision 1), so it
    may only use them through t-1. 0 on a panel whose row t is already the 15:30 state.

    ``at``: the kind of alpha it is for (see the module docstring). A context is made for
    ``"close"``; ``view("open")`` is the same context for the other kind."""

    style_lag: int = 1
    at: str = "close"

    # ``shared_inputs.enable``: what slow ``get`` calls compute is read from and kept in one
    # store on disk for all processes; cached arrays are then read-only
    _store = None
    # Bound on the private memory of the cached arrays, in bytes (None: no bound). Over it the
    # least recently used ones go and are computed (or mapped) again when asked for (``_bound``).
    max_bytes: int | None = None
    # Times ``max_bytes`` that arrays pass only when they went ``OFTEN`` times; twice this is
    # passed by nothing but the one array just asked for
    HARD = 2.0
    OFTEN = 3

    def __init__(
        self, p: Panel, start_row: int = 0, fund: dict[str, np.ndarray] | None = None,
        persist: bool = False, snapshot: dict[str, np.ndarray] | None = None,
    ):  # fmt: skip
        self.p = p
        self.start_row = start_row
        self._cache: dict[str, np.ndarray] = {}
        self._sizes: dict[str, int] = {}  # private bytes per key, least recently used first
        self._made: set[str] = set()  # the keys that ``get`` made
        self._dropped: dict[str, int] = {}  # times by ``_bound``, since the last ``evict``
        self._again: set[str] = set()  # of these, asked for again: kept until ``evict``
        self._fund = fund  # fundamentals given directly (tests); None reads veyra.research.fund
        # snapshot arrays given directly (tests): raw fields, derived ones optional; None reads
        # veyra.research.snapshot, ``closing`` and ``opening``
        self._snapshot = snapshot
        # keep expensive shared panels (style exposures, ...) on disk across processes
        # (veyra.research.derived); they are then read-only memory maps
        self._persist = persist and fund is None

    @property
    def float_dtype(self) -> np.dtype:
        """Float type of the context's (T, N) panels: the panel's (``Panel.float_dtype``)."""
        return np.dtype(self.p.ret.dtype) if self.p.ret.dtype.kind == "f" else np.dtype(
            np.float64)  # fmt: skip

    def _single(self, v):
        """``v`` in the context's float type when it is a (T, N) float64 panel and the
        context is single precision (decision 12); anything else unchanged."""
        dt = self.float_dtype
        if (isinstance(v, np.ndarray) and v.dtype == np.float64 and dt != v.dtype
                and v.shape == self.p.ret.shape):  # fmt: skip
            return v.astype(dt)
        return v

    def get(self, key: str, fn: Callable[[], np.ndarray], double: bool = False) -> np.ndarray:
        """The cached array ``key``, computed by ``fn`` the first time. On a float32 panel a
        (T, N) float64 result is kept in float32 (half the memory) unless ``double`` (for a
        long cumulative sum whose differences are taken later). ``fn`` must give a value:
        the context may have dropped the array since the caller last saw it."""
        key = self.own_key(key)
        if key in self._cache:
            value = self._cache[key]
            if key in self._sizes:  # now the most recently used
                self._sizes[key] = self._sizes.pop(key)
            return value
        build = fn if double else (lambda: self._single(fn()))
        if self._persist:
            from veyra.research import derived

        if self._persist and derived.persistent(key):
            value = derived.load_or_build(self, key, build)
        elif self._store is not None:
            value = self._store.get(key, fn, build, double)
        else:
            value = build()
        if value is None:
            raise ValueError(f"the function for {key!r} gave None: it must compute the array")
        dict.__setitem__(self._cache, key, value)  # (not one of ``shared_inputs.Tracked``'s)
        if self.max_bytes is not None:
            self._bound(key, value)
        return value

    # ---- the two kinds
    def view(self, at: str) -> Ctx:
        """This context for alphas of the kind ``at``. Both share everything they hold (one
        ``__dict__``): the panel, the cache, the store on disk. Only ``at`` differs, and with it
        the names of the arrays that an idea computes itself (``own_key``)."""
        if at not in KINDS:
            raise ValueError(f"unknown kind {at!r}; known: {KINDS}")
        if at == self.at:
            return self
        cls = type(self)
        if at == "close":
            other = cls.__mro__[1]
        elif (other := cls.__dict__.get("_for_open")) is None:
            other = type(f"{cls.__name__}AtOpen", (cls,), {
                "at": "open", "__module__": cls.__module__, "__doc__": cls.__doc__})  # fmt: skip
            cls._for_open = other
        out = other.__new__(other)
        out.__dict__ = self.__dict__
        return out

    def own_key(self, key: str) -> str:
        """The cache key of what the calling code computes. An alpha made for both kinds gives
        the same name to two different arrays (one with the 15:45 price, one without), so in the
        open kind its keys get a prefix. The library's shared arrays and its helper modules
        (``veyra.research...``, or ``_name`` under ``alphas``) give the same array to both."""
        if self.at == "close" or key.startswith("open__"):
            return key
        return f"open__{key}" if self._for_an_idea() else key

    @staticmethod
    def _for_an_idea() -> bool:
        """Whether the code that called the context's method is an idea's, not the library's."""
        f = sys._getframe(2)
        while f.f_back is not None and f.f_code.co_name in ("get", "group_mean", "own_key"):
            f = f.f_back
        name = f.f_globals.get("__name__", "")
        return not (name.startswith("veyra.") and not name.startswith("veyra.lab.") and (
            not name.startswith("veyra.research.alphas.") or name == __name__
            or name.rpartition(".")[2].startswith("_")))  # fmt: skip

    def _needs_close(self, what: str, instead: str) -> None:
        if self.at == "open":
            raise TooEarly(f"{what} is not known at 09:25, when an alpha with at=\"open\" decides: "
                           f"use {instead}")  # fmt: skip

    @property
    def decides(self) -> str:
        """The decision this context is for, as ``timing`` names it: ``"open"`` (09:25), ``"close"``
        (15:45) or, without ``on_time``, ``"close_1530"``."""
        return "close_1530" if self.at == "close" and not self.on_time else self.at

    def row_of(self, known, stamp=None) -> np.ndarray:
        """The first row whose decision may use each event (``p.T``: none). ``known``: the day from
        which a 15:30 decision may, as the tables have it, weekends included. ``stamp``: when it
        came out (UTC). At the close the first session on or after ``known``, or the day of the stamp
        when that is between 15:30 and 15:45; at the open the same one if the stamp is before its
        09:25, else the next. Use ``events`` where you can: it knows which tables are out the
        evening before."""
        from veyra.research import timing

        return timing.row_of(self.p.dates, known, stamp, self.decides)

    def events(self, path, columns=(), where=None):
        """A table as a polars frame, ``path`` relative to ``data/`` (a pattern or a list for several
        files), with the session that may use each row first, for this kind of alpha:

        - ``_t``: that row of the panel. Rows that only count after the last session are left out;
          what was known before the first one has 0.
        - ``_i``: the stock's column, where the table has ``security_id``; other securities are
          left out. Tables of links have ``_i`` for ``src_id`` and ``_j`` for ``dst_id``.

        ``columns``: those you want (default all). The dates are done with this: no ``known``, no
        shift. Of bars and features by session, ``_t`` is the session after, except when you ask
        for nothing but columns that the day's own decision knows (``_1545``, ``_0925``). Values
        that a row gets later than the rest of it (``xi_real`` of a patent) come when you name them,
        and the row then counts from the day after they were there.

        ``where``: a polars filter, done while the table is read: for the big ones, and for tables
        that go by company, filing or article, which have ``_t`` only::

            e = ctx.events("clean/sec/events.parquet", ["event_type"])
            e = e.filter(pl.col("event_type") == "8k_5.02")
            x = np.zeros(p.ret.shape, np.float32)
            x[e["_t"], e["_i"]] = 1.0

            e = ctx.events("clean/sec/facts.parquet", ["cik", "val"],
                           where=(pl.col("tag") == "NetIncomeLoss") & pl.col("cik").is_in(p.cik))

        An idea has no other way to a table that says when its rows were known. The rules per table,
        with the reasons, are in ``veyra.research.timing``."""
        from veyra.research import timing

        for x in [path] if isinstance(path, (str, os.PathLike)) else path:
            if ".." in str(x).replace("\\", "/").split("/"):
                raise ValueError(f"{x}: a path for ctx.events starts at data/ and has no '..' in it")
        return timing.events(self.p, self.decides, path, columns, where)

    def by_now(self, x: np.ndarray) -> np.ndarray:
        """``x``, whose row t holds what was known at 15:30 of t (what the library's helpers give of
        filings, links and news), as this kind may read it: as it is at the close (without what came
        since 15:30), one session later at the open, which loses the evening and the morning. So rather take what is there
        for both kinds: ``events``, ``fund``, ``news_count``, ``macro``. Whole-day values need
        ``ops.delay(x, 1)`` in both kinds."""
        return ops.delay(x, 1) if self.at == "open" else x

    def _bound(self, key: str, value) -> None:
        """Make room for the new ``key``. Over ``max_bytes`` the least recently used arrays that
        ``get`` made go. An array asked for again after it went stays, and so does what an
        alpha put into the cache by hand (slow to make again, and in no store): one that goes
        round more arrays than fit would else compute each of them on every round. Over
        ``HARD`` times ``max_bytes`` these go, too, the least recently used first; but one that
        went ``OFTEN`` times is needed in every round of a loop, and making it each time could
        take hours: it stays up to twice that limit."""
        if len(self._sizes) and not self._sizes.keys() <= self._cache.keys():  # (it was cleared)
            self._sizes = {k: s for k, s in self._sizes.items() if k in self._cache}
        self._made.add(key)
        self._sizes[key] = private_bytes(value)
        if key in self._dropped:
            self._again.add(key)
        for k, v in list(dict.items(self._cache)):
            if k not in self._sizes:  # put in by hand
                self._sizes[k] = private_bytes(v)
        total = sum(self._sizes.values())
        for limit, stay in (
            (self.max_bytes, lambda k: k in self._again or k not in self._made),
            (self.max_bytes * self.HARD, lambda k: self._dropped.get(k, 0) >= self.OFTEN),
            (self.max_bytes * self.HARD * 2, lambda k: False),
        ):
            for k, size in list(self._sizes.items()):
                if total <= limit:
                    return
                if size and k != key and not stay(k):
                    total -= size
                    self._forget(k)
                    self._dropped[k] = self._dropped.get(k, 0) + 1

    def _forget(self, key: str) -> None:
        self._cache.pop(key, None)
        self._sizes.pop(key, None)
        self._made.discard(key)

    def use_store(self, store) -> None:
        """Serve slow ``get`` calls from ``store`` (``shared_inputs.enable``)."""
        from veyra.research.shared_inputs import Tracked

        self._store = store
        self._cache = Tracked(store, self._cache)

    # keys of the shared panels below and of the evaluator's shared arrays: kept by ``evict``
    _SHARED = re.compile(
        r"^(sic|lr|lr_on|lr_id|lr_vwap|mkt|beta|ind_lr|rel_lr|vol63|dv\d+|mcap_15\w*|snap__\w+"
        r"|fund_\w+|liq_rank\d+|style_\w+|factor_returns|log_mcap|cost_\w+|univ_packed"
        r"|fwd\w+|inverse_vol\w*|mrfactor_\w+)$"
    )

    def cached_keys(self) -> set[str]:
        return set(self._cache)

    def evict(self, keep: set[str]) -> None:
        """Drop every cached array except those in ``keep`` and the shared panels (the ones
        this class and the evaluator build for every alpha): an alpha's own intermediates go
        once its batch is done, so a process evaluating many alphas does not grow without
        bound. With ``max_bytes`` the memos of the alphas' modules are trimmed too."""
        for k in self.cached_keys() - keep:
            if not self._SHARED.match(k):
                self._forget(k)
        self._dropped.clear()
        self._again.clear()
        if self.max_bytes is not None:
            trim_memos()

    # ---- fundamentals
    # Whether an idea of the closing auction decides at 15:45 and gets all that was public by then:
    # the prices (``r_now`` ...), events and news of the last quarter of an hour, and fundamentals that
    # count from the minute a report was accepted (``fund_ontime``). The lab's context says yes.
    # Without it everything is at the close what the alphas before 2027 had: 15:30, and reports
    # from the day after filing.
    on_time = False

    def fund(self, item: str) -> np.ndarray:
        """Point-in-time fundamental ``item`` (``veyra.research.fund.ITEMS``), NaN unknown: row t
        has what the decision of t knows. A 10-K or 10-Q counts from the first decision after EDGAR
        accepted it; what an earnings release dates (``eps_q``, ``eps_sue``, ``revenue_q``,
        ``revenue_sue``, ``net_income_q``, ``earnings_ann``) from the first one after the release.
        ``mcap`` is ``mcap_now`` at the open, but at the close it holds the close of t itself (an
        alpha of the closing auction takes ``mcap_now``)."""
        own = (self.at == "open" or self.on_time) and self._for_an_idea()
        if own and item == "mcap" and self.at == "open":
            return self.mcap_now
        return self._fund_of(item, own)

    def _fund_of(self, item: str, own: bool) -> np.ndarray:
        """``own``: as the decision of this kind knows it, else the array of ``research.fund``, which
        the library (the evaluator's styles) keeps."""
        key = f"{item}__{self.at}"
        if self._fund is not None:  # given arrays
            if own and key in self._fund:
                return self._fund[key]
            x = self._fund.get(item, np.full(self.p.ret.shape, np.nan, dtype=self.float_dtype))
            return ops.delay(x, 1) if own and self.at == "open" else x
        if own:
            from veyra.research import fund_ontime

            return self.get(f"fund_{key}", lambda: fund_ontime.load(self.p, item, self.at))
        from veyra.research import fund

        return self.get(f"fund_{item}", lambda: fund.load(self.p, [item])[item])

    def news_count(self, max_tickers: int = 3) -> np.ndarray:
        """Articles about each stock since the last decision (``timing.news_count``)."""
        from veyra.research import timing

        key = f"timing__news{max_tickers}_{self.decides}"
        return self.get(key, lambda: timing.news_count(self.p, self.decides, max_tickers))

    def macro(self, series_id: str, lag: int = 0, backfill: bool | None = None) -> np.ndarray:
        """(T,) the latest value of a FRED series that the decision of each session knows, or the one
        ``lag`` observations before it (``veyra.macro.asof``)."""
        from veyra.research import timing

        return timing.macro(self.p.dates, self.decides, series_id, lag, backfill)

    # ---- the snapshots of 15:30 (round-2 decision 1), 15:45 and 09:25
    def snap(self, name: str) -> np.ndarray:
        """(T, N) snapshot field ``name`` on the panel's grid:

        - of 15:45 (``SNAP_1545``, from ``veyra.research.closing``) and 15:30
          (``veyra.research.snapshot.FIELDS``), for the closing auction: NaN where the stock has no
          regular bar before that time (no fallback to the close). ``q_1545`` and ``q_1530`` are the
          price over the close of the day, which they give away;
        - of 09:25 (``SNAP_0925``, from ``veyra.research.opening``), for both kinds: NaN where it did
          not trade between 04:00 and 09:25."""
        if name in SNAP_0925:
            from veyra.research import opening as source

            key, raw = "snap__0925", ""
        elif name in SNAP_1545:
            from veyra.research import closing as source

            key, raw = "snap__1545", "last_1545"
        else:
            from veyra.research import snapshot as source

            key, raw = "snap__all", "last_1530"
            if name not in source.FIELDS:
                known = (*SNAP_1545, *SNAP_0925, *source.FIELDS)
                raise KeyError(f"unknown snapshot field {name!r}; known: {known}")
        if name not in SNAP_0925:
            self._needs_close(name, "the fields of 09:25 (last_0925, r_0925 ...) or ctx.r_now")
        given = self._snapshot
        if given is None:
            make = source.arrays if key == "snap__all" else source.snapshot_arrays
            return self.get(key, lambda: make(self.p))[name]
        if name in given:
            return given[name]
        if raw in given and name in source.DERIVED:
            return self.get(f"snap__derived_{raw}", lambda: source.derive(self.p, given))[name]
        return np.full(self.p.ret.shape, np.nan)

    @property
    def last_1530(self) -> np.ndarray:
        """Last trade price before 15:30 (12:30 on early closes), as traded."""
        return self.snap("last_1530")

    @property
    def q_1530(self) -> np.ndarray:
        """``last_1530 / close`` of the same session."""
        return self.snap("q_1530")

    @property
    def r_1530(self) -> np.ndarray:
        """Total return from the close of t-1 to 15:30 of t."""
        return self.snap("r_1530")

    @property
    def logp_1530(self) -> np.ndarray:
        """Log total-return index at 15:30: ``logp_1530[t] - logp[t-k]`` is the log return
        from the close of t-k to 15:30 of t."""
        return self.snap("logp_1530")

    @property
    def r_id_1530(self) -> np.ndarray:
        """Open -> 15:30 return of session t."""
        return self.snap("r_id_1530")

    @property
    def mcap_1530(self) -> np.ndarray:
        """Market capitalisation at 15:30: ``fund("mcap") * q_1530`` (NaN without a
        snapshot)."""
        self._needs_close("mcap_1530", "ctx.mcap_now")
        return self._mcap_1530(self.on_time and self._for_an_idea())

    def _mcap_1530(self, own: bool) -> np.ndarray:
        key = "mcap_1530_on_time" if own else "mcap_1530"
        return self.get(key, lambda: self._cap_at(key, own, self.q_1530))

    _digits = None  # ``real_leak`` puts the last digits right in its cut worlds

    def _cap_at(self, key: str, own: bool, q: np.ndarray) -> np.ndarray:
        cap = self._fund_of("mcap", own) * q
        return cap if self._digits is None else self._digits(key, cap)

    @property
    def r_1545(self) -> np.ndarray:
        """Total return from the close of t-1 to 15:45 of t."""
        return self.snap("r_1545")

    @property
    def logp_1545(self) -> np.ndarray:
        """Log total-return index at 15:45 of t."""
        return self.snap("logp_1545")

    @property
    def r_id_1545(self) -> np.ndarray:
        """Open -> 15:45 return of session t."""
        return self.snap("r_id_1545")

    # ---- the last price before the decision, for both kinds
    @property
    def r_now(self) -> np.ndarray:
        """Total return from the close of t-1 to the decision of t: ``r_1545`` at the close. At
        the open ``r_0925``, and 0 for a stock that has a close at t-1 and did not trade before
        09:25: nothing is known of it, and a split or dividend of t is no gain or loss. An unchanged
        price gives 0 in both, not the 1e-8 that rounding leaves (``EVEN``)."""
        if self.at == "close" and not self.on_time:
            return self.r_1530

        def f():
            r = np.array(self.snap("r_1545" if self.at == "close" else "r_0925"), self.float_dtype)
            if self.at == "open":
                r[~np.isfinite(r) & np.isfinite(ops.delay(self.p.logp, 1))] = 0.0
            with np.errstate(invalid="ignore"):
                r[np.abs(r) < EVEN] = 0.0
            return r

        return self.get(f"snap__r_now_{self.at}", f)

    @property
    def logp_now(self) -> np.ndarray:
        """Log total-return index at the decision of t: ``logp_now[t] - logp[t-k]`` is the log
        return since the close of t-k. ``logp_1545`` at the close, ``logp_0925`` at the open
        (the index of t-1 without a trade before 09:25)."""
        if self.at == "close":
            return self.logp_1545 if self.on_time else self.logp_1530

        def f():
            x = np.asarray(self.snap("logp_0925"), dtype=np.float64)
            return np.where(np.isfinite(x), x, ops.delay(self.p.logp, 1))

        return self.get("snap__logp_now_open", f, double=True)

    @property
    def mcap_now(self) -> np.ndarray:
        """Market capitalisation at the decision of t: at the close the price of 15:45 times the
        shares known then (NaN without a trade by 15:45). At the open the one at the close of t-1,
        with the share count known at 09:25 of t, moved with the price to 09:25 where there is
        one."""
        if self.at == "close" and self.on_time:
            return self.get(
                "mcap_1545", lambda: self._cap_at("mcap_1545", True, self.snap("q_1545")))
        if self.at == "close":
            return self._mcap_1530(False)

        def f():
            from veyra.research import panel

            last = np.asarray(self.snap("last_0925"), dtype=np.float64)
            with np.errstate(divide="ignore", invalid="ignore"):
                shares = np.nan_to_num(panel.share_splits(self.p), nan=1.0)
                moved = last * shares / ops.delay(np.asarray(self.p.close, np.float64), 1)
            moved = np.where(np.isfinite(moved) & (moved > 0), moved, 1.0)
            return np.asarray(self._fund_of("mcap", True), np.float64) * moved

        return self.get("snap__mcap_now_open", f)

    # ---- universe and grouping
    @property
    def univ(self) -> np.ndarray:
        """Tradable universe: members, one line per company."""
        return self.p.primary

    @property
    def sic(self) -> np.ndarray:
        """2-digit SIC as last known at each session (-1 before the first membership)."""

        def f():
            s = np.where(self.p.sic2 >= 0, self.p.sic2.astype(np.float64), np.nan)
            return np.nan_to_num(ops.ffill(s), nan=-1).astype(np.int16)

        return self.get("sic", f)

    def group_mean(self, x: np.ndarray, key: str | None = None) -> np.ndarray:
        """Mean of x over the members of each SIC group, given to every security of the group
        (NaN for groups with fewer than 3 members that session)."""

        def f():
            sic, mem = self.sic, self.p.member
            if (c := ops._fast(x)) and x.shape == sic.shape and sic.max() < 100:
                return c.group_mean(x, mem, sic, ops.out_dtype(x))
            out = np.full(x.shape, np.nan, dtype=ops.out_dtype(x))
            for t in range(x.shape[0]):
                ok = mem[t] & np.isfinite(x[t]) & (sic[t] >= 0)
                if not ok.any():
                    continue
                g = sic[t, ok].astype(np.int64)
                s = np.bincount(g, weights=x[t, ok], minlength=100)
                c = np.bincount(g, minlength=100)
                with np.errstate(invalid="ignore", divide="ignore"):
                    mean = np.where(c >= 3, s / c, np.nan)
                gi = sic[t].astype(np.int64)
                out[t] = np.where(gi >= 0, mean[np.clip(gi, 0, None)], np.nan)
            return out

        return f() if key is None else self.get(key, f)

    # ---- returns
    @property
    def lr(self) -> np.ndarray:
        """Log total return."""
        return self.get("lr", lambda: np.log1p(self.p.ret))

    @property
    def lr_on(self) -> np.ndarray:
        return self.get("lr_on", lambda: np.log1p(self.p.r_on))

    @property
    def lr_id(self) -> np.ndarray:
        return self.get("lr_id", lambda: np.log1p(self.p.r_id))

    @property
    def lr_vwap(self) -> np.ndarray:
        return self.get("lr_vwap", lambda: np.log1p(self.p.r_vwap))

    @property
    def mkt(self) -> np.ndarray:
        """Equal-weighted member return, (T,)."""
        return self.get("mkt", lambda: market_return(self.p))

    @property
    def beta(self) -> np.ndarray:
        """252-session beta on the equal-weighted market."""
        return self.get("beta", lambda: ops.ts_beta(self.p.ret, self.mkt, 252, 120))

    @property
    def ind_lr(self) -> np.ndarray:
        """Industry (2-digit SIC) mean log return."""
        return self.group_mean(self.lr, "ind_lr")

    @property
    def rel_lr(self) -> np.ndarray:
        """Log return relative to the industry mean."""
        return self.get("rel_lr", lambda: self.lr - self.ind_lr)

    @property
    def vol63(self) -> np.ndarray:
        return self.get("vol63", lambda: ops.ts_std(self.lr, 63))

    def dv_mean(self, w: int) -> np.ndarray:
        return self.get(f"dv{w}", lambda: ops.ts_mean(self.p.dv, w))

    def liq_rank(self, w: int = 63) -> np.ndarray:
        """Cross-sectional rank (``rank``) of the w-session mean dollar volume."""
        return self.get(f"liq_rank{w}", lambda: self.rank(self.dv_mean(w)))

    def rank(self, x: np.ndarray) -> np.ndarray:
        """Cross-sectional rank in [-0.5, 0.5] over today's universe."""
        return ops.cs_rank(x, self.univ)
