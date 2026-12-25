"""Alpha registry and the shared context alphas are computed from.

An alpha is a function ``fn(p, ctx) -> (T, N) array``: a raw score per session and security,
where row t may use panel rows up to and including t only (decided at the close of t). Larger
means "buy". The evaluator (``veyra.research.evaluate``) restricts it to the universe, ranks
and neutralises it, so alphas need not do that themselves.

``Ctx`` caches quantities many alphas share (market return, industries, betas, residual
returns), each computed from data up to row t only.

Precision (decision 12): on a float32 panel (the default) the context keeps its (T, N) panels
in float32 (``Ctx.get``), and the ``ops`` helpers keep float32 inputs in float32. Alphas
work in float32 and take float64 locally where precision matters (long cumulative sums);
an alpha that upcasts to float64 still works, with more memory.
"""

from __future__ import annotations

import functools
import gc
import hashlib
import mmap
import re
import sys
from collections import OrderedDict
from collections.abc import Callable
from dataclasses import dataclass, field

import numpy as np

from veyra.research import ops
from veyra.research.panel import Panel, market_return

_PRICE_TAGS: dict[int, tuple[np.ndarray, str]] = {}


def price_tag(p: Panel) -> str:
    """Short hash of the panel's closes and returns. A disk cache built from prices must
    put it in its key: a panel with the same dates and ids but other prices (the 15:30 panel
    of ``exec1530``) must not read the close panel's files."""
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


REGISTRY: dict[str, Alpha] = {}
SCALES = ("rank", "vol")
TRANSFORMS = ("rank", "z")


def alpha(
    name: str, family: str, idea: str, description: str, neutral: str | None = None,
    horizon: str = "", scale: str = "rank", transform: str = "rank",
    style_thesis: bool = False, gated: bool = False,
):  # fmt: skip
    """Register ``fn`` as an alpha. ``neutral`` is the headline neutralisation: by default
    ``"industry+style"``, or for a ``style_thesis`` the same without the styles
    (``"industry"``; a styled ``neutral`` given with ``style_thesis`` is stripped to its
    base), so that everything reading ``Alpha.neutral`` uses the version the alpha is
    judged on. ``gated``: see ``Alpha.gated``."""
    if scale not in SCALES:
        raise ValueError(f"unknown scale {scale!r}")
    if transform not in TRANSFORMS:
        raise ValueError(f"unknown transform {transform!r}")
    if neutral is None:
        neutral = "industry+style"
    if style_thesis:
        neutral = neutral.partition("+")[0]

    def deco(fn):
        if name in REGISTRY:
            raise ValueError(f"alpha {name} registered twice")
        REGISTRY[name] = Alpha(
            name, family, idea, description, fn, neutral, horizon, scale, transform,
            style_thesis, gated,
        )  # fmt: skip
        return fn

    return deco


# Alphas whose P&L is mostly the momentum style factor (correlation 0.6-0.9 with it, R² 0.7-0.9
# in 2012-2019; see reports/alpha_library.md). They stay registered and evaluated, but only
# the representative enters combinations, so momentum is not counted eight times. The
# representative was chosen on in-sample results (best net Sharpe), itself a selection.
REDUNDANT_OF: dict[str, str] = {
    n: "mom_id_12m"
    for n in ("mom_12_1", "mom_resid", "frog", "hi52", "trade_size", "abn_volume",
              "amihud_chg", "mom_on_12m")
}  # fmt: skip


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
    weights from (style exposures for neutralisation, volatility for ``scale="vol"``, the
    combiner's risk model): a weight for session t is decided at 15:30 of t (decision 1), so it
    may only use them through t-1. 0 on a panel whose row t is already the 15:30 state
    (``exec1530.Ctx1530``)."""

    style_lag: int = 1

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
        # 15:30 snapshot arrays given directly (tests): raw fields, derived ones optional;
        # None reads veyra.research.snapshot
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
        r"^(sic|lr|lr_on|lr_id|lr_vwap|mkt|beta|ind_lr|rel_lr|vol63|dv\d+|mcap_1530|snap__\w+"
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
    def fund(self, item: str) -> np.ndarray:
        """Point-in-time fundamental ``item`` (``veyra.research.fund.ITEMS``), NaN unknown."""
        from veyra.research import fund

        if self._fund is not None:
            return self._fund.get(item, np.full(self.p.ret.shape, np.nan, dtype=self.float_dtype))
        return self.get(f"fund_{item}", lambda: fund.load(self.p, [item])[item])

    # ---- the 15:30 snapshot (round-2 decision 1)
    def snap(self, name: str) -> np.ndarray:
        """(T, N) 15:30 snapshot field ``name`` (``veyra.research.snapshot.FIELDS``) on the
        panel's grid: NaN where the stock has no regular bar before the cutoff (no fallback
        to the close)."""
        from veyra.research import snapshot

        if name not in snapshot.FIELDS:
            raise KeyError(f"unknown snapshot field {name!r}; known: {snapshot.FIELDS}")
        if self._snapshot is not None:
            if name in self._snapshot:
                return self._snapshot[name]
            if name in snapshot.DERIVED:
                return self.get("snap__derived", lambda: snapshot.derive(self.p, self._snapshot))[
                    name
                ]
            return np.full(self.p.ret.shape, np.nan)
        return self.get("snap__all", lambda: snapshot.arrays(self.p))[name]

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
        return self.get("mcap_1530", lambda: self.fund("mcap") * self.q_1530)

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
