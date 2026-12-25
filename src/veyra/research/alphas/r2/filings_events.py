"""Round-2 alphas from the filings-and-events catalogue (docs/alpha_research/ideas/filings_events.md).

One section per thesis; each keeps its own helpers and ``ctx.get`` keys (prefix ``r2fl<id>_``).
"""

from __future__ import annotations

import datetime as _dt

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.base import alpha
from veyra.research.panel import DEV_END

FAMILY = "FL"
_EVENTS = config.DATA_DIR / "clean" / "sec" / "events.parquet"
# last date read: the panel's end (``panel.DEV_END``): 2023-12-31 while the holdout is sealed
# (decision 9: never 2024+), the holdout end when it is open (its own data root)
_LAST = DEV_END


def _panel_key(p) -> tuple:
    from veyra.research.alphas.base import price_tag

    return (p.T, p.N, str(p.dates[0]), str(p.dates[-1]), p.ids[0], p.ids[-1], price_tag(p))


def _rows(p, dates) -> np.ndarray:
    """Panel row of the first session on or after each date (T when after the panel)."""
    d = np.asarray(dates).astype("datetime64[D]")
    return np.searchsorted(p.dates.astype("datetime64[D]"), d, side="left")


def _cols(p, sids) -> np.ndarray:
    pos = {s: i for i, s in enumerate(p.ids)}
    return np.array([pos.get(s, -1) for s in sids], dtype=np.int64)


def _lagsum(x: np.ndarray, lo: int, hi: int) -> np.ndarray:
    """Row t: sum of ``x`` over rows t-hi .. t-lo (inclusive; rows before 0 count 0), float32.
    Reads only rows at or before t - lo."""
    c = np.cumsum(x, axis=0, dtype=np.float64)
    T = x.shape[0]
    out = np.zeros_like(c)
    # sum_{j=lo..hi} x[t-j] = c[t-lo] - c[t-hi-1]
    if lo < T:
        out[lo:] = c[: T - lo]
    if hi + 1 < T:
        out[hi + 1 :] -= c[: T - hi - 1]
    out[np.abs(out) < 1e-9] = 0.0
    return out.astype(np.float32)


def _first_in(e: np.ndarray, k: int = 5) -> np.ndarray:
    """Event days of ``e`` (> 0) with no event in the ``k`` sessions before (catalogue dedup:
    the same event type by the same firm within 5 sessions counts once, the first)."""
    on = (e > 0).astype(np.float32)
    return (on > 0) & (_lagsum(on, 1, k) == 0)


def _ewsum_cut(x: np.ndarray, hl: float, cut: int) -> np.ndarray:
    """Row t: sum_{j=0}^{cut-1} x[t-j] * 0.5^(j/hl), float32 (a decay kernel truncated after
    ``cut`` rows; reads rows t-cut+1 .. t only)."""
    a = 0.5 ** (1.0 / hl)
    acut = a**cut
    xx = np.nan_to_num(x).astype(np.float64)
    out = np.empty(x.shape, dtype=np.float32)
    s = np.zeros(x.shape[1])
    for t in range(x.shape[0]):
        s = a * s + xx[t]
        if t >= cut:
            s -= acut * xx[t - cut]
        s[np.abs(s) < 1e-9] = 0.0
        out[t] = s
    return out


# =========================================================================== FL18
# FL18 ``accountability_cluster``: an officer change (non-AM 8-K item 5.02) within weeks of
# an accounting warning (A-events: 4.02 non-reliance, NT 10-K/10-Q late filing, 10-Q/A,
# 4.01 auditor change). Report: docs/alpha_research/reports/filings_events/FL18.md.
#
# Timing (decision 1): every input is an event row dated at its ``known`` session (public
# by 15:30); row t of a score reads only event rows <= t. A cluster forms on the session the
# later of the two events of a pair is known (t0), and is held from t0 (traded at the
# close of t0). The annual-meeting (AM) filter is backward-only: a 5.02 is AM when the firm
# has a 5.07 known in the 5 sessions up to it (the catalogue's +-5 window would read up to 5
# sessions ahead; ``__am5`` waits those 5 sessions instead).
#
# Look-back (decision 12): decay kernels are cut at min(4 half-lives, 504) sessions; a
# cluster at t0 reads A types over the 126 sessions to t0 and pairs within W <= 63 sessions,
# each with 5-session dedup and AM windows: at most 504 + 126 + 5 + 5 < 1,008 sessions.

_FL18 = "r2_fl18_accountability_cluster"
_A_TYPES = ("402", "late", "qa", "401", "ka")  # ka (10-K/A) only in the __kq variant
A4 = ("402", "late", "qa", "401")
_FL18_DATA: dict[tuple, dict[str, np.ndarray]] = {}


def _fl18_load(p) -> dict[str, np.ndarray]:
    """Event-day panels (T, N) float32 from ``events.parquet``: the number of distinct
    filings (``accn``) of each kind known on each session. Kinds: 402 (8-K item 4.02),
    late (NT 10-K / NT 10-Q / NT 20-F), qa (10-Q/A), ka (10-K/A), 401 (8-K item 4.01),
    502 (8-K item 5.02), 502pr (a 5.02 whose 8-K also carries item 7.01 or 8.01: a press
    release), 507 (8-K item 5.07); 8-K/A and NT amendments are left out."""
    key = _panel_key(p)
    if key in _FL18_DATA:
        return _FL18_DATA[key]
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    ev = (
        pl.scan_parquet(_EVENTS)
        .filter(
            pl.col("event_type").is_in(
                [
                    "8k_4.02",
                    "8k_4.01",
                    "8k_5.02",
                    "8k_5.07",
                    "8k_7.01",
                    "8k_8.01",
                    "late_filing",
                    "periodic_amendment",
                ]  # fmt: skip
            )
            & (pl.col("known") <= end)
        )
        .select("security_id", "event_type", "form", "amendment", "accn", "known")
        .collect()
    )
    kind = (
        pl.when(pl.col("event_type") == "8k_4.02").then(pl.lit("402"))
        .when(pl.col("event_type") == "8k_4.01").then(pl.lit("401"))
        .when(pl.col("event_type") == "8k_5.02").then(pl.lit("502"))
        .when(pl.col("event_type") == "8k_5.07").then(pl.lit("507"))
        .when(pl.col("form").is_in(["NT 10-K", "NT 10-Q", "NT 20-F"])).then(pl.lit("late"))
        .when(pl.col("form") == "10-Q/A").then(pl.lit("qa"))
        .when(pl.col("form") == "10-K/A").then(pl.lit("ka"))
        .otherwise(pl.lit(None))
    )  # fmt: skip
    pr = ev.filter(pl.col("event_type").is_in(["8k_7.01", "8k_8.01"]))["accn"].unique()
    ev = (
        ev.with_columns(kind.alias("kind"))
        .filter(pl.col("kind").is_not_null() & ~pl.col("amendment").fill_null(False))
        .unique(["security_id", "accn", "kind"])
    )
    ev = pl.concat([
        ev,
        ev.filter((pl.col("kind") == "502") & pl.col("accn").is_in(pr.implode()))
        .with_columns(pl.lit("502pr").alias("kind")),
    ])  # fmt: skip
    out = {}
    for k in (*_A_TYPES, "502", "502pr", "507"):
        d = ev.filter(pl.col("kind") == k)
        r = _rows(p, d["known"].to_numpy())
        c = _cols(p, d["security_id"].to_list())
        ok = (r < p.T) & (c >= 0)
        a = np.zeros((p.T, p.N), dtype=np.float32)
        np.add.at(a, (r[ok], c[ok]), np.float32(1.0))
        out[k] = a
    _FL18_DATA[key] = out
    return out


def _fl18_raw(p, c, k: str) -> np.ndarray:
    return c.get(f"r2fl18_{k}", lambda: _fl18_load(p)[k])


def _fl18_a(p, c, k: str) -> np.ndarray:
    """A-event days of kind ``k`` (bool), deduplicated within 5 sessions."""
    return c.get(f"r2fl18_a_{k}", lambda: _first_in(_fl18_raw(p, c, k)))


def _fl18_b(p, c, am5: bool = False, bkind: str = "502") -> np.ndarray:
    """Non-AM 5.02 filings (count per day, float32), deduplicated within 5 sessions.
    Default: AM = a 5.07 known in the 5 sessions up to the 5.02 (same day included).
    ``am5``: the catalogue's +-5 window, so the 5.02 is used only 5 sessions after its
    known day (once the forward half of the window has passed). ``bkind`` "502pr": only
    5.02 filings with a press-release item (7.01 or 8.01)."""

    def f():
        e = _fl18_raw(p, c, bkind)
        m = (_fl18_raw(p, c, "507") > 0).astype(np.float32)
        if am5:
            e = ops.delay(e, 5)
            e = np.nan_to_num(e)
            am = _lagsum(m, 0, 10) > 0  # 5.07 within [k-5, k+5] of the original day k = t-5
        else:
            am = _lagsum(m, 0, 5) > 0
        e = np.where(am, 0.0, e).astype(np.float32)
        return np.where(_first_in(e), e, 0.0).astype(np.float32)

    return c.get(f"r2fl18_b_{int(am5)}{'' if bkind == '502' else '_' + bkind}", f)


def _fl18_events(p, c, kinds=A4, w: int = 63, order: str = "any", weight: str = "types",
                 am5: bool = False, need_b: bool = True, bkind: str = "502",
                 xs: bool = False) -> np.ndarray:  # fmt: skip
    """Cluster-formation panel (T, N) float32: the weight of a cluster formed on row t, 0
    elsewhere. A pair = an A event (kind in ``kinds``) and a non-AM 5.02 known within ``w``
    sessions of each other; it forms on the later of the two. ``order``: "any", "b_first"
    (the 5.02 strictly before the A event: forms on the A day) or "a_first" (the A event
    on or before the 5.02: forms on the 5.02 day). ``weight``: "types" (distinct A kinds with
    an event in the 126 sessions to t0), "one", or "multi" (types x the number of 5.02
    filings in the ``w`` sessions to t0). ``need_b`` False: every A event is a "cluster"
    (the A-alone control); "a_nob" with ``need_b`` False: only A events with no non-AM 5.02
    in the ``w`` sessions before (later 5.02s ignored). ``bkind``: see ``_fl18_b``. ``xs``:
    a pair counts only when the firm's 5.02 count in the ``w`` sessions to t0 exceeds its
    habit by at least 1 (habit = its count over the 504 sessions before that window,
    scaled to w + 1 sessions). Formations within 5 sessions of an earlier one count once."""
    key = f"r2fl18_ev_{'-'.join(kinds)}_{w}_{order}_{weight}_{int(am5)}_{int(need_b)}"
    if bkind != "502" or xs:
        key += f"_{bkind}_{int(xs)}"

    def f():
        a_days = np.zeros((p.T, p.N), dtype=np.float32)
        types = np.zeros((p.T, p.N), dtype=np.float32)
        for k in kinds:
            ak = _fl18_a(p, c, k).astype(np.float32)
            a_days += ak
            types += (_lagsum(ak, 0, 125) > 0).astype(np.float32)
        a_on = a_days > 0
        if need_b:
            b = _fl18_b(p, c, am5, bkind)
            b_on = b > 0
            a_recent = _lagsum(a_on.astype(np.float32), 0, w) > 0
            if order == "any":
                form = (a_on & (_lagsum(b, 0, w) > 0)) | (b_on & a_recent)
            elif order == "b_first":
                form = a_on & (_lagsum(b, 1, w) > 0)
            elif order == "a_first":
                form = b_on & a_recent
            else:
                raise ValueError(order)
            if xs:
                n = _lagsum(b, 0, w)
                base = _lagsum(b, w + 1, w + 504) * np.float32((w + 1) / 504)
                form = form & (n - base >= 1)
        elif order == "a_nob":
            form = a_on & (_lagsum(_fl18_b(p, c, am5, bkind), 1, w) == 0)
        else:
            form = a_on
        form = form & (_lagsum(form.astype(np.float32), 1, 5) == 0)
        if weight == "types":
            wt = types
        elif weight == "one":
            wt = np.ones_like(types)
        elif weight == "multi":
            wt = types * _lagsum(_fl18_b(p, c, am5), 0, w)
        else:
            raise ValueError(weight)
        return np.where(form, wt, 0.0).astype(np.float32)

    return c.get(key, f)


def _fl18_decay(p, c, hl: float = 63, **kw) -> np.ndarray:
    """Minus the sum of cluster weights x 0.5^((t - t0)/hl), kernel cut at
    min(4 hl, 504) sessions."""
    x = _fl18_events(p, c, **kw)
    return -_ewsum_cut(x, hl, int(min(4 * hl, 504)))


_D18 = (
    "FL18 accountability cluster: minus the decayed sum of clusters, each an officer change "
    "(non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT "
    "10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated "
    "at the later one and weighted by the number of distinct warning kinds in the 126 "
    "sessions to it"
)


def _a18(suffix: str, desc: str, **kw):
    return alpha(f"{_FL18}{suffix}", FAMILY, "FL18", desc, horizon="3-12m", **kw)


@_a18("", _D18 + "; half-life 63 sessions, cut at 252")
def fl18_main(p, c):
    return _fl18_decay(p, c, 63)


@_a18("__hl42", _D18 + "; half-life 42 sessions, cut at 168")
def fl18_hl42(p, c):
    return _fl18_decay(p, c, 42)


@_a18("__hl126", _D18 + "; half-life 126 sessions, cut at 504")
def fl18_hl126(p, c):
    return _fl18_decay(p, c, 126)


@_a18("__narrow", _D18 + "; warnings narrowed to 4.02 and NT filings; half-life 63 sessions, "
      "cut at 252")  # fmt: skip
def fl18_narrow(p, c):
    return _fl18_decay(p, c, 63, kinds=("402", "late"))


@_a18("__b_first", _D18 + "; only pairs where the 5.02 came strictly before the warning "
      "(formed on the warning day); half-life 63 sessions, cut at 252")  # fmt: skip
def fl18_b_first(p, c):
    return _fl18_decay(p, c, 63, order="b_first")


@_a18("__a_first", _D18 + "; only pairs where the warning came on or before the 5.02 "
      "(formed on the 5.02 day: the accountability order); half-life 63 sessions, cut at "
      "252")  # fmt: skip
def fl18_a_first(p, c):
    return _fl18_decay(p, c, 63, order="a_first")


@_a18("__a_only", "FL18 control: minus the decayed sum of accounting warnings alone (4.02, "
      "NT 10-K/10-Q, 10-Q/A, 4.01), no 5.02 needed, weighted by distinct warning kinds in the "
      "126 sessions to each; half-life 63 sessions, cut at 252")  # fmt: skip
def fl18_a_only(p, c):
    return _fl18_decay(p, c, 63, need_b=False)


@_a18("__w21", _D18.replace("within 63 sessions", "within 21 sessions") + "; half-life 63 "
      "sessions, cut at 252 (a tighter pairing: fewer chance coincidences)")  # fmt: skip
def fl18_w21(p, c):
    return _fl18_decay(p, c, 63, w=21)


@_a18("__kq", _D18 + "; warnings also include 10-K/A; half-life 63 sessions, cut at 252")
def fl18_kq(p, c):
    return _fl18_decay(p, c, 63, kinds=(*A4, "ka"))


@_a18("__am5", _D18 + "; the catalogue's +-5-session annual-meeting window, so each 5.02 is "
      "used 5 sessions after it is known; half-life 63 sessions, cut at 252")  # fmt: skip
def fl18_am5(p, c):
    return _fl18_decay(p, c, 63, am5=True)


@_a18("__multi", _D18 + ", times the number of 5.02 filings in the 63 sessions to it; "
      "half-life 63 sessions, cut at 252")  # fmt: skip
def fl18_multi(p, c):
    return _fl18_decay(p, c, 63, weight="multi")


@_a18("__box", _D18 + "; held flat for 126 sessions (a box instead of a decay)")
def fl18_box(p, c):
    return -_lagsum(_fl18_events(p, c), 0, 125)


@_a18("__skip5", _D18 + "; half-life 63 sessions, cut at 252, entered 5 sessions after the "
      "cluster forms (is it all in the first days?)")  # fmt: skip
def fl18_skip5(p, c):
    return np.nan_to_num(ops.delay(_fl18_decay(p, c, 63), 5)).astype(np.float32)


@_a18("__z", _D18 + "; half-life 63 sessions, cut at 252; z-transformed, so the decay and "
      "the weights size the shorts", transform="z")  # fmt: skip
def fl18_z(p, c):
    return _fl18_decay(p, c, 63)


def _fl18_live_a(p, c) -> np.ndarray:
    """Names with an accounting warning in the last 252 sessions (the A-alone control's
    kernel window)."""
    return c.get("r2fl18_live_a", lambda: _fl18_decay(p, c, 63, need_b=False) < 0)


@_a18("__incr", _D18 + "; only among names with a warning in the last 252 sessions (names "
      "outside at 0): does the 5.02 add to the warning alone?", gated=True)  # fmt: skip
def fl18_incr(p, c):
    return ops.gate(_fl18_decay(p, c, 63), _fl18_live_a(p, c))


@_a18("__small", _D18 + "; half-life 63 sessions, cut at 252; the less liquid half only (63-"
      "session dollar-volume rank through t-1; names outside at 0)", gated=True)  # fmt: skip
def fl18_small(p, c):
    return ops.gate(_fl18_decay(p, c, 63), ops.delay(c.liq_rank(63), 1) < 0)


# ---- FL18, second batch (after the first: the warning alone does as well as the cluster,
# the 5.02-before-warning order beats the catalogue's order, the edge sits in the first
# ~126-168 sessions)


@_a18("__b_first_hl42", _D18 + "; only pairs where the 5.02 came strictly before the warning; "
      "half-life 42 sessions, cut at 168")  # fmt: skip
def fl18_b_first_hl42(p, c):
    return _fl18_decay(p, c, 42, order="b_first")


@_a18("__b_first_box", _D18 + "; only pairs where the 5.02 came strictly before the warning; "
      "held flat for 126 sessions")  # fmt: skip
def fl18_b_first_box(p, c):
    return -_lagsum(_fl18_events(p, c, order="b_first"), 0, 125)


@_a18("__box63", _D18 + "; held flat for 63 sessions")
def fl18_box63(p, c):
    return -_lagsum(_fl18_events(p, c), 0, 62)


@_a18("__box252", _D18 + "; held flat for 252 sessions")
def fl18_box252(p, c):
    return -_lagsum(_fl18_events(p, c), 0, 251)


@_a18("__pr", _D18 + "; only 5.02 filings with a press-release item (7.01 or 8.01), more "
      "often a senior departure than a pay arrangement; held flat for 126 sessions")  # fmt: skip
def fl18_pr(p, c):
    return -_lagsum(_fl18_events(p, c, bkind="502pr"), 0, 125)


@_a18("__xs", _D18 + "; only when the firm's 5.02 count in the 63 sessions to t0 beats its own "
      "habit (the 504 sessions before, scaled) by at least 1; held flat for 126 sessions")  # fmt: skip
def fl18_xs(p, c):
    return -_lagsum(_fl18_events(p, c, xs=True), 0, 125)


@_a18("__a_only_box", "FL18 control: minus the accounting warnings alone (4.02, NT 10-K/10-Q, "
      "10-Q/A, 4.01), weighted by distinct warning kinds in the 126 sessions to each, held "
      "flat for 126 sessions")  # fmt: skip
def fl18_a_only_box(p, c):
    return -_lagsum(_fl18_events(p, c, need_b=False), 0, 125)


@_a18("__a_nob_box", "FL18 complement: minus the accounting warnings with no non-annual-meeting "
      "5.02 in the 63 sessions before them, weighted by distinct warning kinds in the 126 "
      "sessions to each, held flat for 126 sessions")  # fmt: skip
def fl18_a_nob_box(p, c):
    return -_lagsum(_fl18_events(p, c, need_b=False, order="a_nob"), 0, 125)


@_a18("__stack", "FL18 stacked: the warnings alone plus the clusters (a warning paired with "
      "a 5.02 within 63 sessions counts twice), each weighted by distinct warning kinds in "
      "the 126 sessions to it, held flat for 126 sessions; z-transformed so the extra weight "
      "sizes the shorts", transform="z")  # fmt: skip
def fl18_stack(p, c):
    return -(_lagsum(_fl18_events(p, c, need_b=False), 0, 125)
             + _lagsum(_fl18_events(p, c), 0, 125))  # fmt: skip


# ---- FL18, third batch: the two readings that worked (5.02 before the warning; a 5.02 burst
# above the firm's habit), their combination, and plateau checks around them

_DB = _D18 + "; only pairs where the 5.02 came strictly before the warning"


@_a18("__b_first_hl21", _DB + "; half-life 21 sessions, cut at 84")
def fl18_b_first_hl21(p, c):
    return _fl18_decay(p, c, 21, order="b_first")


@_a18("__b_first_box63", _DB + "; held flat for 63 sessions")
def fl18_b_first_box63(p, c):
    return -_lagsum(_fl18_events(p, c, order="b_first"), 0, 62)


@_a18("__b_first_w21", _DB.replace("within 63 sessions", "within 21 sessions")
      + "; half-life 42 sessions, cut at 168")  # fmt: skip
def fl18_b_first_w21(p, c):
    return _fl18_decay(p, c, 42, order="b_first", w=21)


@_a18("__b_first_w126", _DB.replace("within 63 sessions", "within 126 sessions")
      + "; half-life 42 sessions, cut at 168")  # fmt: skip
def fl18_b_first_w126(p, c):
    return _fl18_decay(p, c, 42, order="b_first", w=126)


@_a18("__b_first_narrow", _DB + "; warnings narrowed to 4.02 and NT filings; half-life 42 "
      "sessions, cut at 168")  # fmt: skip
def fl18_b_first_narrow(p, c):
    return _fl18_decay(p, c, 42, order="b_first", kinds=("402", "late"))


@_a18("__b_first_small", _DB + "; half-life 42 sessions, cut at 168; the less liquid half "
      "only (63-session dollar-volume rank through t-1; names outside at 0)", gated=True)  # fmt: skip
def fl18_b_first_small(p, c):
    return ops.gate(_fl18_decay(p, c, 42, order="b_first"), ops.delay(c.liq_rank(63), 1) < 0)


@_a18("__b_first_z", _DB + "; half-life 42 sessions, cut at 168; z-transformed",
      transform="z")  # fmt: skip
def fl18_b_first_z(p, c):
    return _fl18_decay(p, c, 42, order="b_first")


@_a18("__xs_hl42", _D18 + "; only when the firm's 5.02 count in the 63 sessions to t0 beats "
      "its own habit (the 504 sessions before, scaled) by at least 1; half-life 42 sessions, "
      "cut at 168")  # fmt: skip
def fl18_xs_hl42(p, c):
    return _fl18_decay(p, c, 42, xs=True)


@_a18("__xs_b_first", _DB + ", and only when the firm's 5.02 count in the 63 sessions to t0 "
      "beats its own habit (the 504 sessions before, scaled) by at least 1; half-life 42 "
      "sessions, cut at 168")  # fmt: skip
def fl18_xs_b_first(p, c):
    return _fl18_decay(p, c, 42, order="b_first", xs=True)


# =========================================================================== FL28
# FL28 ``rare_item_reaction_drift``: follow the reaction to an 8-K whose items are unusual for
# the firm (real news, under-reacted); fade or ignore the reaction to routine items.
# Report: docs/alpha_research/reports/filings_events/FL28.md.
#
# Data: the SEC filing index (``filings.parquet``, per CIK; original 8-Ks only, 8-K/A left
# out), CIK -> security through ``veyra.sec.insider.with_security``, read only up to
# min(panel end, ``_LAST``). The one table-built input is the ``ctx.get`` key ``r2fl28_bits``
# (float64, (T, N)): per security and ``known`` row, the union of the item sets of its 8-Ks
# known that session, as a bit mask (bit 0 any 8-K, bit 1 accepted after that day's 15:30
# cut-off of the previous day, i.e. known the next session; items from bit 2, ``_FL28_ITEMS``).
# Two 8-Ks of a firm known on the same session are one event; a firm's habit counts sessions
# with the item (4% of filing sessions carry two or more 8-Ks).
#
# Construction (catalogue; e = a security-session with an 8-K, t0 = its row):
# - EA: a 2.02 on rows t0-1 .. t0+1 (known by t0+1); events are non-EA, members on t0, with
#   items other than 9.01, and a firm history: an 8-K on rows t0-756 .. t0-504.
# - rate_k = (sessions with item k on rows t0-756 .. t0-1 + the universe's count of k per
#   firm-year over the same rows) / 4, a year; s_k = -ln(rate_k / 252); s(e) = max over e's
#   items (not 9.01).
# - u(e): the share of the pool's s below s(e) (ties half); pool = events of primary lines on
#   rows t0-231 .. t0-1 (231, not the catalogue's 252, keeps the look-back inside 1,008).
# - z0 = clip(ar[t0] / sigma, -3, 3): ar = return minus the equal-weighted mean of members of
#   its 2-digit SIC (3+ names, else all members), suspect bars dropped; sigma = std of ar over
#   rows t0-63 .. t0-1. Known after the close of t0: used from t0+1.
# - score(t) = sum over events with t0 in t-H .. t-1 of (u - 0.5) x z0 (box(e, 1, H+1)).
#   Names with no live event 0; a session with no live event anywhere NaN for every name.
# Look-back (decision 12): at most H (<= 21) + 231 (pool) + 756 (habit) = 1,008 sessions.

_FL28 = "r2_fl28_rare_item_reaction_drift"
_FL28_ITEMS = (
    "1.01", "1.02", "1.03", "1.04", "2.01", "2.02", "2.03", "2.04", "2.05", "2.06", "3.01",
    "3.02", "3.03", "4.01", "4.02", "5.01", "5.02", "5.03", "5.04", "5.05", "5.06", "5.07",
    "5.08", "6.01", "6.02", "6.03", "6.04", "6.05", "7.01", "8.01", "9.01",
)  # fmt: skip
_B_ANY, _B_LATE = 0, 1
_BIT = {k: i + 2 for i, k in enumerate(_FL28_ITEMS)}
_FL28_C, _FL28_P, _FL28_HIST = 756, 231, 504
_FL28_DATA: dict[tuple, np.ndarray] = {}


def _fl28_load(p) -> np.ndarray:
    """(T, N) float64 bit mask of the 8-K item sets known on each row (see the header)."""
    key = _panel_key(p)
    if key in _FL28_DATA:
        return _FL28_DATA[key]
    from veyra.sec import filings as sec_filings
    from veyra.sec.events import known_expr
    from veyra.sec.insider import with_security

    d0 = p.dates[0].astype("datetime64[D]").item() - _dt.timedelta(days=10)
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    f = (
        sec_filings.load(per_cik=True, columns=["cik", "accn", "filed", "accepted", "form", "items"])
        .filter((pl.col("form") == "8-K") & (pl.col("filed") <= end) & (pl.col("filed") >= d0))
        .with_columns(known_expr().alias("known"))
        .filter(pl.col("known") <= end)
        .rename({"cik": "issuer_cik"})
    )  # fmt: skip
    f = with_security(f).unique(["security_id", "accn"])
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York").dt.date()
    late = pl.col("accepted").is_not_null() & (pl.col("known") > ny)
    bit = pl.col("items").replace_strict(_BIT, default=None, return_dtype=pl.Int64)
    rows = pl.concat([
        f.select("security_id", "known", pl.lit(_B_ANY, pl.Int64).alias("b")),
        f.filter(late).select("security_id", "known", pl.lit(_B_LATE, pl.Int64).alias("b")),
        f.select("security_id", "known", pl.col("items").fill_null("").str.split(","))
        .explode("items").with_columns(pl.col("items").str.strip_chars())
        .select("security_id", "known", bit.alias("b")).drop_nulls("b"),
    ]).unique()  # fmt: skip
    g = rows.group_by("security_id", "known").agg(
        pl.lit(2, pl.Int64).pow(pl.col("b")).sum().alias("m")
    )
    r = _rows(p, g["known"].to_numpy())
    c = _cols(p, g["security_id"].to_list())
    ok = (r < p.T) & (c >= 0)
    out = np.zeros((p.T, p.N), dtype=np.float64)
    np.add.at(out, (r[ok], c[ok]), g["m"].to_numpy().astype(np.float64)[ok])
    _FL28_DATA[key] = out
    return out


def _fl28_bits(p, c) -> np.ndarray:
    return c.get("r2fl28_bits", lambda: _fl28_load(p), double=True)


def _fl28_cells(p, c) -> dict[str, np.ndarray]:
    """Every security-row with an 8-K: ``r``, ``col``, ``m`` (int64 bit mask), sorted by row."""

    def f():
        b = np.nan_to_num(np.asarray(_fl28_bits(p, c), dtype=np.float64))
        m = np.clip(np.round(b), 0, 2**53).astype(np.int64)
        r, col = np.nonzero(m > 0)
        return {"r": r.astype(np.int64), "col": col.astype(np.int64), "m": m[r, col]}

    return c.get("r2fl28_cells", f)


def _fl28_count(r, col, rq, cq, lo: int, hi: int, T: int) -> np.ndarray:
    """For each query (rq, cq): the number of cells (r, col) with col == cq and r in
    rq-hi .. rq-lo (rows clipped at 0)."""
    keys = np.sort(col * (T + 1) + r)
    base = cq * (T + 1)
    a = base + np.maximum(rq - hi, 0)
    b = base + np.maximum(rq - lo + 1, 0)
    return (np.searchsorted(keys, b, side="left") - np.searchsorted(keys, a, side="left")).astype(
        np.float64)  # fmt: skip


def _fl28_ar(p, c) -> np.ndarray:
    """Industry-adjusted simple return of row t (members' equal-weighted 2-digit SIC mean, 3+
    names, else all members; suspect bars dropped). Full-day: an event-row quantity."""

    def f():
        x = np.where(p.suspect, np.nan, p.ret).astype(np.float64)
        return _fl28_demean(c, x)

    return c.get("r2fl28_ar", f)


def _fl28_demean(c, x: np.ndarray) -> np.ndarray:
    sic, mem = c.sic, c.p.member
    out = np.full(x.shape, np.nan, dtype=np.float32)
    for t in range(x.shape[0]):
        ok = mem[t] & np.isfinite(x[t])
        if ok.sum() < 2:
            continue
        xt = np.asarray(x[t], dtype=np.float64)
        g = np.clip(sic[t].astype(np.int64), 0, None)
        okg = ok & (sic[t] >= 0)
        s = np.bincount(g[okg], weights=xt[okg], minlength=100)
        n = np.bincount(g[okg], minlength=100)
        allm = xt[ok].mean()
        with np.errstate(invalid="ignore", divide="ignore"):
            gm = np.where(n >= 3, s / np.maximum(n, 1), allm)
        mu = np.where(sic[t] >= 0, gm[g], allm)
        out[t] = (xt - mu).astype(np.float32)
    return out


def _fl28_sig(p, c) -> np.ndarray:
    """Row t: std of ``ar`` over rows t-63 .. t-1 (40+ values)."""
    return c.get("r2fl28_sig", lambda: ops.delay(ops.ts_std(_fl28_ar(p, c), 63, 40), 1))


def _fl28_z0(p, c) -> np.ndarray:
    """z0 at row t: clip(ar[t] / sigma[t], -3, 3) (full-day: usable from t+1)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(_fl28_ar(p, c) / _fl28_sig(p, c), -3, 3).astype(np.float32)

    return c.get("r2fl28_z0", f)


def _fl28_z1530(p, c) -> np.ndarray:
    """clip(industry-adjusted close(t-1) -> 15:30 return of t / sigma[t], -3, 3): usable at t."""

    def f():
        a = _fl28_demean(c, c.r_1530)
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(a / _fl28_sig(p, c), -3, 3).astype(np.float32)

    return c.get("r2fl28_z1530", f)


def _fl28_ev(p, c) -> dict[str, np.ndarray]:
    """Event-level table (one row per security-row with an 8-K, sorted by row): ``r``, ``col``,
    ``ok`` (non-EA on t0-1 .. t0+1, member on t0, an item other than 9.01, a firm history),
    ``ea_b`` (a 2.02 on t0-1 .. t0 only), ``ea_f`` (a 2.02 on t0+1), ``late`` (some 8-K of
    the session accepted after the previous session's cut-off), ``prim`` (primary line), and
    the rarity scores ``s_max``, ``s_sum``, ``s_univ`` (universe base rate only, the firm's
    habit ignored) and ``s_xs`` (max over items of s_k minus the universe-only s_k)."""

    def f():
        T = p.T
        cl = _fl28_cells(p, c)
        r, col, m = cl["r"], cl["col"], cl["m"]
        has = {k: (m >> b) & 1 == 1 for k, b in _BIT.items()}
        # 2.02 on t0-1, t0, t0+1
        e202 = has["2.02"]
        ea_cnt_b = _fl28_count(r[e202], col[e202], r, col, 0, 1, T)
        ea_f = _fl28_count(r[e202], col[e202], r + 1, col, 0, 0, T) > 0
        hist = _fl28_count(r, col, r, col, _FL28_HIST, _FL28_C, T) > 0
        prim_panel = p.primary
        prim = prim_panel[r, col]
        mem = p.member[r, col]
        nprim = np.concatenate([[0.0], np.cumsum(prim_panel.sum(axis=1), dtype=np.float64)])
        # firm-years of primary lines over rows t0-C .. t0-1
        lo_r = np.maximum(r - _FL28_C, 0)
        fy = (nprim[r] - nprim[lo_r]) / 252.0
        s_max = np.full(r.size, -np.inf)
        s_sum = np.zeros(r.size)
        s_univ = np.full(r.size, -np.inf)
        s_xs = np.full(r.size, -np.inf)
        s_seas = np.full(r.size, -np.inf)
        s_lo = np.full(r.size, np.inf)
        n_items = np.zeros(r.size, dtype=np.int64)
        yrs = _FL28_C / 252.0 + 1.0
        for k in _FL28_ITEMS:
            if k in ("9.01", "2.02"):
                continue
            hk = has[k]
            if not hk.any():
                continue
            cnt = _fl28_count(r[hk], col[hk], r, col, 1, _FL28_C, T)
            daily = np.bincount(r[hk & prim], minlength=T + 1).astype(np.float64)
            cum = np.concatenate([[0.0], np.cumsum(daily)])
            with np.errstate(invalid="ignore", divide="ignore"):
                avg = (cum[r] - cum[lo_r]) / fy  # universe count of k per firm-year
                sk = -np.log((cnt + avg) / yrs / 252.0)
                su = -np.log(avg / 252.0)
            sk = np.where(np.isfinite(sk), sk, np.nan)
            s_max = np.where(hk, np.fmax(s_max, sk), s_max)
            s_sum = np.where(hk, s_sum + np.nan_to_num(sk), s_sum)
            s_univ = np.where(hk, np.fmax(s_univ, su), s_univ)
            s_xs = np.where(hk, np.fmax(s_xs, sk - su), s_xs)
            # seasonal: the firm filed item k about one or two years before (+-21 sessions)
            seas = (_fl28_count(r[hk], col[hk], r, col, 231, 273, T)
                    + _fl28_count(r[hk], col[hk], r, col, 483, 525, T)) > 0  # fmt: skip
            s_seas = np.where(hk & ~seas, np.fmax(s_seas, sk), s_seas)
            s_lo = np.where(hk, np.fmin(s_lo, sk), s_lo)
            n_items += hk
        # a filing whose every item is seasonal ranks below every other one
        s_seas = np.where(np.isfinite(s_seas), s_seas, s_lo - 100.0)
        e507 = has["5.07"]
        am = _fl28_count(r[e507], col[e507], r, col, 0, 5, T) > 0
        ok_b = (ea_cnt_b == 0) & mem & (n_items > 0) & hist & np.isfinite(s_max) & (fy > 0)
        ok = ok_b & ~ea_f
        return {
            "r": r, "col": col, "ok": ok, "ok_b": ok_b, "ea_b": ea_cnt_b > 0, "ea_f": ea_f,
            "late": (m >> _B_LATE) & 1 == 1, "prim": prim, "n_items": n_items,
            "has502only": has["5.02"] & (n_items == 1),
            "s_max": s_max, "s_sum": s_sum, "s_univ": s_univ, "s_xs": s_xs, "s_seas": s_seas,
            "am": am,
        }  # fmt: skip

    return c.get("r2fl28_ev", f)


def _fl28_u(p, c, s: str = "s_max", ok_key: str = "ok") -> np.ndarray:
    """u(e) for each event row of ``_fl28_ev``: the share of the pool's ``s`` below the
    event's (ties count half); pool = valid (``ok``) events of primary lines on rows
    t0-231 .. t0-1 (fewer than 50: NaN). NaN for events not valid under ``ok_key`` ("ok", or
    "ok_b": the 2.02 check backward only, for entry at t0)."""

    def f():
        ev = _fl28_ev(p, c)
        r, v = ev["r"], ev[s]
        okv = ev[ok_key] & np.isfinite(v)
        pool = ev["ok"] & np.isfinite(v) & ev["prim"]
        pr, pv = r[pool], v[pool]
        u = np.full(r.size, np.nan)
        start = np.searchsorted(pr, np.arange(p.T + 1), side="left")
        idx_by_row = np.searchsorted(r, np.arange(p.T + 1), side="left")
        for t in range(p.T):
            i0, i1 = idx_by_row[t], idx_by_row[t + 1]
            if i1 == i0:
                continue
            a, b = start[max(t - _FL28_P, 0)], start[t]
            if b - a < 50:
                continue
            ref = np.sort(pv[a:b])
            x = v[i0:i1]
            lo = np.searchsorted(ref, x, side="left")
            hi = np.searchsorted(ref, x, side="right")
            u[i0:i1] = (lo + 0.5 * (hi - lo)) / ref.size
        u[~okv] = np.nan
        return u

    return c.get(f"r2fl28_u_{s}_{ok_key}", f)


def _fl28_score(p, c, *, s: str = "s_max", H: int = 10, w: str = "centered",
                zmin: float = 0.0, sel: str = "all", entry: str = "close",
                gated: bool = False, react: str = "z", leg: str = "both") -> np.ndarray:  # fmt: skip
    """score(t) = sum over valid events with t0 in t-H .. t-1 of weight x z0. ``w``:
    "centered" u - 0.5 (catalogue), "rare" 1 if u > 2/3 else 0, "routine" 1 if u < 1/3 else
    0, "one" (every event: the rarity-blind control), "minus1" u - 1. ``leg``: "both", "lo" (u < 0.5 only),
    "hi" (u > 0.5 only). ``react``: "z" (z0), "cap1" (z0 clipped at +-1), "sign" (its sign),
    "none" (1: the rarity level alone), "plus1" / "plus05" (1 + z0 or 1 + z0 / 2: the
    level and the reaction together). ``zmin``: |z0| floor. ``sel``: "all", "late" (an
    8-K accepted after the previous session's cut-off), "early" (all accepted by 15:30 of
    t0), "x502" (not a bare 5.02), "xam" (no 5.07 on t0-5 .. t0: not an annual meeting).
    ``entry`` "1530": the reaction to 15:30 of t0 (``z1530``) entered at t0, events in
    t-H+1 .. t (EA checked on t0-1 .. t0 at entry, dropped from t0+1 if a 2.02 comes then).
    No live event anywhere on a session: NaN for every name; ``gated``: NaN off events."""
    ev = _fl28_ev(p, c)
    u = _fl28_u(p, c, s, "ok_b" if entry == "1530" else "ok")
    r, col = ev["r"], ev["col"]
    if w == "centered":
        wt = u - 0.5
    elif w == "rare":
        wt = np.where(u > 2 / 3, 1.0, 0.0)
    elif w == "routine":
        wt = np.where(u < 1 / 3, 1.0, 0.0)
    elif w == "one":
        wt = np.ones_like(u)
    elif w == "minus1":  # every filer short, routine ones most: u - 1
        wt = u - 1.0
    else:
        raise ValueError(w)
    keep = np.isfinite(u)
    if sel == "late":
        keep &= ev["late"]
    elif sel == "early":
        keep &= ~ev["late"]
    elif sel == "x502":
        keep &= ~ev["has502only"]
    elif sel == "xam":
        keep &= ~ev["am"]
    elif sel != "all":
        raise ValueError(sel)
    z = _fl28_z1530(p, c) if entry == "1530" else _fl28_z0(p, c)
    zz = z[r, col].astype(np.float64)
    keep &= np.isfinite(zz)
    if zmin > 0:
        keep &= np.abs(zz) >= zmin
    if leg == "lo":
        keep &= u < 0.5
    elif leg == "hi":
        keep &= u > 0.5
    if react == "cap1":
        zz = np.clip(zz, -1, 1)
    elif react == "sign":
        zz = np.sign(zz)
    elif react == "none":
        zz = np.ones_like(zz)
    elif react.startswith("plus"):  # level + reaction: 1 + lam z0 ("plus05": lam 0.5)
        zz = 1.0 + float(react[4:].replace("05", "0.5")) * zz
    x = np.zeros((p.T, p.N), dtype=np.float32)
    on = np.zeros((p.T, p.N), dtype=np.float32)
    x[r[keep], col[keep]] = (wt[keep] * zz[keep]).astype(np.float32)
    on[r[keep], col[keep]] = 1.0
    if entry == "1530":
        # held rows t0 .. t0+H-1; an event whose firm files a 2.02 at t0+1 is dropped then
        rf, cf = r[keep & ev["ea_f"]], col[keep & ev["ea_f"]]
        xf = np.zeros((p.T, p.N), dtype=np.float32)
        of = np.zeros((p.T, p.N), dtype=np.float32)
        ok_r = rf + 1 < p.T
        xf[rf[ok_r] + 1, cf[ok_r]] = x[rf[ok_r], cf[ok_r]]
        of[rf[ok_r] + 1, cf[ok_r]] = 1.0
        sc = _lagsum(x, 0, H - 1) - _lagsum(xf, 0, H - 2)
        live = _lagsum(on, 0, H - 1) - _lagsum(of, 0, H - 2) > 0.5
    else:
        sc = _lagsum(x, 1, H)
        live = _lagsum(on, 1, H) > 0.5
    sc = np.where(np.abs(sc) < 1e-7, 0.0, sc).astype(np.float32)
    if gated:
        sc = np.where(live, sc, np.nan).astype(np.float32)
    sc[~live.any(axis=1)] = np.nan
    return sc


_D28 = (
    "FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank "
    "of the filing's item surprisal for the firm (rate = its sessions with the item over 756 "
    "sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, "
    "z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3"
)


def _a28(suffix: str, desc: str, **kw):
    return alpha(f"{_FL28}{suffix}", FAMILY, "FL28", desc, horizon="weeks", **kw)


@_a28("", _D28 + "; held sessions t0+1 .. t0+10")
def fl28_main(p, c):
    return _fl28_score(p, c)


@_a28("__h5", _D28 + "; held sessions t0+1 .. t0+5")
def fl28_h5(p, c):
    return _fl28_score(p, c, H=5)


@_a28("__h21", _D28 + "; held sessions t0+1 .. t0+21")
def fl28_h21(p, c):
    return _fl28_score(p, c, H=21)


@_a28("__z", _D28 + "; held sessions t0+1 .. t0+10; z-transformed (the weight sizes the "
      "bet)", transform="z")  # fmt: skip
def fl28_z(p, c):
    return _fl28_score(p, c)


@_a28("__rare", "FL28 rare leg only: sum of z0 over non-earnings 8-Ks whose item surprisal "
      "rank u is above 2/3 (rarity for the firm, see the main), held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_rare(p, c):
    return _fl28_score(p, c, w="rare")


@_a28("__routine", "FL28 routine leg only: sum of z0 over non-earnings 8-Ks whose item "
      "surprisal rank u is below 1/3, held sessions t0+1 .. t0+10 (expected to fade: a "
      "negative result supports the thesis)")  # fmt: skip
def fl28_routine(p, c):
    return _fl28_score(p, c, w="routine")


@_a28("__all", "FL28 control: sum of z0 over every non-earnings 8-K, rarity ignored (generic "
      "filing-news momentum), held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_all(p, c):
    return _fl28_score(p, c, w="one")


@_a28("__ssum", _D28.replace("item surprisal", "summed item surprisal")
      + "; surprisal summed over the filing's items instead of the max; held t0+1 .. t0+10")  # fmt: skip
def fl28_ssum(p, c):
    return _fl28_score(p, c, s="s_sum")


@_a28("__univ", _D28 + "; rarity from the universe's base rate of the item only (the firm's "
      "own habit ignored); held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_univ(p, c):
    return _fl28_score(p, c, s="s_univ")


@_a28("__xsfirm", _D28 + "; rarity measured against the universe's rate (firm surprisal minus "
      "the universe-only surprisal: unusual for this firm, not rare in general); held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_xsfirm(p, c):
    return _fl28_score(p, c, s="s_xs")


@_a28("__z1", _D28 + "; only reactions with |z0| >= 1; held sessions t0+1 .. t0+10")
def fl28_z1(p, c):
    return _fl28_score(p, c, zmin=1.0)


@_a28("__late", _D28 + "; only sessions with an 8-K accepted after the previous session's "
      "15:30 cut-off (after-hours news); held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_late(p, c):
    return _fl28_score(p, c, sel="late")


@_a28("__e1530", _D28.replace("the industry-adjusted day-0 reaction",
      "the industry-adjusted reaction from the close of t0-1 to 15:30 of t0")
      + "; entered at t0 (no one-day wait), held sessions t0 .. t0+9")  # fmt: skip
def fl28_e1530(p, c):
    return _fl28_score(p, c, entry="1530")


@_a28("__gated", _D28 + "; held sessions t0+1 .. t0+10; only names with a live event are "
      "ranked (others neutral)", gated=True)  # fmt: skip
def fl28_gated(p, c):
    return _fl28_score(p, c, gated=True)


@_a28("__small", _D28 + "; held sessions t0+1 .. t0+10; the less liquid half only (63-session "
      "dollar-volume rank through t-1; names outside neutral)", gated=True)  # fmt: skip
def fl28_small(p, c):
    return ops.gate(_fl28_score(p, c), ops.delay(c.liq_rank(63), 1) < 0)


# ---- FL28, second batch (after the first: the catalogue formula earns 0.54, from fading
# routine-filing reactions and following rare ones; the rarity-blind control is flat; the
# summed surprisal is better (0.71); large reactions (|z0| >= 1) do worse; 21 sessions decay)

_DS = _D28.replace("item surprisal for the firm", "summed item surprisal for the firm")


@_a28("__ssum_h5", _DS + "; held sessions t0+1 .. t0+5")
def fl28_ssum_h5(p, c):
    return _fl28_score(p, c, s="s_sum", H=5)


@_a28("__ssum_h15", _DS + "; held sessions t0+1 .. t0+15")
def fl28_ssum_h15(p, c):
    return _fl28_score(p, c, s="s_sum", H=15)


@_a28("__h7", _D28 + "; held sessions t0+1 .. t0+7")
def fl28_h7(p, c):
    return _fl28_score(p, c, H=7)


@_a28("__h15", _D28 + "; held sessions t0+1 .. t0+15")
def fl28_h15(p, c):
    return _fl28_score(p, c, H=15)


@_a28("__sign", _D28 + "; only the sign of z0 (large reactions get no extra weight); held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_sign(p, c):
    return _fl28_score(p, c, react="sign")


@_a28("__cap1", _D28 + "; z0 clipped at +-1 instead of 3; held sessions t0+1 .. t0+10")
def fl28_cap1(p, c):
    return _fl28_score(p, c, react="cap1")


@_a28("__seas", _D28 + "; items the firm filed about one or two years before (+-21 sessions "
      "around 252 and 504 sessions back) count as routine (an annual habit is not news); held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_seas(p, c):
    return _fl28_score(p, c, s="s_seas")


@_a28("__xam", _D28 + "; annual-meeting filings left out (a 5.07 on t0-5 .. t0); held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_xam(p, c):
    return _fl28_score(p, c, sel="xam")


@_a28("__x502", _D28 + "; bare 5.02 filings (officer change, no other item) left out; held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_x502(p, c):
    return _fl28_score(p, c, sel="x502")


@_a28("__lo", _D28 + "; only the routine half (u < 0.5: the fade leg); held sessions t0+1 .. "
      "t0+10")  # fmt: skip
def fl28_lo(p, c):
    return _fl28_score(p, c, leg="lo")


@_a28("__hi", _D28 + "; only the rare half (u > 0.5: the follow leg); held sessions t0+1 .. "
      "t0+10")  # fmt: skip
def fl28_hi(p, c):
    return _fl28_score(p, c, leg="hi")


@_a28("__level", "FL28 diagnostic: the rarity rank alone, u - 0.5 summed over non-earnings "
      "8-Ks (no reaction), held sessions t0+1 .. t0+10: do rare-item filers drift up and "
      "routine ones down whatever the reaction?")  # fmt: skip
def fl28_level(p, c):
    return _fl28_score(p, c, react="none")


# ---- FL28, third batch (after the second: the rarity rank alone, without the reaction,
# earns 1.09 and is uncorrelated with the reaction expressions; what carries it?)

_DL = ("FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of "
       "the filing's item surprisal for the firm among the prior 231 sessions' filings")  # fmt: skip


@_a28("__level_h3", _DL + "; held sessions t0+1 .. t0+3")
def fl28_level_h3(p, c):
    return _fl28_score(p, c, react="none", H=3)


@_a28("__level_h5", _DL + "; held sessions t0+1 .. t0+5")
def fl28_level_h5(p, c):
    return _fl28_score(p, c, react="none", H=5)


@_a28("__level_h21", _DL + "; held sessions t0+1 .. t0+21")
def fl28_level_h21(p, c):
    return _fl28_score(p, c, react="none", H=21)


@_a28("__level_e0", _DL + "; entered at t0 (no reaction is needed; 2.02 checked on t0-1 .. t0, "
      "dropped at t0+1 if one comes then), held sessions t0 .. t0+9")  # fmt: skip
def fl28_level_e0(p, c):
    return _fl28_score(p, c, react="none", entry="1530")


@_a28("__level_ssum", _DL.replace("item surprisal", "summed item surprisal")
      + "; held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_level_ssum(p, c):
    return _fl28_score(p, c, react="none", s="s_sum")


@_a28("__level_univ", _DL.replace("for the firm", "from the universe's base rate only")
      + "; held sessions t0+1 .. t0+10 (is it the item type?)")  # fmt: skip
def fl28_level_univ(p, c):
    return _fl28_score(p, c, react="none", s="s_univ")


@_a28("__level_xsfirm", _DL.replace("for the firm", "for the firm minus the universe-only "
      "surprisal") + "; held sessions t0+1 .. t0+10 (is it the firm's own habit?)")  # fmt: skip
def fl28_level_xsfirm(p, c):
    return _fl28_score(p, c, react="none", s="s_xs")


@_a28("__level_x502", _DL + "; bare 5.02 filings left out; held sessions t0+1 .. t0+10")
def fl28_level_x502(p, c):
    return _fl28_score(p, c, react="none", sel="x502")


@_a28("__level_gated", _DL + "; held sessions t0+1 .. t0+10; only names with a live event "
      "ranked (others neutral)", gated=True)  # fmt: skip
def fl28_level_gated(p, c):
    return _fl28_score(p, c, react="none", gated=True)


@_a28("__any", "FL28 control: +1 for every non-earnings 8-K (rarity and reaction ignored), "
      "held sessions t0+1 .. t0+10: is there a filing effect at all?")  # fmt: skip
def fl28_any(p, c):
    return _fl28_score(p, c, react="none", w="one")


@_a28("__blend", _D28.replace("(u - 0.5) x z0", "(u - 0.5) x (1 + z0)")
      + "; the rarity level and the reaction together; held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_blend(p, c):
    return _fl28_score(p, c, react="plus1")


@_a28("__blend05", _D28.replace("(u - 0.5) x z0", "(u - 0.5) x (1 + z0 / 2)")
      + "; the rarity level and half the reaction; held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_blend05(p, c):
    return _fl28_score(p, c, react="plus05")


def _fl28_intensity(p, c) -> np.ndarray:
    """Minus the number of sessions with a valid non-earnings 8-K in rows t-252 .. t-1."""

    def f():
        ev = _fl28_ev(p, c)
        k = ev["ok"]
        x = np.zeros((p.T, p.N), dtype=np.float32)
        x[ev["r"][k], ev["col"][k]] = 1.0
        return -_lagsum(x, 1, 252)

    return c.get("r2fl28_intensity", f)


@_a28("__ctrl_intensity", "FL28 control: minus the firm's count of sessions with a "
      "non-earnings 8-K over the prior 252 sessions (a frequent filer as a trait, not an "
      "event)")  # fmt: skip
def fl28_ctrl_intensity(p, c):
    return _fl28_intensity(p, c)


# ---- FL28, fourth batch (after the third: the level is not the item type alone, the firm's
# own habit carries most of it; every non-earnings 8-K filer underperforms (``__any`` -0.93),
# uncorrelated with the level)


@_a28("__level_any", "FL28 rarity level with the filing effect: u - 1 summed over non-earnings "
      "8-Ks (every filer short, a routine filing most, a rare one hardly), u the rank of the "
      "filing's item surprisal for the firm among the prior 231 sessions' filings; held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_level_any(p, c):
    return _fl28_score(p, c, react="none", w="minus1")


@_a28("__level_any_h5", "FL28 rarity level with the filing effect: u - 1 summed over "
      "non-earnings 8-Ks, u the rank of the filing's item surprisal for the firm among the "
      "prior 231 sessions' filings; held sessions t0+1 .. t0+5")  # fmt: skip
def fl28_level_any_h5(p, c):
    return _fl28_score(p, c, react="none", w="minus1", H=5)


@_a28("__level_seas", _DL + "; items filed about one or two years before count as routine; held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_level_seas(p, c):
    return _fl28_score(p, c, react="none", s="s_seas")


@_a28("__level_xam", _DL + "; annual-meeting filings left out (a 5.07 on t0-5 .. t0); held "
      "sessions t0+1 .. t0+10")  # fmt: skip
def fl28_level_xam(p, c):
    return _fl28_score(p, c, react="none", sel="xam")


@_a28("__level_late", _DL + "; only sessions with an 8-K accepted after the previous session's "
      "15:30 cut-off; held sessions t0+1 .. t0+10")  # fmt: skip
def fl28_level_late(p, c):
    return _fl28_score(p, c, react="none", sel="late")


@_a28("__level_z", _DL + "; held sessions t0+1 .. t0+10; z-transformed", transform="z")
def fl28_level_z(p, c):
    return _fl28_score(p, c, react="none")


@_a28("__level_small", _DL + "; held sessions t0+1 .. t0+10; the less liquid half only (63-"
      "session dollar-volume rank through t-1; names outside neutral)", gated=True)  # fmt: skip
def fl28_level_small(p, c):
    return ops.gate(_fl28_score(p, c, react="none"), ops.delay(c.liq_rank(63), 1) < 0)


@_a28("__ssum_x502", _DS + "; bare 5.02 filings left out; held sessions t0+1 .. t0+10")
def fl28_ssum_x502(p, c):
    return _fl28_score(p, c, s="s_sum", sel="x502")


# =========================================================================== FL31
# FL31 ``voluntary_disclosure_abnormal``: managers volunteer good news (items 7.01 and 8.01)
# and go quiet on bad, so a firm filing more voluntary 8-Ks than its own habit should do
# well over the next 1-3 months. Report: docs/alpha_research/reports/filings_events/FL31.md.
#
# Data: the 8-K item sets of FL28 (``_fl28_load``: filings.parquet per CIK, original 8-Ks,
# CIK -> security, read only up to min(panel end, ``_LAST``)) under this thesis's own
# ``ctx.get`` key ``r2fl31_bits``, and M&A events from events.parquet (``r2fl31_mna``: per
# security and ``known`` row, the number of Rule 425, merger proxy, S-4/F-4, SC TO-T, SC
# 14D9 and SC 13E3 filings and 8-K items 2.01 and 5.01).
#
# Definitions (e = a security-session with an 8-K, t0 = its ``known`` row; two 8-Ks of a
# firm known on the same session are one event with the union of their items):
# - EA: a 2.02 on rows t0-1 .. t0+1; M&A: an M&A event on rows t0-5 .. t0+1 (the
#   catalogue's +-5 window cut at t0+1). Both are known by 15:30 of t0+1, so an event counts
#   from row t0+1 on: every count below for row t reads event rows <= t-1 (and their flags
#   rows <= t).
# - voluntary: non-EA, non-M&A, items within {7.01, 8.01, 9.01} with 7.01 or 8.01.
# - Counts include every session of the security, member or not (it is the firm's habit).
# - V(t) = voluntary events on rows t-lo-W+1 .. t-lo (lo = 1: t-W .. t-1); base = the count
#   over the 504 rows before that x W / 504 (for W = 63: the mean of the 8 non-overlapping
#   63-session counts). Score = (V - base) / sqrt(base + 1) (the evaluator's rank transform
#   stands in for the catalogue's z); 0 without history (an 8-K on rows t-1000 .. t-504).
# - A session with no non-zero score among members: NaN for every name.
# Look-back (decision 12): at most lo + W + 504 <= 11 + 126 + 504 rows for the counts,
# 1,000 for the history check, and 480 + 504 for the silence variant's median gap.

_FL31 = "r2_fl31_voluntary_disclosure_abnormal"
_FL31_MNA_TYPES = (
    "merger_communication", "merger_proxy", "merger_registration", "tender_offer_third_party",
    "tender_offer_response", "going_private", "8k_2.01", "8k_5.01",
)  # fmt: skip
_FL31_BASE = 504
_FL31_DATA: dict[tuple, np.ndarray] = {}


def _fl31_mna_load(p) -> np.ndarray:
    """(T, N) float32: the number of M&A event rows (``_FL31_MNA_TYPES``) known on each row."""
    key = _panel_key(p)
    if key in _FL31_DATA:
        return _FL31_DATA[key]
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    ev = (
        pl.scan_parquet(_EVENTS)
        .filter(pl.col("event_type").is_in(list(_FL31_MNA_TYPES)) & (pl.col("known") <= end))
        .select("security_id", "accn", "known")
        .unique()
        .collect()
    )
    r = _rows(p, ev["known"].to_numpy())
    col = _cols(p, ev["security_id"].to_list())
    ok = (r < p.T) & (col >= 0)
    out = np.zeros((p.T, p.N), dtype=np.float32)
    np.add.at(out, (r[ok], col[ok]), np.float32(1.0))
    _FL31_DATA[key] = out
    return out


def _fl31_ev(p, c) -> dict[str, np.ndarray]:
    """One row per security-row with an 8-K (sorted by row): ``r``, ``col``, and the flags
    ``vol`` (voluntary, see the header), ``v701`` / ``v801`` (voluntary with items within
    {7.01, 9.01} / {8.01, 9.01}), ``nonea`` (non-EA, non-M&A, an item other than 9.01: every
    non-earnings 8-K), ``nonea_all`` (non-EA, an item other than 9.01, M&A not checked)."""

    def f():
        b = np.nan_to_num(np.asarray(c.get("r2fl31_bits", lambda: _fl28_load(p), double=True),
                                     dtype=np.float64))  # fmt: skip
        m = np.clip(np.round(b), 0, 2**53).astype(np.int64)
        r, col = np.nonzero(m > 0)
        m = m[r, col]
        T = p.T
        has = {k: (m >> bt) & 1 == 1 for k, bt in _BIT.items()}
        e202 = has["2.02"]
        ea = _fl28_count(r[e202], col[e202], r + 1, col, 0, 2, T) > 0  # rows t0-1 .. t0+1
        mna_p = c.get("r2fl31_mna", lambda: _fl31_mna_load(p))
        mna_on = (np.nan_to_num(mna_p) > 0).astype(np.float32)
        # M&A on rows t0-5 .. t0+1: the 7-row sum ending at t0+1
        mna_s = _lagsum(mna_on, 0, 6)
        r1 = np.minimum(r + 1, T - 1)
        mna = mna_s[r1, col] > 0
        items = m >> 2
        b701, b801, b901 = 1 << (_BIT["7.01"] - 2), 1 << (_BIT["8.01"] - 2), 1 << (_BIT["9.01"] - 2)
        other = items & ~(b701 | b801 | b901)
        v7, v8 = (items & b701) > 0, (items & b801) > 0
        clean = ~ea & ~mna & (other == 0)
        nonea_all = ~ea & ((items & ~b901) > 0)
        return {
            "r": r.astype(np.int64), "col": col.astype(np.int64),
            "vol": clean & (v7 | v8), "v701": clean & v7 & ~v8, "v801": clean & v8 & ~v7,
            "nonea": nonea_all & ~mna, "nonea_all": nonea_all, "any": np.ones(r.size, bool),
        }  # fmt: skip

    return c.get("r2fl31_ev", f)


def _fl31_x(p, c, kind: str = "vol") -> np.ndarray:
    """(T, N) float32: 1 on the ``known`` row of each event of ``kind`` (see ``_fl31_ev``)."""

    def f():
        ev = _fl31_ev(p, c)
        k = ev[kind]
        x = np.zeros((p.T, p.N), dtype=np.float32)
        x[ev["r"][k], ev["col"][k]] = 1.0
        return x

    return c.get(f"r2fl31_x_{kind}", f)


def _fl31_hist(p, c) -> np.ndarray:
    """A firm history: an 8-K on rows t-1000 .. t-504."""
    return c.get("r2fl31_hist", lambda: _lagsum(_fl31_x(p, c, "any"), 504, 1000) > 0)


def _fl31_counts(p, c, kind: str = "vol", W: int = 63, lo: int = 1):
    """V(t) = events of ``kind`` on rows t-lo-W+1 .. t-lo; base = the count over the 504 rows
    before that, x W / 504."""
    x = _fl31_x(p, c, kind)
    V = _lagsum(x, lo, lo + W - 1)
    base = _lagsum(x, lo + W, lo + W + _FL31_BASE - 1) * np.float32(W / _FL31_BASE)
    return V, base


def _fl31_finish(p, c, s: np.ndarray, gated_hist: bool = False) -> np.ndarray:
    """0 (or NaN with ``gated_hist``) without history; NaN rows where no member is non-zero."""
    h = _fl31_hist(p, c)
    s = np.where(np.abs(s) < 1e-7, 0.0, s)
    s = np.where(h, s, np.nan if gated_hist else 0.0).astype(np.float32)
    live = (np.nan_to_num(s) != 0) & p.member
    s[~live.any(axis=1)] = np.nan
    return s


def _fl31_abn(p, c, kind: str = "vol", W: int = 63, lo: int = 1, form: str = "sqrt") -> np.ndarray:
    V, base = _fl31_counts(p, c, kind, W, lo)
    if form == "sqrt":
        s = (V - base) / np.sqrt(base + 1)
    elif form == "log":
        s = np.log((V + 1) / (base + 1))
    elif form == "diff":
        s = V - base
    elif form == "level":
        s = V
    else:
        raise ValueError(form)
    return _fl31_finish(p, c, s.astype(np.float32))


def _fl31_silence(p, c, win: int = 480, cap: float = 5.0, nmin: int = 6, kind: str = "vol",
                  norm: str = "median") -> np.ndarray:  # fmt: skip
    """Variant (c): -min(sessions since the last voluntary filing / the firm's median gap, 5),
    for firms with at least ``nmin`` voluntary filings on rows t-504 .. t-1 (else 0). The
    median gap is taken at the last filing, over the gaps between voluntary filings on rows
    e-``win`` .. e (e its row). The last filing is the latest on rows <= t-1. ``kind``: the
    filings counted (see ``_fl31_ev``). ``norm``: "median" (above), "mean" (the mean gap,
    504 / the count on rows t-504 .. t-1), "raw" (sessions since, capped at ``cap``)."""

    def f():
        ev = _fl31_ev(p, c)
        k = ev[kind]
        r, col = ev["r"][k], ev["col"][k]
        T, N = p.T, p.N
        med = np.full((T, N), np.nan, dtype=np.float32)
        order = np.lexsort((r, col))
        r, col = r[order], col[order]
        cuts = np.flatnonzero(np.diff(col)) + 1
        for rr, cc in zip(np.split(r, cuts), np.split(col, cuts), strict=True):
            if rr.size < 2:
                continue
            g = np.diff(rr).astype(np.float64)
            for j in range(1, rr.size):
                lo = np.searchsorted(rr, rr[j] - win, side="left")
                gg = g[lo:j]  # gaps rr[i] - rr[i-1] for i in lo+1 .. j
                if gg.size:
                    med[rr[j], cc[0]] = np.median(gg)
        rows = np.where(_fl31_x(p, c, kind) > 0, np.arange(T, dtype=np.float32)[:, None],
                        np.float32(np.nan))  # fmt: skip
        last = ops.delay(ops.ffill(rows), 1)  # latest filing row <= t-1
        # the median at the latest filing (-1: none at that filing, so no stale value carries)
        mlast = ops.delay(ops.ffill(np.where(np.isfinite(rows), np.nan_to_num(med, nan=-1.0),
                                             np.nan)), 1)  # fmt: skip
        mlast = np.where(mlast > 0, mlast, np.nan)
        gap = np.arange(T, dtype=np.float32)[:, None] - last
        n = _lagsum(_fl31_x(p, c, kind), 1, _FL31_BASE)
        with np.errstate(invalid="ignore", divide="ignore"):
            if norm == "median":
                s = -np.minimum(gap / np.maximum(mlast, 1.0), cap)
            elif norm == "mean":
                s = -np.minimum(gap / (_FL31_BASE / np.maximum(n, 1.0)), cap)
            elif norm == "raw":
                s = -np.minimum(gap, cap)
            else:
                raise ValueError(norm)
        s = np.where((n >= nmin) & np.isfinite(s), s, 0.0).astype(np.float32)
        return s

    sfx = "" if (kind, norm) == ("vol", "median") else f"_{kind}_{norm}"
    return c.get(f"r2fl31_sil_{win}_{cap}_{nmin}{sfx}", f)


def _fl31_share(p, c, W: int = 126, nmin: float = 2.0) -> np.ndarray:
    """Variant (d): the voluntary share of non-earnings 8-Ks (M&A ones left out) over rows
    t-W .. t-1, minus the same share over the 504 rows before (at least ``nmin`` and 2 x
    ``nmin`` filings; else 0)."""
    v, vb = _fl31_counts(p, c, "vol", W)
    a, ab = _fl31_counts(p, c, "nonea", W)
    with np.errstate(invalid="ignore", divide="ignore"):
        s = v / a - vb / ab
    ok = (a >= nmin) & (ab * (_FL31_BASE / W) >= 2 * nmin)
    return np.where(ok & np.isfinite(s), s, 0.0).astype(np.float32)


def _fl31_box(p, c, kind: str, H: int = 10) -> np.ndarray:
    """Control: the number of events of ``kind`` on rows t-H .. t-1 (members' rows with none:
    0; a session with none anywhere: NaN)."""
    s = _lagsum(_fl31_x(p, c, kind), 1, H)
    live = (s > 0) & p.member
    s = s.astype(np.float32)
    s[~live.any(axis=1)] = np.nan
    return s


_D31 = (
    "FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of "
    "voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A "
    "event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 "
    "sessions before scaled to W"
)


def _a31(suffix: str, desc: str, **kw):
    return alpha(f"{_FL31}{suffix}", FAMILY, "FL31", desc, horizon="months", **kw)


@_a31("", _D31.replace("t-W .. t-1", "t-63 .. t-1").replace("scaled to W", "scaled to 63"))
def fl31_main(p, c):
    return _fl31_abn(p, c)


@_a31("__w21", _D31 + "; W = 21")
def fl31_w21(p, c):
    return _fl31_abn(p, c, W=21)


@_a31("__w126", _D31 + "; W = 126")
def fl31_w126(p, c):
    return _fl31_abn(p, c, W=126)


@_a31("__v701", _D31.replace("items within 7.01, 8.01, 9.01", "items within 7.01, 9.01: "
      "Reg FD only") + "; W = 63")  # fmt: skip
def fl31_v701(p, c):
    return _fl31_abn(p, c, "v701")


@_a31("__v801", _D31.replace("items within 7.01, 8.01, 9.01", "items within 8.01, 9.01: "
      "other events only") + "; W = 63")  # fmt: skip
def fl31_v801(p, c):
    return _fl31_abn(p, c, "v801")


@_a31("__skip10", _D31.replace("t-W .. t-1", "t-73 .. t-11 (the last 10 sessions skipped: the "
      "short-lived filing effect left out)").replace("scaled to W", "scaled to 63"))  # fmt: skip
def fl31_skip10(p, c):
    return _fl31_abn(p, c, lo=11)


@_a31("__log", _D31.replace("(V - base) / sqrt(base + 1)", "log((V + 1) / (base + 1))")
      + "; W = 63")  # fmt: skip
def fl31_log(p, c):
    return _fl31_abn(p, c, form="log")


@_a31("__level", "FL31 level (no own baseline): the firm's count of voluntary 8-Ks (items "
      "within 7.01, 8.01, 9.01; non-earnings, non-M&A) known on rows t-63 .. t-1")  # fmt: skip
def fl31_level(p, c):
    return _fl31_abn(p, c, form="level")


@_a31("__allitems", _D31.replace("voluntary 8-Ks (items within 7.01, 8.01, 9.01; ",
      "non-earnings 8-Ks of any item (").replace("no earnings", "an item other than 9.01, no "
      "earnings") + "; W = 63 (is it voluntary items or any filing?)")  # fmt: skip
def fl31_allitems(p, c):
    return _fl31_abn(p, c, "nonea")


@_a31("__silence", "FL31 silence (variant c): -min(sessions since the firm's last voluntary 8-K "
      "/ its median gap between voluntary 8-Ks over the 480 sessions to that filing, 5), for "
      "firms with 6+ voluntary 8-Ks on rows t-504 .. t-1, else 0")  # fmt: skip
def fl31_silence(p, c):
    return _fl31_finish(p, c, _fl31_silence(p, c))


@_a31("__share", "FL31 voluntary share (variant d): the share of voluntary 8-Ks among "
      "non-earnings, non-M&A 8-Ks on rows t-126 .. t-1 (2+ filings) minus the same share over "
      "the 504 sessions before (4+ filings), else 0")  # fmt: skip
def fl31_share(p, c):
    return _fl31_finish(p, c, _fl31_share(p, c))


@_a31("__z", _D31 + "; W = 63; z-transformed", transform="z")
def fl31_z(p, c):
    return _fl31_abn(p, c)


@_a31("__freq", _D31 + "; W = 63; only firms that usually file often (base >= 1, i.e. 8+ "
      "voluntary 8-Ks in the 504 sessions; others neutral)", gated=True)  # fmt: skip
def fl31_freq(p, c):
    _, base = _fl31_counts(p, c)
    return ops.gate(_fl31_abn(p, c), base >= 1)


@_a31("__small", _D31 + "; W = 63; the less liquid half only (63-session dollar-volume rank "
      "through t-1; names outside neutral)", gated=True)  # fmt: skip
def fl31_small(p, c):
    return ops.gate(_fl31_abn(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_a31("__ctrl_any8k", "FL31 control (the filing effect found in FL28): the number of non-earnings, "
      "non-M&A 8-Ks with an item other than 9.01 known on rows t-10 .. t-1")  # fmt: skip
def fl31_ctrl_any8k(p, c):
    return _fl31_box(p, c, "nonea")


@_a31("__ctrl_vol10", "FL31 control: the number of voluntary 8-Ks (items within 7.01, 8.01, "
      "9.01; non-earnings, non-M&A) known on rows t-10 .. t-1")  # fmt: skip
def fl31_ctrl_vol10(p, c):
    return _fl31_box(p, c, "vol")


# ---- FL31, second batch (after the first: the catalogue score is flat at h0 (0.34 at h60);
# forward returns by score bucket are an inverted U: firms far below their voluntary habit
# (score < -1) lag by about 75 bp over 63 sessions, but big surges (> 1.5) lag too; within
# frequent filers the score works (``__freq`` 0.54); ``__silence`` (0.57) ranks the firms
# without a habit (0) above every qualifying one, so it is partly "short frequent filers")


def _fl31_base_ge(p, c, k: float, W: int = 63) -> np.ndarray:
    return _fl31_counts(p, c, "vol", W)[1] >= k


@_a31("__quiet", _D31.replace("(V - base) / sqrt(base + 1)", "min(V - base, 0) / sqrt(base + 1) "
      "(the going-quiet side only)") + "; W = 63")  # fmt: skip
def fl31_quiet(p, c):
    return _fl31_finish(p, c, np.minimum(_fl31_abn(p, c), 0))


@_a31("__quiet_w126", _D31.replace("(V - base) / sqrt(base + 1)", "min(V - base, 0) / "
      "sqrt(base + 1) (the going-quiet side only)") + "; W = 126")  # fmt: skip
def fl31_quiet_w126(p, c):
    return _fl31_finish(p, c, np.minimum(_fl31_abn(p, c, W=126), 0))


@_a31("__quiet_freq", _D31.replace("(V - base) / sqrt(base + 1)", "min(V - base, 0) / "
      "sqrt(base + 1) (the going-quiet side only)") + "; W = 63; only firms with base >= 1 "
      "(others neutral)", gated=True)  # fmt: skip
def fl31_quiet_freq(p, c):
    return ops.gate(np.minimum(_fl31_abn(p, c), 0), _fl31_base_ge(p, c, 1))


@_a31("__absdev", _D31.replace("(V - base) / sqrt(base + 1)", "-|V - base| / sqrt(base + 1) "
      "(any departure from the habit is bad: a diagnostic of the inverted U)") + "; W = 63")  # fmt: skip
def fl31_absdev(p, c):
    return _fl31_finish(p, c, -np.abs(_fl31_abn(p, c)))


@_a31("__freq05", _D31 + "; W = 63; only firms with base >= 0.5 (4+ voluntary 8-Ks in the 504 "
      "sessions; others neutral)", gated=True)  # fmt: skip
def fl31_freq05(p, c):
    return ops.gate(_fl31_abn(p, c), _fl31_base_ge(p, c, 0.5))


@_a31("__freq2", _D31 + "; W = 63; only firms with base >= 2 (16+ voluntary 8-Ks in the 504 "
      "sessions; others neutral)", gated=True)  # fmt: skip
def fl31_freq2(p, c):
    return ops.gate(_fl31_abn(p, c), _fl31_base_ge(p, c, 2))


@_a31("__freq_w126", _D31 + "; W = 126; only firms with base >= 2 per 126 sessions (8+ "
      "voluntary 8-Ks in the 504 sessions; others neutral)", gated=True)  # fmt: skip
def fl31_freq_w126(p, c):
    return ops.gate(_fl31_abn(p, c, W=126), _fl31_base_ge(p, c, 2, W=126))


@_a31("__freq_v701", _D31.replace("items within 7.01, 8.01, 9.01", "items within 7.01, 9.01: "
      "Reg FD only") + "; W = 63; only firms with a 7.01 base >= 1 (others neutral)", gated=True)  # fmt: skip
def fl31_freq_v701(p, c):
    V, base = _fl31_counts(p, c, "v701")
    return ops.gate(_fl31_abn(p, c, "v701"), base >= 1)


@_a31("__silence_gated", "FL31 silence (variant c), ranked only among the firms it covers: "
      "-min(sessions since the firm's last voluntary 8-K / its median gap between voluntary "
      "8-Ks over the 480 sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows "
      "t-504 .. t-1 (others neutral)", gated=True)  # fmt: skip
def fl31_silence_gated(p, c):
    n = _lagsum(_fl31_x(p, c, "vol"), 1, _FL31_BASE)
    return ops.gate(_fl31_finish(p, c, _fl31_silence(p, c)), (n >= 6) & _fl31_hist(p, c))


# ---- FL31, third batch (after the second: ranked only among the firms it covers, silence
# earns 0.87 at h60 (residual after the filing effect 0.95 at h20); the going-quiet side
# within frequent filers 0.68; any departure from habit is bad (``__absdev`` 0.63) but that
# is mostly the filing effect (-0.63 correlation at h20). Plateau, normalisation, item and
# size checks of the silence reading)


def _fl31_sil_g(p, c, nmin: int = 6, kind: str = "vol", **kw) -> np.ndarray:
    """Silence ranked among the firms it covers (``nmin``+ filings of ``kind`` on rows
    t-504 .. t-1, and a history); others NaN (register gated). Universe members only: a security
    that joins later takes no place in the ranks."""
    n = _lagsum(_fl31_x(p, c, kind), 1, _FL31_BASE)
    s = _fl31_finish(p, c, _fl31_silence(p, c, nmin=nmin, kind=kind, **kw))
    return ops.gate(s, (n >= nmin) & _fl31_hist(p, c) & p.member)


_DSIL = (
    "FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since "
    "the firm's last voluntary 8-K / its median gap between voluntary 8-Ks over the 480 "
    "sessions to that filing, 5), for firms with 6+ voluntary 8-Ks on rows t-504 .. t-1"
)


@_a31("__sil_cap3", _DSIL.replace(", 5)", ", 3)"), gated=True)
def fl31_sil_cap3(p, c):
    return _fl31_sil_g(p, c, cap=3.0)


@_a31("__sil_cap10", _DSIL.replace(", 5)", ", 10)"), gated=True)
def fl31_sil_cap10(p, c):
    return _fl31_sil_g(p, c, cap=10.0)


@_a31("__sil_n4", _DSIL.replace("6+ voluntary", "4+ voluntary"), gated=True)
def fl31_sil_n4(p, c):
    return _fl31_sil_g(p, c, nmin=4)


@_a31("__sil_n12", _DSIL.replace("6+ voluntary", "12+ voluntary"), gated=True)
def fl31_sil_n12(p, c):
    return _fl31_sil_g(p, c, nmin=12)


@_a31("__sil_med252", _DSIL.replace("over the 480 sessions", "over the 252 sessions"), gated=True)
def fl31_sil_med252(p, c):
    return _fl31_sil_g(p, c, win=252)


@_a31("__sil_mean", _DSIL.replace("its median gap between voluntary 8-Ks over the 480 sessions "
      "to that filing", "its mean gap (504 / its count on rows t-504 .. t-1)"), gated=True)  # fmt: skip
def fl31_sil_mean(p, c):
    return _fl31_sil_g(p, c, norm="mean")


@_a31("__sil_raw", "FL31 silence without the habit: -min(sessions since the firm's last "
      "voluntary 8-K, 252), ranked only among firms with 6+ voluntary 8-Ks on rows t-504 .. t-1 "
      "(others neutral)", gated=True)  # fmt: skip
def fl31_sil_raw(p, c):
    return _fl31_sil_g(p, c, norm="raw", cap=252.0)


@_a31("__sil_all", _DSIL.replace("voluntary 8-K", "non-earnings, non-M&A 8-K (any item other "
      "than 9.01)") + " (is it voluntary items or any filing?)", gated=True)  # fmt: skip
def fl31_sil_all(p, c):
    return _fl31_sil_g(p, c, kind="nonea")


@_a31("__sil_v701", _DSIL.replace("voluntary 8-K", "Reg FD 8-K (items within 7.01, 9.01)"),
      gated=True)  # fmt: skip
def fl31_sil_v701(p, c):
    return _fl31_sil_g(p, c, kind="v701")


@_a31("__sil_v801", _DSIL.replace("voluntary 8-K", "other-events 8-K (items within 8.01, 9.01)"),
      gated=True)  # fmt: skip
def fl31_sil_v801(p, c):
    return _fl31_sil_g(p, c, kind="v801")


@_a31("__sil_small", _DSIL + "; the less liquid half only (63-session dollar-volume rank "
      "through t-1)", gated=True)  # fmt: skip
def fl31_sil_small(p, c):
    return ops.gate(_fl31_sil_g(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_a31("__sil_large", _DSIL + "; the more liquid half only (63-session dollar-volume rank "
      "through t-1)", gated=True)  # fmt: skip
def fl31_sil_large(p, c):
    return ops.gate(_fl31_sil_g(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


@_a31("__sil_quiet", "FL31 blend: the mean of the cross-sectional ranks of silence (``__silence_"
      "gated``) and the going-quiet count (min(V - base, 0) / sqrt(base + 1), W = 63), among "
      "firms with 6+ voluntary 8-Ks on rows t-504 .. t-1 (others neutral)", gated=True)  # fmt: skip
def fl31_sil_quiet(p, c):
    a = _fl31_sil_g(p, c)
    m = np.isfinite(a)
    b = ops.gate(np.minimum(_fl31_abn(p, c), 0), m)
    return (ops.cs_rank(a, m) + ops.cs_rank(b, m)).astype(np.float32)


# ---- FL31, fourth batch (after the third: the habit is what matters (raw silence -0.05; any
# 8-K item 0.00); silence on 7.01 alone (0.71, fast) and on 8.01 alone (0.83, slow) each work
# and their P&Ls are uncorrelated (0.02))


@_a31("__sil_split", "FL31 silence by item, each against its own habit: the mean of the "
      "cross-sectional ranks of Reg FD silence (7.01 8-Ks) and other-events silence (8.01 8-Ks), "
      "each -min(sessions since the firm's last such 8-K / its median gap over the 480 "
      "sessions to that filing, 5) among firms with 6+ such 8-Ks on rows t-504 .. t-1; a firm "
      "covered by one takes that rank (others neutral)", gated=True)  # fmt: skip
def fl31_sil_split(p, c):
    a, b = _fl31_sil_g(p, c, kind="v701"), _fl31_sil_g(p, c, kind="v801")
    ra, rb = ops.cs_rank(a, np.isfinite(a)), ops.cs_rank(b, np.isfinite(b))
    with np.errstate(invalid="ignore"):
        return np.nanmean(np.stack([ra, rb]), axis=0).astype(np.float32)


# =========================================================================== FL34
# FL34 ``nt_late_filing_drift``: an NT 10-K / NT 10-Q notice says the accounts are not ready;
# the price falls at once, and the problems behind it keep coming out over the next months.
# Report: docs/alpha_research/reports/filings_events/FL34.md.
#
# Data: ``late_filing`` rows of events.parquet (forms NT 10-K and NT 10-Q; amendments and NT
# 20-F left out), per security, dated at ``known`` (public by 15:30 of that session), read only
# up to min(panel end, ``_LAST``). The one table-built input is the ``ctx.get`` key
# ``r2fl34_ev`` (float32, (T, N)): per security and ``known`` row a bit code, 1 = an NT 10-K,
# 2 = an NT 10-Q, 4 = one of them accepted at or after 15:30 New York time (or on a non-session
# day), i.e. known only the session after it was filed.
#
# Construction (catalogue; e = a notice, t0 = its ``known`` row, member on t0):
# - dedup: a notice of the same form by the same firm within the 5 sessions before counts once
#   (checked against the raw notices, so the rule does not chain);
# - weight 1.5 for an NT 10-Q, 1 for an NT 10-K; score(t) = -sum_e weight x 0.5^((t - t0)/h)
#   for t >= t0 (traded from the close of t0), kernel cut after min(5 h, 504) rows.
# - Names with no live notice 0; a session where no member has a live notice: NaN for every
#   name (no position; the book expires instead of being held).
# Look-back (decision 12): kernel <= 504 rows, plus 504 for the first / repeat filters and 5
# for the dedup (the 504 window covers it): at most 1,008.

_FL34 = "r2_fl34_nt_late_filing_drift"
_FL34_K, _FL34_Q, _FL34_AH = 1, 2, 4
_FL34_DATA: dict[tuple, np.ndarray] = {}


def _fl34_load(p) -> np.ndarray:
    """(T, N) float32 bit code of the NT notices known on each row (see the header)."""
    key = _panel_key(p)
    if key in _FL34_DATA:
        return _FL34_DATA[key]
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    ev = (
        pl.scan_parquet(_EVENTS)
        .filter(
            (pl.col("event_type") == "late_filing")
            & pl.col("form").is_in(["NT 10-K", "NT 10-Q"])
            & ~pl.col("amendment").fill_null(False)
            & (pl.col("known") <= end)
        )
        .select("security_id", "form", "accn", "accepted", "known")
        .unique(["security_id", "accn"])
        .collect()
    )
    acc = ev["accepted"].dt.convert_time_zone("America/New_York")
    hm = (acc.dt.hour().cast(pl.Int32) * 60 + acc.dt.minute().cast(pl.Int32)).fill_null(24 * 60)
    ah = (hm >= 15 * 60 + 30) | (acc.dt.date() != ev["known"])
    code = np.where(ev["form"].to_numpy() == "NT 10-K", _FL34_K, _FL34_Q)
    code = code | np.where(ah.fill_null(True).to_numpy(), _FL34_AH, 0)
    r = _rows(p, ev["known"].to_numpy())
    col = _cols(p, ev["security_id"].to_list())
    ok = (r < p.T) & (col >= 0)
    out = np.zeros((p.T, p.N), dtype=np.int64)
    np.bitwise_or.at(out, (r[ok], col[ok]), code[ok].astype(np.int64))
    out = out.astype(np.float32)
    _FL34_DATA[key] = out
    return out


def _fl34_code(p, c) -> np.ndarray:
    return np.nan_to_num(c.get("r2fl34_ev", lambda: _fl34_load(p))).astype(np.int64)


def _fl34_days(p, c, kind: str = "kq", ah: str = "all") -> np.ndarray:
    """(T, N) float32: notice days (member on t0) of the forms in ``kind`` ("k" NT 10-K, "q"
    NT 10-Q), each form deduplicated within the 5 sessions before. ``ah``: "all", "ah"
    (accepted after 15:30: the market had a night and a morning) or "day" (accepted before
    15:30 of the known session)."""

    def f():
        code = _fl34_code(p, c)
        out = np.zeros(code.shape, dtype=np.float32)
        for k, b in (("k", _FL34_K), ("q", _FL34_Q)):
            if k in kind:
                out += _first_in(((code & b) > 0).astype(np.float32)).astype(np.float32)
        if ah == "ah":
            out *= (code & _FL34_AH) > 0
        elif ah == "day":
            out *= (code & _FL34_AH) == 0
        return np.where(p.member, out, 0.0).astype(np.float32)

    return c.get(f"r2fl34_days_{kind}_{ah}", f)


def _fl34_prior(p, c, w: int = 504) -> np.ndarray:
    """Bool: a raw NT notice (either form, member or not) on rows t-w .. t-1."""
    return c.get(
        f"r2fl34_prior_{w}",
        lambda: _lagsum(((_fl34_code(p, c) & 3) > 0).astype(np.float32), 1, w) > 0,
    )


def _fl34_x(
    p, c, wq: float = 1.5, wk: float = 1.0, ah: str = "all", which: str = "all"
) -> np.ndarray:
    """Weighted notice days: wq x NT 10-Q + wk x NT 10-K. ``which``: "all", "first" (no NT
    on rows t0-504 .. t0-1) or "repeat" (one there)."""
    x = np.float32(wq) * _fl34_days(p, c, "q", ah) + np.float32(wk) * _fl34_days(p, c, "k", ah)
    if which == "first":
        x = np.where(_fl34_prior(p, c), 0.0, x)
    elif which == "repeat":
        x = np.where(_fl34_prior(p, c), x, 0.0)
    elif which != "all":
        x = np.where(_fl34_cond(p, c, which), x, 0.0)
    return x.astype(np.float32)


def _fl34_cond(p, c, which: str) -> np.ndarray:
    """Bool (T, N), the state of a notice on its row t0. "pre_dn" / "pre_up": the
    industry-adjusted log return over rows t0-63 .. t0-1 (closes through t0-1) below / at or
    above 0. "re_dn" / "re_up": the industry-adjusted log return from the close of t0-1 to
    15:30 of t0 (the reaction to the notice so far; decision 1) below / at or above 0."""

    def f():
        if which.startswith("pre"):
            v = _lagsum(np.nan_to_num(c.rel_lr), 1, 63)
        else:
            lr = np.log1p(c.r_1530).astype(np.float32)
            v = np.nan_to_num(lr - c.group_mean(lr)).astype(np.float32)
        return v < 0 if which.endswith("dn") else v >= 0

    return c.get(f"r2fl34_cond_{which}", f)


def _fl34_finish(p, s: np.ndarray, floor: int = 1) -> np.ndarray:
    """Exact zeros; NaN rows where fewer than ``floor`` members have a live (non-zero) score
    (default: none)."""
    s = np.where(np.abs(s) < 1e-7, 0.0, s).astype(np.float32)
    live = (s != 0) & p.member
    s[live.sum(axis=1) < floor] = np.nan
    return s


def _fl34_decay(p, c, hl: float = 42, skip: int = 0, **kw) -> np.ndarray:
    """-sum weight x 0.5^((t - t0 - skip)/hl) for t >= t0 + skip, kernel cut after
    min(5 hl, 504) rows (from t0 + skip)."""
    key = f"r2fl34_dec_{hl}_{skip}_" + "_".join(f"{k}{v}" for k, v in sorted(kw.items()))

    def f():
        x = _fl34_x(p, c, **kw)
        if skip:
            x = np.nan_to_num(ops.delay(x, skip)).astype(np.float32)
        return -_ewsum_cut(x, hl, int(min(5 * hl, 504)))

    return _fl34_finish(p, c.get(key, f))


def _fl34_box(p, c, a: int = 0, b: int = 126, binary: bool = False, floor: int = 1,
              **kw) -> np.ndarray:  # fmt: skip
    """-sum weight x box(e, a, b): notices with t0 on rows t-b+1 .. t-a. ``binary``: -1 for a
    name with any such notice. ``floor``: see ``_fl34_finish``."""
    s = -_lagsum(_fl34_x(p, c, **kw), a, b - 1)
    if binary:
        s = -(s < 0).astype(np.float32)
    return _fl34_finish(p, s, floor)


_D34 = (
    "FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by "
    "15:30, member on the known day, same form within 5 sessions counted once) of weight x "
    "0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close "
    "of the known day; others 0, sessions with no live notice NaN"
)


def _a34(suffix: str, desc: str, **kw):
    return alpha(f"{_FL34}{suffix}", FAMILY, "FL34", desc, horizon="1-3m", **kw)


@_a34("", _D34 + "; half-life 42 sessions, kernel cut at 210")
def fl34_main(p, c):
    return _fl34_decay(p, c, 42)


@_a34("__hl21", _D34 + "; half-life 21 sessions, kernel cut at 105")
def fl34_hl21(p, c):
    return _fl34_decay(p, c, 21)


@_a34("__hl84", _D34 + "; half-life 84 sessions, kernel cut at 420")
def fl34_hl84(p, c):
    return _fl34_decay(p, c, 84)


@_a34("__eq", _D34.replace("weight 1.5 for an NT 10-Q and 1 for an NT 10-K", "equal weights")
      + "; half-life 42 sessions, kernel cut at 210")  # fmt: skip
def fl34_eq(p, c):
    return _fl34_decay(p, c, 42, wq=1.0)


@_a34("__first", _D34 + "; only a firm's first notice in 504 sessions (no NT of either form "
      "on rows t0-504 .. t0-1); half-life 42 sessions, kernel cut at 210")  # fmt: skip
def fl34_first(p, c):
    return _fl34_decay(p, c, 42, which="first")


@_a34("__repeat", _D34 + "; only repeat notices (another NT on rows t0-504 .. t0-1); "
      "half-life 42 sessions, kernel cut at 210")  # fmt: skip
def fl34_repeat(p, c):
    return _fl34_decay(p, c, 42, which="repeat")


@_a34("__box126", "FL34 late-filing drift: minus the sum of notice weights (1.5 NT 10-Q, 1 NT "
      "10-K) over notices known on rows t-125 .. t (box(e, 0, 126)); others 0, sessions with "
      "no live notice NaN")  # fmt: skip
def fl34_box126(p, c):
    return _fl34_box(p, c, 0, 126)


@_a34("__ntq", _D34.replace("NT 10-K / NT 10-Q notices", "NT 10-Q notices") + "; NT 10-Q "
      "only; half-life 42 sessions, kernel cut at 210")  # fmt: skip
def fl34_ntq(p, c):
    return _fl34_decay(p, c, 42, wk=0.0)


@_a34("__ntk", _D34.replace("NT 10-K / NT 10-Q notices", "NT 10-K notices") + "; NT 10-K "
      "only; half-life 42 sessions, kernel cut at 210")  # fmt: skip
def fl34_ntk(p, c):
    return _fl34_decay(p, c, 42, wq=0.0)


@_a34("__skip1", _D34 + "; entered one session later (from t0+1: drops the first day after "
      "the notice); half-life 42 sessions, kernel cut at 210")  # fmt: skip
def fl34_skip1(p, c):
    return _fl34_decay(p, c, 42, skip=1)


@_a34("__gated", _D34 + "; ranked only among names with a live notice (others neutral); "
      "half-life 42 sessions, kernel cut at 210", gated=True)  # fmt: skip
def fl34_gated(p, c):
    s = _fl34_decay(p, c, 42)
    return ops.gate(s, s < 0)


@_a34("__small", _D34 + "; the less liquid half only (63-session dollar-volume rank through "
      "t-1; others neutral); half-life 42 sessions, kernel cut at 210", gated=True)  # fmt: skip
def fl34_small(p, c):
    return ops.gate(_fl34_decay(p, c, 42), ops.delay(c.liq_rank(63), 1) < 0)


@_a34("__ctrl_short", "FL34 control, short every NT filer plain: -1 for a firm with any NT "
      "10-K / NT 10-Q notice known on rows t-62 .. t (no weights, no decay); others 0, "
      "sessions with none NaN")  # fmt: skip
def fl34_ctrl_short(p, c):
    return _fl34_box(p, c, 0, 63, binary=True, wq=1.0)


# ---- FL34, second batch (after the first: under the rank transform the ~40 live names sit
# at almost the same bottom rank, so weights and decay hardly matter (``__eq`` = main) and the
# kernel length acts as a holding period: 105 / 126 / 210 / 420 sessions give 0.64 / 0.70 /
# 0.78 / 0.50; the event study puts most of the drift 42-126 sessions after the notice. Here:
# plain holding periods, a delayed entry, the z transform (so the decay shapes the weights),
# a breadth floor and risk sizing)

_DBIN = (
    "FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by "
    "15:30, member on the known day) known on rows {w}; others 0, sessions with none NaN"
)


@_a34("__bin42", _DBIN.format(w="t-41 .. t (held 42 sessions)"))
def fl34_bin42(p, c):
    return _fl34_box(p, c, 0, 42, binary=True, wq=1.0)


@_a34("__bin126", _DBIN.format(w="t-125 .. t (held 126 sessions)"))
def fl34_bin126(p, c):
    return _fl34_box(p, c, 0, 126, binary=True, wq=1.0)


@_a34("__bin252", _DBIN.format(w="t-251 .. t (held 252 sessions)"))
def fl34_bin252(p, c):
    return _fl34_box(p, c, 0, 252, binary=True, wq=1.0)


@_a34("__bin_d21", _DBIN.format(w="t-146 .. t-21 (entered 21 sessions after the notice, held "
      "126)"))  # fmt: skip
def fl34_bin_d21(p, c):
    return _fl34_box(p, c, 21, 147, binary=True, wq=1.0)


@_a34("__bin63_f10", _DBIN.format(w="t-62 .. t (held 63 sessions)") + "; breadth floor: a "
      "session with fewer than 10 such members is NaN (no position)")  # fmt: skip
def fl34_bin63_f10(p, c):
    return _fl34_box(p, c, 0, 63, binary=True, wq=1.0, floor=10)


@_a34("__z", _D34 + "; z transform (the decayed weight sizes the short); half-life 42 "
      "sessions, kernel cut at 210", transform="z")  # fmt: skip
def fl34_z(p, c):
    return _fl34_decay(p, c, 42)


@_a34("__z_hl84", _D34 + "; z transform; half-life 84 sessions, kernel cut at 420",
      transform="z")  # fmt: skip
def fl34_z_hl84(p, c):
    return _fl34_decay(p, c, 84)


@_a34("__vol", _D34 + "; risk-equalised sizing (scale vol); half-life 42 sessions, kernel cut "
      "at 210", scale="vol")  # fmt: skip
def fl34_vol(p, c):
    return _fl34_decay(p, c, 42)


# ---- FL34, third batch (after the second: the hold acts as the information horizon; the event
# study puts the drift 42-126 sessions out, strongest after a prior decline (-815 bp over 126
# sessions in the bottom third of the 63-session industry-adjusted return, against -133 bp in
# the top third) and U-shaped in the day-0 reaction. Here: split the notices by the state
# known at t0)

_DC = _D34 + "; only notices {w}; half-life 42 sessions, kernel cut at 210"


@_a34("__pre_dn", _DC.format(w="after a fall: industry-adjusted return over the 63 sessions "
      "before the notice below 0"))  # fmt: skip
def fl34_pre_dn(p, c):
    return _fl34_decay(p, c, 42, which="pre_dn")


@_a34("__pre_up", _DC.format(w="after no fall: industry-adjusted return over the 63 sessions "
      "before the notice at or above 0"))  # fmt: skip
def fl34_pre_up(p, c):
    return _fl34_decay(p, c, 42, which="pre_up")


@_a34("__re_dn", _DC.format(w="that fell on the notice day: industry-adjusted return from the "
      "close before to 15:30 of the known day below 0"))  # fmt: skip
def fl34_re_dn(p, c):
    return _fl34_decay(p, c, 42, which="re_dn")


@_a34("__re_up", _DC.format(w="that did not fall on the notice day: industry-adjusted return "
      "from the close before to 15:30 of the known day at or above 0"))  # fmt: skip
def fl34_re_up(p, c):
    return _fl34_decay(p, c, 42, which="re_up")


@_a34("__bin21", _DBIN.format(w="t-20 .. t (held 21 sessions: the short-hold reading)"))
def fl34_bin21(p, c):
    return _fl34_box(p, c, 0, 21, binary=True, wq=1.0)


# =========================================================================== FL49
# FL49 ``shelf_runup_hazard``: a firm with a fresh, unused non-automatic shelf holds an option
# to issue and exercises it after a run-up; (open shelf, run-up) predicts an offering and weak
# returns after it. Report: docs/alpha_research/reports/filings_events/FL49.md.
#
# Data: events.parquet rows (per security, dated at ``known``: public by 15:30 of that
# session), read only up to min(panel end, ``_LAST``). The one table-built input is the
# ``ctx.get`` key ``r2fl49_ev`` (float32, (T, N)): per security and ``known`` row a bit code,
# 1 = an original non-automatic shelf (S-3, F-3), 2 = an original automatic shelf (S-3ASR,
# F-3ASR), 4 = an offering prospectus (``offering``: 424B2 / 424B4 / 424B5) outside a bank's
# note programme, 8 = one of those on form 424B4 / 424B5, 16 = a resale prospectus (424B7).
# Amendments (S-3/A, ...) are left out.
#
# Construction (catalogue): Open(i, t) = the firm's latest non-automatic shelf was known on
# rows t-251 .. t and no offering is known on a row from that shelf's row to t. U = z (members,
# winsorised at +-3) of the industry-adjusted log return over rows t-63 .. t-1 (closes through
# t-1; decision 1). Score = -Open x max(U, 0); others 0, sessions with no live name NaN.
# Look-back (decision 12): the shelf window is 252 rows; automatic shelves "filed in the prior
# 1,095 days" are 755 rows; the known-issuer window 756 rows; run-ups at most 126 rows (+1):
# all within 1,008.

_FL49 = "r2_fl49_shelf_runup_hazard"
_FL49_NA, _FL49_AUTO, _FL49_OFF, _FL49_EQ, _FL49_RESALE = 1, 2, 4, 8, 16
_FL49_DATA: dict[tuple, np.ndarray] = {}


def _fl49_load(p) -> np.ndarray:
    """(T, N) float32 bit code of the shelf and offering filings known on each row."""
    key = _panel_key(p)
    if key in _FL49_DATA:
        return _FL49_DATA[key]
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    ev = (
        pl.scan_parquet(_EVENTS)
        .filter(
            pl.col("event_type").is_in(["shelf_registration", "offering", "resale_offering"])
            & ~pl.col("amendment").fill_null(False)
            & ~pl.col("note_program").fill_null(False)
            & (pl.col("known") <= end)
        )
        .select("security_id", "event_type", "form", "accn", "known")
        .unique(["security_id", "accn", "event_type"])
        .collect()
    )
    et, form = ev["event_type"].to_numpy(), ev["form"].to_numpy()
    code = np.zeros(len(ev), dtype=np.int64)
    shelf = et == "shelf_registration"
    code[shelf & np.isin(form, ["S-3", "F-3"])] = _FL49_NA
    code[shelf & np.isin(form, ["S-3ASR", "F-3ASR"])] = _FL49_AUTO
    off = et == "offering"
    code[off] = _FL49_OFF
    code[off & np.isin(form, ["424B4", "424B5"])] |= _FL49_EQ
    code[et == "resale_offering"] = _FL49_RESALE
    r = _rows(p, ev["known"].to_numpy())
    col = _cols(p, ev["security_id"].to_list())
    ok = (r < p.T) & (col >= 0) & (code > 0)
    out = np.zeros((p.T, p.N), dtype=np.int64)
    np.bitwise_or.at(out, (r[ok], col[ok]), code[ok])
    out = out.astype(np.float32)
    _FL49_DATA[key] = out
    return out


def _fl49_code(p, c) -> np.ndarray:
    return np.nan_to_num(c.get("r2fl49_ev", lambda: _fl49_load(p))).astype(np.int64)


def _fl49_last(p, c, bits: int, w: int) -> np.ndarray:
    """(T, N) float32: the row of the latest filing with a bit in ``bits`` on rows t-w+1 .. t
    (NaN when there is none; reads only those rows)."""

    def f():
        rows = np.arange(p.T, dtype=np.float32)[:, None]
        on = (_fl49_code(p, c) & bits) > 0
        return ops.ffill(np.where(on, rows, np.float32(np.nan)), limit=w - 1).astype(np.float32)

    return c.get(f"r2fl49_last_{bits}_{w}", f)


def _fl49_open(p, c, kind: str = "na", w: int = 252) -> np.ndarray:
    """Bool (T, N): an open shelf. "na": the latest non-automatic shelf known on rows
    t-w+1 .. t with no offering known on a row from its row to t. "auto": the same for
    automatic shelves within 755 rows (1,095 calendar days). "any": either. "none": no
    shelf of either kind open (the placebo's set)."""

    def f():
        def one(bits, ww):
            ls = _fl49_last(p, c, bits, ww)
            lo = _fl49_last(p, c, _FL49_OFF, ww)
            return np.isfinite(ls) & ~(lo >= ls)

        if kind == "na":
            return one(_FL49_NA, w)
        if kind == "auto":
            return one(_FL49_AUTO, 755)
        o = one(_FL49_NA, w) | one(_FL49_AUTO, 755)
        return o if kind == "any" else ~o

    return c.get(f"r2fl49_open_{kind}_{w}", f)


def _fl49_u(p, c, w: int = 63) -> np.ndarray:
    """U: z over the universe (clipped at +-3) of the industry-adjusted log return over rows
    t-w .. t-1 (closes through t-1); NaN with fewer than 2/3 of the w returns."""

    def f():
        rel = c.rel_lr
        s = _lagsum(np.nan_to_num(rel), 1, w)
        n = _lagsum(np.isfinite(rel).astype(np.float32), 1, w)
        s = np.where(n >= (2 * w) // 3, s, np.nan).astype(np.float32)
        return ops.cs_zscore(s, c.univ, clip=3.0)

    return c.get(f"r2fl49_u_{w}", f)


def _fl49_finish(p, s: np.ndarray) -> np.ndarray:
    """Exact zeros; NaN rows where no member has a live (non-zero) score."""
    s = np.where(np.abs(s) < 1e-7, 0.0, s).astype(np.float32)
    live = np.isfinite(s) & (s != 0) & p.member
    s[~live.any(axis=1)] = np.nan
    return s


def _fl49_score(p, c, w: int = 63, kind: str = "na", sw: int = 252, form: str = "pos",
                known: float = 1.0) -> np.ndarray:  # fmt: skip
    """-Open x f(U): ``form`` "pos" max(U, 0), "top" 1 for U in the universe's top fifth,
    "one" 1 (the open flag alone). ``known``: multiplier for firms with an offering on rows
    t-755 .. t (a known issuer)."""
    u = _fl49_u(p, c, w)
    if form == "pos":
        x = np.maximum(u, 0)
    elif form == "top":
        x = (ops.cs_rank(u, c.univ) >= 0.3).astype(np.float32)
        x = np.where(np.isfinite(u), x, np.nan)
    else:
        x = np.where(np.isfinite(u), np.float32(1), np.nan)
    s = np.where(_fl49_open(p, c, kind, sw), -x, np.where(np.isfinite(u), 0.0, np.nan))
    if known != 1.0:
        k = np.isfinite(_fl49_last(p, c, _FL49_OFF, 756))
        s = np.where(k, s * np.float32(known), s)
    return _fl49_finish(p, s.astype(np.float32))


_D49 = (
    "FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic "
    "shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering "
    "prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the "
    "industry-adjusted log return over the {w} sessions to t-1; others 0, sessions with no "
    "live name NaN"
)


def _a49(suffix: str, desc: str, **kw):
    return alpha(f"{_FL49}{suffix}", FAMILY, "FL49", desc, horizon="1-3m", **kw)


@_a49("", _D49.format(w=63))
def fl49_main(p, c):
    return _fl49_score(p, c, 63)


@_a49("__u21", _D49.format(w=21))
def fl49_u21(p, c):
    return _fl49_score(p, c, 21)


@_a49("__u126", _D49.format(w=126))
def fl49_u126(p, c):
    return _fl49_score(p, c, 126)


@_a49("__auto", _D49.format(w=63) + "; automatic shelves (S-3ASR, F-3ASR) filed in the last "
      "1,095 days (755 sessions) with no offering since also count as open")  # fmt: skip
def fl49_auto(p, c):
    return _fl49_score(p, c, 63, kind="any")


@_a49("__known", _D49.format(w=63) + "; x 1.5 for a known issuer (an offering in the last 756 "
      "sessions)")  # fmt: skip
def fl49_known(p, c):
    return _fl49_score(p, c, 63, known=1.5)


@_a49("__top", _D49.format(w=63).replace("max(U, 0)", "1[U in the top fifth]"))
def fl49_top(p, c):
    return _fl49_score(p, c, 63, form="top")


@_a49("__z", _D49.format(w=63) + "; z transform (the run-up sizes the short)", transform="z")
def fl49_z(p, c):
    return _fl49_score(p, c, 63)


@_a49("__open", "FL49 decomposition, the open shelf alone: -Open (the firm's latest "
      "non-automatic shelf known in the last 252 sessions, no offering since), whatever the "
      "run-up; others 0")  # fmt: skip
def fl49_open(p, c):
    return _fl49_score(p, c, 63, form="one")


@_a49("__gated", _D49.format(w=63) + "; ranked only among names with an open shelf (others "
      "neutral)", gated=True)  # fmt: skip
def fl49_gated(p, c):
    return ops.gate(_fl49_score(p, c, 63), _fl49_open(p, c, "na"))


@_a49("__small", _D49.format(w=63) + "; the less liquid half only (63-session dollar-volume "
      "rank through t-1; others neutral)", gated=True)  # fmt: skip
def fl49_small(p, c):
    return ops.gate(_fl49_score(p, c, 63), ops.delay(c.liq_rank(63), 1) < 0)


_FL49_SIC = (28, 36, 38, 73)


@_a49("__sic", _D49.format(w=63) + "; SIC 28, 36, 38 and 73 only (others neutral)",
      gated=True)  # fmt: skip
def fl49_sic(p, c):
    return ops.gate(_fl49_score(p, c, 63), np.isin(c.sic, _FL49_SIC))


@_a49("__ctrl_placebo", "FL49 placebo control: minus max(U, 0) for firms with no open shelf "
      "of either kind (no unused non-automatic shelf from the last 252 sessions, no unused "
      "automatic shelf from the last 1,095 days); U as in the main (63 sessions to t-1); "
      "others 0")  # fmt: skip
def fl49_ctrl_placebo(p, c):
    u = _fl49_u(p, c, 63)
    s = np.where(_fl49_open(p, c, "none"), -np.maximum(u, 0), np.where(np.isfinite(u), 0.0,
                 np.nan))  # fmt: skip
    return _fl49_finish(p, s.astype(np.float32))


@_a49("__ctrl_mom3", "FL49 control: 3-month industry-adjusted momentum, U (z of the "
      "industry-adjusted log return over the 63 sessions to t-1), every name")  # fmt: skip
def fl49_ctrl_mom3(p, c):
    return _fl49_u(p, c, 63)


@_a49("__ctrl_runway", "FL49 control, the old dx_runway_offering_risk form: minus 1 / max("
      "runway, 0.25) x (1 + rank of the 63-session return to t-1) for firms with a cash runway "
      "under 5 quarters (cash over minus TTM free cash flow / 4, fundamentals as of t-1), a "
      "shelf of any kind filed in the last 755 sessions and no 424B4/424B5 in the last 60; "
      "others 0")  # fmt: skip
def fl49_ctrl_runway(p, c):
    cash = ops.delay(c.fund("cash"), 1)
    fcf = ops.delay(c.fund("cfo_ttm") - np.nan_to_num(c.fund("capex_ttm")), 1)
    burn = -fcf / 4.0
    with np.errstate(divide="ignore", invalid="ignore"):
        rw = np.where(burn > 0, np.maximum(cash, 0) / burn, np.inf)
    rw = np.where(np.isfinite(cash) & np.isfinite(fcf), rw, np.nan)
    shelf = np.isfinite(_fl49_last(p, c, _FL49_NA | _FL49_AUTO, 755))
    recent = np.isfinite(_fl49_last(p, c, _FL49_EQ, 60))
    run = _lagsum(np.nan_to_num(c.lr), 1, 63)
    run = ops.cs_rank(np.where(np.isfinite(ops.delay(c.lr, 1)), run, np.nan), c.univ) + 0.5
    with np.errstate(invalid="ignore"):
        active = (rw < 5) & shelf & ~recent
        s = -(1.0 / np.maximum(rw, 0.25)) * (1.0 + np.nan_to_num(run))
    s = np.where(c.univ, np.where(active, s, 0.0), np.nan)
    return _fl49_finish(p, s.astype(np.float32))


# ---- FL49, second batch (after the first: the open-shelf flag alone earns what the main earns
# (``__open`` 0.43 at h0 against 0.44) and the run-up adds nothing among open names (``__gated``
# -0.10). The ex event study (forward industry-adjusted returns of universe names) puts the
# underperformance in the non-automatic shelf filers themselves, used or not: -460 bp over 63
# sessions and -861 bp over 126 after the shelf; firms that already sold from it drift as much
# (-420 / -884 bp), and offerings out of an open shelf drift -512 / -1,163 bp; automatic
# shelves and firms without a shelf drift up. Here: the shelf filer, used or not, over hold
# windows the event study supports; after the offering; the freshness decay; controls)


def _fl49_shelf(p, c, w: int = 252, bits: int = _FL49_NA, lo: int = 0) -> np.ndarray:
    """-1 for a firm with a filing in ``bits`` known on rows t-w+1 .. t-lo (others 0, NaN
    without a run-up value, sessions with none NaN)."""
    u = _fl49_u(p, c, 63)
    on = _lagsum(((_fl49_code(p, c) & bits) > 0).astype(np.float32), lo, w - 1) > 0
    s = np.where(np.isfinite(u), np.where(on, np.float32(-1), np.float32(0)), np.nan)
    return _fl49_finish(p, s.astype(np.float32))


_DSH = (
    "FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) "
    "known in the last {w} sessions, whether or not it has sold from it since; others 0, "
    "sessions with none NaN"
)


@_a49("__shelf252", _DSH.format(w=252))
def fl49_shelf252(p, c):
    return _fl49_shelf(p, c, 252)


@_a49("__shelf126", _DSH.format(w=126))
def fl49_shelf126(p, c):
    return _fl49_shelf(p, c, 126)


@_a49("__shelf63", _DSH.format(w=63) + " (the short-hold reading)")
def fl49_shelf63(p, c):
    return _fl49_shelf(p, c, 63)


@_a49("__shelf504", _DSH.format(w=504) + " (the long-hold reading)")
def fl49_shelf504(p, c):
    return _fl49_shelf(p, c, 504)


@_a49("__shelf252_vol", _DSH.format(w=252) + "; risk-equalised sizing (scale vol)", scale="vol")
def fl49_shelf252_vol(p, c):
    return _fl49_shelf(p, c, 252)


@_a49("__shelf_dec", "FL49 shelf filer, freshness-weighted: minus the sum over the firm's "
      "non-automatic shelves known in the last 252 sessions of 0.5^(age / 63) (kernel cut at "
      "252); z transform, so fresh shelves are shorted harder", transform="z")  # fmt: skip
def fl49_shelf_dec(p, c):
    u = _fl49_u(p, c, 63)
    x = ((_fl49_code(p, c) & _FL49_NA) > 0).astype(np.float32)
    s = -c.get("r2fl49_dec63", lambda: _ewsum_cut(x, 63, 252))
    return _fl49_finish(p, np.where(np.isfinite(u), s, np.nan).astype(np.float32))


@_a49("__post126", "FL49 after the takedown: -1 for 126 sessions from an offering prospectus "
      "(424B2/4/5, no note programmes, known by 15:30) by a firm whose non-automatic shelf "
      "was open (known in the 252 sessions before, unused) the session before; others 0, "
      "sessions with none NaN")  # fmt: skip
def fl49_post126(p, c):
    def f():
        off = (_fl49_code(p, c) & _FL49_OFF) > 0
        was = ops.delay(_fl49_open(p, c, "na").astype(np.float32), 1) > 0
        return (off & was).astype(np.float32)

    x = c.get("r2fl49_takedown", f)
    u = _fl49_u(p, c, 63)
    on = _lagsum(x, 0, 125) > 0
    s = np.where(np.isfinite(u), np.where(on, np.float32(-1), np.float32(0)), np.nan)
    return _fl49_finish(p, s.astype(np.float32))


@_a49("__ctrl_auto252", "FL49 control, automatic shelves: -1 for a firm with an automatic "
      "shelf (S-3ASR, F-3ASR, known by 15:30) known in the last 252 sessions; others 0, "
      "sessions with none NaN")  # fmt: skip
def fl49_ctrl_auto252(p, c):
    return _fl49_shelf(p, c, 252, bits=_FL49_AUTO)


# ---- FL49, third batch (after the second: the shelf filer, used or not, held 252 sessions
# earns 0.80 at h0 (risk-sized 0.93), but 126 and 504 give 0.40 and 0.49: check the plateau
# between them, a delayed entry, the used / unused split, the run-up on this base and the
# less liquid half)


@_a49("__shelf189", _DSH.format(w=189))
def fl49_shelf189(p, c):
    return _fl49_shelf(p, c, 189)


@_a49("__shelf378", _DSH.format(w=378))
def fl49_shelf378(p, c):
    return _fl49_shelf(p, c, 378)


@_a49("__shelf252_skip21", _DSH.format(w=252).replace("known in the last 252 sessions",
      "known on rows t-251 .. t-21 (entered 21 sessions after the shelf)"))  # fmt: skip
def fl49_shelf252_skip21(p, c):
    return _fl49_shelf(p, c, 252, lo=21)


@_a49("__shelf252_used", "FL49 used shelves: -1 for a firm whose latest non-automatic shelf "
      "(known in the last 252 sessions) has an offering prospectus known since (the "
      "complement of the open flag among shelf filers); others 0, sessions with none NaN")  # fmt: skip
def fl49_shelf252_used(p, c):
    u = _fl49_u(p, c, 63)
    on = np.isfinite(_fl49_last(p, c, _FL49_NA, 252)) & ~_fl49_open(p, c, "na")
    s = np.where(np.isfinite(u), np.where(on, np.float32(-1), np.float32(0)), np.nan)
    return _fl49_finish(p, s.astype(np.float32))


@_a49("__shelf252_u", _DSH.format(w=252).replace("-1 for", "-(1 + max(U, 0)) for") + "; U as "
      "in the main (z of the 63-session industry-adjusted return to t-1): the run-up orders "
      "the shelf filers")  # fmt: skip
def fl49_shelf252_u(p, c):
    s = _fl49_shelf(p, c, 252)
    return (s * (1 + np.maximum(_fl49_u(p, c, 63), 0))).astype(np.float32)


@_a49("__shelf252_small", _DSH.format(w=252) + "; the less liquid half only (63-session "
      "dollar-volume rank through t-1; others neutral)", gated=True)  # fmt: skip
def fl49_shelf252_small(p, c):
    return ops.gate(_fl49_shelf(p, c, 252), ops.delay(c.liq_rank(63), 1) < 0)


# =========================================================================== FL73
# FL73 ``surprisal_warning_score``: warning filings arrive one at a time and each is shrugged
# off; their accumulation is the signal, and a rare warning counts for more than a common one.
# Report: docs/alpha_research/reports/filings_events/FL73.md.
#
# Data (read only up to min(panel end, ``_LAST``), from the panel's first session):
# - events.parquet, original filings only: 8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05;
#   NT 10-K / NT 10-Q (``late_filing``); 10-Q/A (``periodic_amendment``);
# - filings.parquet, original 8-Ks (CIK -> security via ``veyra.sec.insider.with_security``):
#   late 8-Ks (FL24's event: business days from ``report`` to ``filed`` > 4, with an item in
#   sections 1-5 other than 5.07), standalone 5.02 filings (FL1: item set holds 5.02 and is a
#   subset of {5.02, 7.01, 8.01, 9.01}), and the 2.02 and 5.07 days for FL1's EA / AM filters.
# The one table-built input is the ``ctx.get`` key ``r2fl73_ev`` (float32, (T, N)): per
# security and ``known`` row a bit code of the kinds known that session (``_FL73_BIT``).
#
# Construction (catalogue; e = an event, t0 = its ``known`` row, member on t0):
# - each kind deduplicated within 5 sessions (the first counts); a 5.02 burst (``b502``) is the
#   first session on which a firm has two or more FL1 events in the last 42 sessions, an FL1
#   event being a standalone 5.02 that is not EA (no 2.02 8-K on rows t0-1 .. t0) and not AM (no
#   5.07 on rows t0-5 .. t0): backward-only versions of the catalogue's +-1 / +-5 windows.
# - rarity p_k(t) = share of member firm-years with at least one event of kind k, over four
#   firm-"years" of L_k rows on rows t-4 L_k .. t-1 (re-estimated every session; the
#   catalogue's January re-estimate on all earlier years would read past the 4-year cap of
#   decision 12, which also rules out expanding windows); p_k = (n_k + 0.5) / (n + 1).
#   w_k(t) = -ln p_k(t), applied at t to every live event of kind k.
# - score(t) = -sum_k w_k(t) sum_e 0.5^((t - t0)/h) for t >= t0 (traded from the close of t0),
#   kernel cut after C_k rows (rows t-C_k+1 .. t). Names with no live event 0; a session with
#   no live event anywhere NaN for every name.
# Look-back (decision 12): an event day on row u reads rows back to u - pre_k (pre 5 for the
# 5-session dedup; 56 for a burst: 42-row count, burst start, FL1 dedup and AM window). So
# C_k = 1,008 - pre_k (1,003; 952 for bursts) and L_k = (1,008 - pre_k) // 4 (250; 238):
# every read stays within rows t-1008 .. t.

_FL73 = "r2_fl73_surprisal_warning_score"
_FL73_BIT = {
    "nt": 0, "402": 1, "401": 2, "204": 3, "206": 4, "301": 5, "504": 6, "505": 7, "qa": 8,
    "late8k": 9, "s502": 10, "202": 11, "507": 12,
}  # fmt: skip
_FL73_CLASSIC = ("nt", "402", "401", "204", "206", "301", "504", "505", "qa")
_FL73_FULL = (*_FL73_CLASSIC, "late8k", "b502")
_FL73_8K = {
    "8k_4.02": "402", "8k_4.01": "401", "8k_2.04": "204", "8k_2.06": "206", "8k_3.01": "301",
    "8k_5.04": "504", "8k_5.05": "505",
}  # fmt: skip
_FL73_CUT, _FL73_BW = 1008, 42
_FL73_PRE = {"b502": 56}  # rows an event day reads before itself (default 5)
_FL73_DATA: dict[tuple, np.ndarray] = {}


def _fl73_load(p) -> np.ndarray:
    """(T, N) float32 bit code of the kinds known on each row (see the header)."""
    key = _panel_key(p)
    if key in _FL73_DATA:
        return _FL73_DATA[key]
    from veyra.sec import filings as sec_filings
    from veyra.sec.events import known_expr
    from veyra.sec.insider import with_security

    d0 = p.dates[0].astype("datetime64[D]").item()
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    kind = (
        pl.when(pl.col("event_type").is_in(list(_FL73_8K)))
        .then(pl.col("event_type").replace_strict(_FL73_8K, default=None))
        .when((pl.col("event_type") == "late_filing") & pl.col("form").is_in(["NT 10-K", "NT 10-Q"]))
        .then(pl.lit("nt"))
        .when((pl.col("event_type") == "periodic_amendment") & (pl.col("form") == "10-Q/A"))
        .then(pl.lit("qa"))
        .otherwise(pl.lit(None))
    )  # fmt: skip
    ev = (
        pl.scan_parquet(_EVENTS)
        .filter(
            pl.col("event_type").is_in([*_FL73_8K, "late_filing", "periodic_amendment"])
            & ~pl.col("amendment").fill_null(False)
            & (pl.col("known") >= d0)
            & (pl.col("known") <= end)
        )  # fmt: skip
        .select("security_id", "event_type", "form", "accn", "known")
        .collect()
        .with_columns(kind.alias("kind"))
        .filter(pl.col("kind").is_not_null())
        .select("security_id", "known", pl.col("kind").replace_strict(_FL73_BIT).alias("b"))
    )
    f = (
        sec_filings.load(per_cik=True, columns=["cik", "accn", "filed", "accepted", "form",
                                                "items", "report"])
        .filter((pl.col("form") == "8-K") & (pl.col("filed") <= end)
                & (pl.col("filed") >= d0 - _dt.timedelta(days=10)))
        .with_columns(known_expr().alias("known"))
        .filter((pl.col("known") >= d0) & (pl.col("known") <= end))
        .rename({"cik": "issuer_cik"})
    )  # fmt: skip
    f = with_security(f).unique(["security_id", "accn"])
    its = pl.col("items").fill_null("").str.split(",").list.eval(pl.element().str.strip_chars())
    f = f.with_columns(its.alias("it"))
    mand = (
        pl.col("it")
        .list.eval(pl.element().str.contains(r"^[1-5]\.\d\d$") & (pl.element() != "5.07"))
        .list.any()
    )
    rep = f["report"].to_numpy().astype("datetime64[D]")
    fil = f["filed"].to_numpy().astype("datetime64[D]")
    ok = ~np.isnat(rep) & (rep <= fil)
    g = np.zeros(len(f), dtype=np.int64)
    g[ok] = np.busday_count(rep[ok], fil[ok])
    f = f.with_columns(pl.Series("g", g), pl.Series("gok", ok))
    allowed = ["5.02", "7.01", "8.01", "9.01"]
    s502 = pl.col("it").list.contains("5.02") & (
        pl.col("it").list.eval(pl.element().is_in(allowed)).list.all()
    )
    rows = pl.concat([
        ev,
        f.filter(pl.col("gok") & (pl.col("g") > 4) & mand)
        .select("security_id", "known", pl.lit(_FL73_BIT["late8k"]).alias("b")),
        f.filter(s502).select("security_id", "known", pl.lit(_FL73_BIT["s502"]).alias("b")),
        f.filter(pl.col("it").list.contains("2.02"))
        .select("security_id", "known", pl.lit(_FL73_BIT["202"]).alias("b")),
        f.filter(pl.col("it").list.contains("5.07"))
        .select("security_id", "known", pl.lit(_FL73_BIT["507"]).alias("b")),
    ], how="vertical_relaxed").unique()  # fmt: skip
    g2 = rows.group_by("security_id", "known").agg(
        pl.lit(2, pl.Int64).pow(pl.col("b").cast(pl.Int64)).sum().alias("m")
    )
    r = _rows(p, g2["known"].to_numpy())
    col = _cols(p, g2["security_id"].to_list())
    ok = (r < p.T) & (col >= 0)
    out = np.zeros((p.T, p.N), dtype=np.int64)
    np.bitwise_or.at(out, (r[ok], col[ok]), g2["m"].to_numpy().astype(np.int64)[ok])
    out = out.astype(np.float32)
    _FL73_DATA[key] = out
    return out


def _fl73_code(p, c) -> np.ndarray:
    """(T, N) int32 bit code."""
    return c.get(
        "r2fl73_code",
        lambda: np.clip(np.nan_to_num(c.get("r2fl73_ev", lambda: _fl73_load(p))), 0, 2**30)
        .astype(np.int32),
    )  # fmt: skip


def _fl73_on(p, c, k: str) -> np.ndarray:
    """(T, N) float32 0/1: a raw filing of kind ``k`` known on the row (member or not)."""
    return ((_fl73_code(p, c) >> _FL73_BIT[k]) & 1).astype(np.float32)


def _fl73_days(p, c, k: str) -> np.ndarray:
    """(T, N) bool event days of kind ``k`` (member on t0, deduplicated within 5 sessions);
    ``b502`` = the first session of a 5.02 burst (see the header)."""

    def f():
        if k == "b502":
            am = _lagsum(_fl73_on(p, c, "507"), 0, 5) > 0
            ea = _lagsum(_fl73_on(p, c, "202"), 0, 1) > 0
            fl1 = np.where(am | ea, 0.0, _fl73_on(p, c, "s502")).astype(np.float32)
            fl1 = _first_in(fl1).astype(np.float32)
            b = _lagsum(fl1, 0, _FL73_BW - 1) >= 2
            prev = np.zeros_like(b)
            prev[1:] = b[:-1]
            e = b & ~prev
        else:
            e = _first_in(_fl73_on(p, c, k))
        return e & p.member

    return c.get(f"r2fl73_d_{k}", f)


def _fl73_cut(k: str, cut: int) -> int:
    """Kernel length of kind ``k`` (at most 1,008 - pre_k: every read within 1,008 rows)."""
    return min(cut, _FL73_CUT - _FL73_PRE.get(k, 5))


def _fl73_p(p, c, k: str, blocks: int = 4, blen: int = 0) -> np.ndarray:
    """(T,) float64 rarity p_k(t): share of member firm-blocks (``blocks`` blocks of ``blen``
    rows on rows t-blocks*blen .. t-1) with at least one event of kind ``k``. ``blen`` 0:
    (1,008 - pre_k) // blocks."""
    blen = blen or (_FL73_CUT - _FL73_PRE.get(k, 5)) // blocks

    def den():
        m = p.member.astype(np.float32)
        out = np.zeros(p.T)
        for j in range(blocks):
            out += (_lagsum(m, blen * j + 1, blen * (j + 1)) > 0).sum(axis=1)
        return out

    def f():
        e = _fl73_days(p, c, k).astype(np.float32)
        num = np.zeros(p.T)
        for j in range(blocks):
            num += (_lagsum(e, blen * j + 1, blen * (j + 1)) > 0).sum(axis=1)
        d = c.get(f"r2fl73_den_{blocks}_{blen}", den)
        return (num + 0.5) / (d + 1.0)

    return c.get(f"r2fl73_p_{k}_{blocks}_{blen}", f)


def _fl73_finish(p, s: np.ndarray) -> np.ndarray:
    """Exact zeros; NaN rows where no member has a live (non-zero) score."""
    s = np.where(np.abs(s) < 1e-7, 0.0, s).astype(np.float32)
    live = (s != 0) & p.member
    s[~live.any(axis=1)] = np.nan
    return s


def _fl73_score(p, c, kinds=_FL73_FULL, hl: float = 126, weights: str = "rarity",
                cut: int = _FL73_CUT, blocks: int = 4, blen: int = 0) -> np.ndarray:  # fmt: skip
    """-sum_k w_k(t) x sum_e 0.5^((t - t0)/hl), kernel cut after ``cut`` rows. ``weights``:
    "rarity" (-ln p_k), "eq" (1), "sqrt" (sqrt(-ln p_k))."""
    s = np.zeros((p.T, p.N), dtype=np.float32)
    for k in kinds:
        d = _ewsum_cut(_fl73_days(p, c, k).astype(np.float32), hl, _fl73_cut(k, cut))
        if weights == "eq":
            w = np.ones(p.T)
        else:
            w = -np.log(_fl73_p(p, c, k, blocks, blen))
            if weights == "sqrt":
                w = np.sqrt(w)
        s += w.astype(np.float32)[:, None] * d
    return _fl73_finish(p, -s)


def _fl73_breadth(p, c, kinds=_FL73_FULL, w: int = 252) -> np.ndarray:
    """(T, N) float32: number of distinct kinds with an event on rows t-w+1 .. t."""
    out = np.zeros((p.T, p.N), dtype=np.float32)
    for k in kinds:
        out += _lagsum(_fl73_days(p, c, k).astype(np.float32), 0, w - 1) > 0
    return out


_D73 = (
    "FL73 surprisal warning score: minus the sum over the firm's warning events (8-K items "
    "4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts; "
    "known by 15:30, member on the known day, same kind within 5 sessions counted once) of "
    "w_k x 0.5^((t - t0)/h), w_k = -ln(share of member firm-years with an event of kind k over "
    "the prior four years), kernel cut at 1,003 sessions (952 for bursts); others 0"
)
_D73C = _D73.replace("; late 8-Ks; 5.02 bursts", " (the classic set)")


def _a73(suffix: str, desc: str, **kw):
    return alpha(f"{_FL73}{suffix}", FAMILY, "FL73", desc, horizon="3-12m", **kw)


@_a73("", _D73 + "; half-life 126 sessions")
def fl73_main(p, c):
    return _fl73_score(p, c)


@_a73("__classic", _D73C + "; half-life 126 sessions")
def fl73_classic(p, c):
    return _fl73_score(p, c, _FL73_CLASSIC)


@_a73("__eq", _D73.replace("w_k x ", "") + "; equal weights; half-life 126 sessions")
def fl73_eq(p, c):
    return _fl73_score(p, c, weights="eq")


@_a73("__hl63", _D73 + "; half-life 63 sessions")
def fl73_hl63(p, c):
    return _fl73_score(p, c, hl=63)


@_a73("__hl252", _D73 + "; half-life 252 sessions")
def fl73_hl252(p, c):
    return _fl73_score(p, c, hl=252)


@_a73("__z", _D73 + "; half-life 126 sessions; z transform (the weights size the bets)",
      transform="z")  # fmt: skip
def fl73_z(p, c):
    return _fl73_score(p, c)


@_a73("__breadth", "FL73 breadth: minus the number of distinct warning kinds (the full set of "
      "the main) with an event known on rows t-251 .. t; others 0")  # fmt: skip
def fl73_breadth(p, c):
    return _fl73_finish(p, -_fl73_breadth(p, c))


@_a73("__classic_eq", _D73C.replace("w_k x ", "") + "; equal weights; half-life 126 sessions")
def fl73_classic_eq(p, c):
    return _fl73_score(p, c, _FL73_CLASSIC, weights="eq")


@_a73("__hl21", _D73 + "; half-life 21 sessions (short-hold reading)")
def fl73_hl21(p, c):
    return _fl73_score(p, c, hl=21)


@_a73("__hl42", _D73 + "; half-life 42 sessions")
def fl73_hl42(p, c):
    return _fl73_score(p, c, hl=42)


@_a73("__small", _D73 + "; half-life 126 sessions; the less liquid half only (ranks 1,001-2,000 "
      "by 63-session dollar volume through t-1; others neutral)", gated=True)  # fmt: skip
def fl73_small(p, c):
    return ops.gate(_fl73_score(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_a73("__large", _D73 + "; half-life 126 sessions; the more liquid half only (ranks 1-1,000 by "
      "63-session dollar volume through t-1; others neutral)", gated=True)  # fmt: skip
def fl73_large(p, c):
    return ops.gate(_fl73_score(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


# ---- FL73 doubt tests (catalogue): each kind alone, and the breadth buckets

_DONE = (
    "FL73 single component {k}: minus the sum over the firm's {what} events (known by 15:30, "
    "member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel "
    "cut at {cut} sessions; others 0, sessions with none NaN"
)
_FL73_WHAT = {
    "nt": "NT 10-K / NT 10-Q", "402": "8-K item 4.02", "401": "8-K item 4.01",
    "204": "8-K item 2.04", "206": "8-K item 2.06", "301": "8-K item 3.01",
    "504": "8-K item 5.04", "505": "8-K item 5.05", "qa": "10-Q/A",
    "late8k": "late 8-K (FL24)", "b502": "5.02 burst (two FL1 events in 42 sessions)",
}  # fmt: skip


def _fl73_only(k: str):
    desc = _DONE.format(k=k, what=_FL73_WHAT[k], cut=f"{_fl73_cut(k, _FL73_CUT):,}")

    @_a73(f"__only_{k}", desc)
    def f(p, c):
        return _fl73_score(p, c, (k,), weights="eq")

    f.__name__ = f"fl73_only_{k}"
    return f


for _k in _FL73_FULL:
    _fl73_only(_k)


_DBRD = (
    "FL73 breadth bucket: -1 for a firm with exactly {n} distinct warning kinds (the full set of "
    "the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN"
)


@_a73("__brd1", _DBRD.format(n=1))
def fl73_brd1(p, c):
    return _fl73_finish(p, -(_fl73_breadth(p, c) == 1).astype(np.float32))


@_a73("__brd2", _DBRD.format(n=2))
def fl73_brd2(p, c):
    return _fl73_finish(p, -(_fl73_breadth(p, c) == 2).astype(np.float32))


@_a73("__brd3p", _DBRD.format(n="3 or more").replace("exactly ", ""))
def fl73_brd3p(p, c):
    return _fl73_finish(p, -(_fl73_breadth(p, c) >= 3).astype(np.float32))


# ---- FL73, second batch (after the first: under the rank transform about 76% of members
# carry a non-zero score and the rarity weights change nothing (``__eq`` 0.44 = main 0.43);
# the z transform, which lets the heavily warned names carry the large shorts, gives 0.66. So
# the weight tests (rarity vs equal, classic vs full, half-life, size halves) are repeated
# under z)

_DZ = "; z transform (the weights size the bets)"


@_a73("__z_eq", _D73.replace("w_k x ", "") + "; equal weights; half-life 126 sessions" + _DZ,
      transform="z")  # fmt: skip
def fl73_z_eq(p, c):
    return _fl73_score(p, c, weights="eq")


@_a73("__z_sqrt", _D73.replace("w_k x ", "sqrt(w_k) x ") + "; half-life 126 sessions" + _DZ,
      transform="z")  # fmt: skip
def fl73_z_sqrt(p, c):
    return _fl73_score(p, c, weights="sqrt")


@_a73("__z_classic", _D73C + "; half-life 126 sessions" + _DZ, transform="z")
def fl73_z_classic(p, c):
    return _fl73_score(p, c, _FL73_CLASSIC)


@_a73("__z_classic_eq", _D73C.replace("w_k x ", "") + "; equal weights; half-life 126 "
      "sessions" + _DZ, transform="z")  # fmt: skip
def fl73_z_classic_eq(p, c):
    return _fl73_score(p, c, _FL73_CLASSIC, weights="eq")


@_a73("__z_hl21", _D73 + "; half-life 21 sessions (short-hold reading)" + _DZ, transform="z")
def fl73_z_hl21(p, c):
    return _fl73_score(p, c, hl=21)


@_a73("__z_hl63", _D73 + "; half-life 63 sessions" + _DZ, transform="z")
def fl73_z_hl63(p, c):
    return _fl73_score(p, c, hl=63)


@_a73("__z_hl252", _D73 + "; half-life 252 sessions" + _DZ, transform="z")
def fl73_z_hl252(p, c):
    return _fl73_score(p, c, hl=252)


@_a73("__z_small", _D73 + "; half-life 126 sessions" + _DZ + "; the less liquid half only "
      "(ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral)",
      transform="z", gated=True)  # fmt: skip
def fl73_z_small(p, c):
    return ops.gate(_fl73_score(p, c), ops.delay(c.liq_rank(63), 1) < 0)


@_a73("__z_large", _D73 + "; half-life 126 sessions" + _DZ + "; the more liquid half only "
      "(ranks 1-1,000 by 63-session dollar volume through t-1; others neutral)",
      transform="z", gated=True)  # fmt: skip
def fl73_z_large(p, c):
    return ops.gate(_fl73_score(p, c), ops.delay(c.liq_rank(63), 1) >= 0)


@_a73("__z_breadth", "FL73 breadth: minus the number of distinct warning kinds (the full set "
      "of the main) with an event known on rows t-251 .. t; others 0" + _DZ, transform="z")  # fmt: skip
def fl73_z_breadth(p, c):
    return _fl73_finish(p, -_fl73_breadth(p, c))


# ---- FL73, third batch (after the event study on ex: forward returns are flat for breadth 1
# and 2 and fall only from 3 distinct kinds (-0.8% over 63 sessions, -4.9% over 252); the
# mildest non-zero scores (old single late 8-Ks or bursts) beat the market, so a linear book
# shorts the wrong names; of the components only NT, 4.02 and 3.01 drift down clearly, and
# 10-Q/A alone loses (-0.39). Here: convex and tail forms, and two post-hoc kind sets)


def _fl73_tail(p, s: np.ndarray, top: float) -> np.ndarray:
    """``s`` (<= 0) kept for members in the top ``top`` share of -s on the row (among all
    members), 0 elsewhere."""
    import warnings

    x = np.where(p.member, -s, np.nan)
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        q = np.nanquantile(x, 1 - top, axis=1)
    keep = (x > q[:, None]) & (x > 0)
    return _fl73_finish(p, np.where(keep, s, 0.0).astype(np.float32))


@_a73("__z_sq", _D73.replace("minus the sum", "minus the square of the sum") + "; half-life "
      "126 sessions" + _DZ + " (convex: accumulation counts more than linearly)", transform="z")  # fmt: skip
def fl73_z_sq(p, c):
    s = _fl73_score(p, c)
    return _fl73_finish(p, -(s * s))


@_a73("__z_hl63_sq", _D73.replace("minus the sum", "minus the square of the sum") + "; "
      "half-life 63 sessions" + _DZ + " (convex)", transform="z")  # fmt: skip
def fl73_z_hl63_sq(p, c):
    s = _fl73_score(p, c, hl=63)
    return _fl73_finish(p, -(s * s))


@_a73("__tail10", _D73 + "; half-life 126 sessions; kept only for the top 10% of members by "
      "the weighted sum (others 0)")  # fmt: skip
def fl73_tail10(p, c):
    return _fl73_tail(p, _fl73_score(p, c), 0.10)


@_a73("__z_tail10", _D73 + "; half-life 126 sessions; kept only for the top 10% of members by "
      "the weighted sum (others 0)" + _DZ, transform="z")  # fmt: skip
def fl73_z_tail10(p, c):
    return _fl73_tail(p, _fl73_score(p, c), 0.10)


@_a73("__tail5_hl63", _D73 + "; half-life 63 sessions; kept only for the top 5% of members by "
      "the weighted sum (others 0)")  # fmt: skip
def fl73_tail5_hl63(p, c):
    return _fl73_tail(p, _fl73_score(p, c, hl=63), 0.05)


@_a73("__brd2p", _DBRD.format(n="2 or more").replace("exactly ", ""))
def fl73_brd2p(p, c):
    return _fl73_finish(p, -(_fl73_breadth(p, c) >= 2).astype(np.float32))


_FL73_HARD = ("nt", "402", "301", "401")


@_a73("__z_hard", _D73.replace("(8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT "
      "10-K/10-Q; 10-Q/A; late 8-Ks; 5.02 bursts;", "(post hoc hard set: 8-K items 4.02, 4.01, "
      "3.01; NT 10-K/10-Q;") + "; half-life 126 sessions" + _DZ, transform="z")  # fmt: skip
def fl73_z_hard(p, c):
    return _fl73_score(p, c, _FL73_HARD)


@_a73("__z_xqa", _D73.replace("10-Q/A; ", "") + "; post hoc: without 10-Q/A; half-life 126 "
      "sessions" + _DZ, transform="z")  # fmt: skip
def fl73_z_xqa(p, c):
    return _fl73_score(p, c, tuple(k for k in _FL73_FULL if k != "qa"))


# ---- FL73, fourth batch (after the third: the post-hoc hard set {NT, 4.02, 4.01, 3.01} under
# z earns 1.05 and breadth >= 3 earns 0.92, while breadth 2 alone loses (-0.50) and breadth 1
# earns 0.53. Here: plateau checks around both, and the strongest components under z for a
# like-for-like comparison)

_DH = _D73.replace("(8-K items 4.02, 4.01, 2.04, 2.06, 3.01, 5.04, 5.05; NT 10-K/10-Q; "
                   "10-Q/A; late 8-Ks; 5.02 bursts;", "(post hoc hard set: 8-K items 4.02, "
                   "4.01, 3.01; NT 10-K/10-Q;")  # fmt: skip


@_a73("__z_hard_eq", _DH.replace("w_k x ", "") + "; equal weights; half-life 126 sessions" + _DZ,
      transform="z")  # fmt: skip
def fl73_z_hard_eq(p, c):
    return _fl73_score(p, c, _FL73_HARD, weights="eq")


@_a73("__z_hard_hl63", _DH + "; half-life 63 sessions" + _DZ, transform="z")
def fl73_z_hard_hl63(p, c):
    return _fl73_score(p, c, _FL73_HARD, hl=63)


@_a73("__z_hard_sq", _DH.replace("minus the sum", "minus the square of the sum") + "; half-life "
      "126 sessions" + _DZ + " (convex)", transform="z")  # fmt: skip
def fl73_z_hard_sq(p, c):
    s = _fl73_score(p, c, _FL73_HARD)
    return _fl73_finish(p, -(s * s))


@_a73("__hard", _DH + "; half-life 126 sessions")
def fl73_hard(p, c):
    return _fl73_score(p, c, _FL73_HARD)


@_a73("__z_hard_small", _DH + "; half-life 126 sessions" + _DZ + "; the less liquid half only "
      "(ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral)",
      transform="z", gated=True)  # fmt: skip
def fl73_z_hard_small(p, c):
    return ops.gate(_fl73_score(p, c, _FL73_HARD), ops.delay(c.liq_rank(63), 1) < 0)


@_a73("__z_hard_large", _DH + "; half-life 126 sessions" + _DZ + "; the more liquid half only "
      "(ranks 1-1,000 by 63-session dollar volume through t-1; others neutral)",
      transform="z", gated=True)  # fmt: skip
def fl73_z_hard_large(p, c):
    return ops.gate(_fl73_score(p, c, _FL73_HARD), ops.delay(c.liq_rank(63), 1) >= 0)


@_a73("__z_hard_plus", _DH.replace("NT 10-K/10-Q;", "NT 10-K/10-Q; late 8-Ks; 5.02 bursts;")
      + "; the hard set plus FL73's two additions; half-life 126 sessions" + _DZ, transform="z")  # fmt: skip
def fl73_z_hard_plus(p, c):
    return _fl73_score(p, c, (*_FL73_HARD, "late8k", "b502"))


def _fl73_z_only(k: str):
    desc = _DONE.format(k=k, what=_FL73_WHAT[k], cut=f"{_fl73_cut(k, _FL73_CUT):,}") + _DZ

    @_a73(f"__z_only_{k}", desc, transform="z")
    def f(p, c):
        return _fl73_score(p, c, (k,), weights="eq")

    f.__name__ = f"fl73_z_only_{k}"
    return f


for _k in ("nt", "402", "301"):
    _fl73_z_only(_k)


@_a73("__brd4p", _DBRD.format(n="4 or more").replace("exactly ", ""))
def fl73_brd4p(p, c):
    return _fl73_finish(p, -(_fl73_breadth(p, c) >= 4).astype(np.float32))


@_a73("__brd3p_w126", _DBRD.format(n="3 or more").replace("exactly ", "").replace("t-251", "t-125"))
def fl73_brd3p_w126(p, c):
    return _fl73_finish(p, -(_fl73_breadth(p, c, w=126) >= 3).astype(np.float32))


@_a73("__brd3p_small", _DBRD.format(n="3 or more").replace("exactly ", "") + "; the less liquid "
      "half only (ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral)",
      gated=True)  # fmt: skip
def fl73_brd3p_small(p, c):
    s = _fl73_finish(p, -(_fl73_breadth(p, c) >= 3).astype(np.float32))
    return ops.gate(s, ops.delay(c.liq_rank(63), 1) < 0)


@_a73("__brd3p_large", _DBRD.format(n="3 or more").replace("exactly ", "") + "; the more liquid "
      "half only (ranks 1-1,000 by 63-session dollar volume through t-1; others neutral)",
      gated=True)  # fmt: skip
def fl73_brd3p_large(p, c):
    s = _fl73_finish(p, -(_fl73_breadth(p, c) >= 3).astype(np.float32))
    return ops.gate(s, ops.delay(c.liq_rank(63), 1) >= 0)


# ---- FL73, plateau check around the main (``__z_hard_hl63``), run after its cf


@_a73("__z_hard_hl42", _DH + "; half-life 42 sessions" + _DZ, transform="z")
def fl73_z_hard_hl42(p, c):
    return _fl73_score(p, c, _FL73_HARD, hl=42)


@_a73("__z_hard_hl21", _DH + "; half-life 21 sessions (short-hold reading)" + _DZ, transform="z")
def fl73_z_hard_hl21(p, c):
    return _fl73_score(p, c, _FL73_HARD, hl=21)


# =========================================================================== FL78
# FL78 ``lockup_predrift``: prices fall into an IPO lock-up expiry X (insiders and venture
# funds may sell from X on). Report: docs/alpha_research/reports/filings_events/FL78.md.
#
# Data: ``lockup_expiry`` rows of events.parquet (X = ``event_date``: the pricing session plus
# the lock-up length parsed from the final prospectus, else 180 days with ``estimated``; the
# row is ``known`` once that prospectus is public), read only for rows known up to
# min(panel end, ``_LAST``). ``ctx.get`` key ``r2fl78_lk``: at each row's known row, the
# number of sessions from the known row to X (0 elsewhere). X past the panel's last session
# is counted in weekdays (no holidays) beyond it.
#
# Construction (catalogue): -1 on rows X-H .. X-1 (H = 10; so the last return earned is the
# expiry day's), only from the known row on and only for members; others 0, sessions with no
# live name NaN. **Members almost never have a lock-up expiry**: a new listing needs bars on
# 240 of the last 252 sessions to enter the universe, so the first membership month starts
# at least 346 calendar days after the first trade (2012-2021). Of 871 lock-up expiries in
# 2012-2021, one fell on a member session (ETSY, a 360-day lock-up, April 2016). The
# catalogue expression is registered as written; it is all but empty.
#
# Follow-on reading (``__fo*``, adapted to members): an underwritten follow-on or resale
# carries its own lock-up for the company, officers and selling holders (typically 60 or 90
# calendar days, not parsed here). Key ``r2fl78_fo``: per security and known row a bit code,
# 1 = resale prospectus (424B7), 2 = 424B4, 4 = 424B5 (no bank note programmes, no
# amendments). An offering is equity when it is a 424B7 or 424B4, or a 424B5 with a volume
# spike: max(dollar volume of rows k, k+1) >= 2 x the median of rows k-63 .. k-6 (k = its
# known row; used only from row k+2 on). Deduplicated within 5 sessions per security.
# X' = the first session on or after known date + L calendar days; -1 on rows X'-H .. X'-1.
# Look-back (decision 12): an offering is read for at most L calendar days + 1 (<= 70
# sessions for L = 90) and its spike window 63 rows before it; the young filter reads 756
# rows before the offering: all within 1,008.

_FL78 = "r2_fl78_lockup_predrift"
_FL78_B7, _FL78_B4, _FL78_B5 = 1, 2, 4
_FL78_DATA: dict[tuple, dict[str, np.ndarray]] = {}


def _fl78_load(p) -> dict[str, np.ndarray]:
    """``lk``: sessions from the known row to X at each lock-up row's known row; ``fo``: the
    offering bit code at each offering's known row. (T, N) float32."""
    key = _panel_key(p)
    if key in _FL78_DATA:
        return _FL78_DATA[key]
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST)
    pdates = p.dates.astype("datetime64[D]")
    lk = (
        pl.scan_parquet(_EVENTS)
        .filter((pl.col("event_type") == "lockup_expiry") & (pl.col("known") <= end))
        .select("security_id", "known", "event_date")
        .unique(["security_id", "known"])
        .collect()
    )
    r = _rows(p, lk["known"].to_numpy())
    col = _cols(p, lk["security_id"].to_list())
    x = lk["event_date"].to_numpy().astype("datetime64[D]")
    xr = np.searchsorted(pdates, x, side="left")
    past = xr >= p.T
    xr[past] = p.T - 1 + np.busday_count(pdates[-1], x[past])
    ok = (r < p.T) & (col >= 0) & (xr > r)
    lka = np.zeros((p.T, p.N), dtype=np.float32)
    lka[r[ok], col[ok]] = (xr - r)[ok]
    off = (
        pl.scan_parquet(_EVENTS)
        .filter(
            pl.col("event_type").is_in(["offering", "resale_offering"])
            & ~pl.col("amendment").fill_null(False)
            & ~pl.col("note_program").fill_null(False)
            & (pl.col("known") <= end)
        )
        .select("security_id", "event_type", "form", "accn", "known")
        .unique(["security_id", "accn", "event_type"])
        .collect()
    )
    et, form = off["event_type"].to_numpy(), off["form"].to_numpy()
    code = np.zeros(len(off), dtype=np.int64)
    code[et == "resale_offering"] = _FL78_B7
    code[(et == "offering") & (form == "424B4")] = _FL78_B4
    code[(et == "offering") & (form == "424B5")] = _FL78_B5
    r = _rows(p, off["known"].to_numpy())
    col = _cols(p, off["security_id"].to_list())
    ok = (r < p.T) & (col >= 0) & (code > 0)
    fo = np.zeros((p.T, p.N), dtype=np.int64)
    np.bitwise_or.at(fo, (r[ok], col[ok]), code[ok])
    out = {"lk": lka, "fo": fo.astype(np.float32)}
    _FL78_DATA[key] = out
    return out


def _fl78_finish(p, s: np.ndarray) -> np.ndarray:
    """Members only (0 for non-members); NaN rows where no member has a live score."""
    s = np.where(p.member, s, 0.0).astype(np.float32)
    s[~(s != 0).any(axis=1)] = np.nan
    return s


def _fl78_ipo(p, c, H: int = 10) -> np.ndarray:
    """Catalogue: -1 on rows X-H .. X-1 of every lock-up expiry, from its known row on."""
    lk = np.nan_to_num(c.get("r2fl78_lk", lambda: _fl78_load(p)["lk"]))
    s = np.zeros((p.T, p.N), dtype=np.float32)
    for k, j in zip(*np.nonzero(lk > 0), strict=True):
        x = k + int(round(lk[k, j]))
        lo, hi = max(k, x - H), min(x, p.T)
        if lo < hi:
            s[lo:hi, j] = -1.0
    return _fl78_finish(p, s)


def _fl78_spike(p, k: int, j: int) -> float:
    """max(dv[k], dv[k+1]) / median(dv[k-63 .. k-6]) (NaN when not computable)."""
    if k < 63 or k + 1 >= p.T:
        return np.nan
    pre, now = p.dv[k - 63 : k - 5, j], p.dv[k : k + 2, j]
    if not np.isfinite(pre).any() or not np.isfinite(now).any():
        return np.nan
    base = np.nanmedian(pre)
    if base <= 0:
        return np.nan
    return float(np.nanmax(now)) / float(base)


def _fl78_fo(p, c, L=(90,), H: int = 10, bits: int = 7, young: bool = False,
             box: tuple[int, int] | None = None,
             win: tuple[int, int] | None = None) -> np.ndarray:  # fmt: skip
    """Follow-on lock-up: -1 on rows X'-H .. X'-1 (``win`` (a, b): rows X'+a .. X'+b-1
    instead), X' = first session on or after the
    offering's known date + L calendar days (each L in ``L``), for equity offerings with a
    bit in ``bits`` (424B5 only with a volume spike), first of 5 sessions per security.
    ``young``: issuer with fewer than 700 bars on the 756 rows before the offering. ``box``
    (a, b): instead -1 on rows k+a .. k+b-1 (the undated control)."""
    fo = np.nan_to_num(c.get("r2fl78_fo", lambda: _fl78_load(p)["fo"])).astype(np.int64)
    first = _first_in((fo > 0).astype(np.float32), 5)
    pdates = p.dates.astype("datetime64[D]")
    has = np.isfinite(p.ret)
    s = np.zeros((p.T, p.N), dtype=np.float32)
    for k, j in zip(*np.nonzero(first), strict=True):
        b = int(fo[k, j])
        if not b & bits:
            continue
        if not b & (_FL78_B7 | _FL78_B4) and not _fl78_spike(p, k, j) >= 2.0:
            continue
        if young and (k < 756 or has[k - 756 : k, j].sum() >= 700):
            continue
        if box is not None:
            lo, hi = k + box[0], min(k + box[1], p.T)
            if lo < hi:
                s[lo:hi, j] = -1.0
            continue
        for days in L:
            x = int(np.searchsorted(pdates, pdates[k] + np.timedelta64(days, "D"), side="left"))
            a, b2 = win if win is not None else (-H, 0)
            lo, hi = max(k + 2, x + a), min(x + b2, p.T)
            if lo < hi:
                s[lo:hi, j] = -1.0
    return _fl78_finish(p, s)


_D78 = (
    "FL78 lock-up pre-drift: -1 on the {H} sessions before an IPO lock-up expiry X (the "
    "pricing session plus the prospectus lock-up length, else 180 days), so the expiry "
    "day's return is the last earned; members only, from the row's known session; others 0, "
    "sessions with no live name NaN (members almost never have one: see the report)"
)
_DFO = (
    "FL78 follow-on lock-up (adapted to members): -1 on the {H} sessions before X' = the "
    "offering's known date + {L} calendar days, for equity offerings ({kinds}; a 424B5 only "
    "with dollar volume on its known session or the next >= 2 x its median of the 58 "
    "sessions ending 6 before), first per security in 5 sessions; others 0, sessions with "
    "no live name NaN"
)
_FO_ALL = "424B7 resale, 424B4, 424B5"


def _a78(suffix: str, desc: str, **kw):
    return alpha(f"{_FL78}{suffix}", FAMILY, "FL78", desc, horizon="days", **kw)


@_a78("", _D78.format(H=10))
def fl78_main(p, c):
    return _fl78_ipo(p, c, 10)


@_a78("__fo90", _DFO.format(H=10, L=90, kinds=_FO_ALL))
def fl78_fo90(p, c):
    return _fl78_fo(p, c, L=(90,))


@_a78("__fo60", _DFO.format(H=10, L=60, kinds=_FO_ALL))
def fl78_fo60(p, c):
    return _fl78_fo(p, c, L=(60,))


@_a78("__fo_any", _DFO.format(H=10, L="60 or 90", kinds=_FO_ALL) + "; either window")
def fl78_fo_any(p, c):
    return _fl78_fo(p, c, L=(60, 90))


@_a78("__fo90_b7", _DFO.format(H=10, L=90, kinds="424B7 resale by selling holders only"))
def fl78_fo90_b7(p, c):
    return _fl78_fo(p, c, L=(90,), bits=_FL78_B7)


@_a78("__fo90_young", _DFO.format(H=10, L=90, kinds=_FO_ALL) + "; only issuers with bars on "
      "fewer than 700 of the 756 sessions before the offering (listed in the last 3 years: "
      "sponsor sell-downs)")  # fmt: skip
def fl78_fo90_young(p, c):
    return _fl78_fo(p, c, L=(90,), young=True)


@_a78("__ctrl_fo_box", "FL78 control (undated): -1 on sessions 21-83 after an equity offering's "
      "known session (the stretch where 30-120 day follow-on lock-ups end), same events as "
      "__fo90; others 0, sessions with no live name NaN")  # fmt: skip
def fl78_ctrl_fo_box(p, c):
    return _fl78_fo(p, c, box=(21, 84))


# ---- FL78, second batch (after the first: in the event study of member equity offerings
# (scratch, ex rows) the 10 sessions after X' = known + 90 days fall (-47 bp, t -2.7), not the
# 10 before (+1 bp); and __fo90 earns 0.33 at half-life 5, whose EWMA holds the short past X').
# Post hoc: the windows after X'.


@_a78(
    "__fo90_post",
    _DFO.format(H=10, L=90, kinds=_FO_ALL).replace(
        "-1 on the 10 sessions before X'", "-1 on X' and the 9 sessions after it"
    )
    + "; post hoc",
)
def fl78_fo90_post(p, c):
    return _fl78_fo(p, c, L=(90,), win=(0, 10))


@_a78(
    "__fo90_span",
    _DFO.format(H=10, L=90, kinds=_FO_ALL).replace(
        "-1 on the 10 sessions before X'", "-1 from 10 sessions before X' to 9 after"
    )
    + "; post hoc",
)
def fl78_fo90_span(p, c):
    return _fl78_fo(p, c, L=(90,), win=(-10, 10))


# ---- FL78, third batch: plateau around ``__fo90_post`` (the lock-up length and the window).
_DPOST = (
    "FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the "
    "{n} sessions after it, X' = the offering's known date + {L} calendar days, for equity "
    "offerings ({kinds}; a 424B5 only with dollar volume on its known session or the next "
    ">= 2 x its median of the 58 sessions ending 6 before), first per security in 5 "
    "sessions; others 0, sessions with no live name NaN"
)


@_a78("__fo60_post", _DPOST.format(n=9, L=60, kinds=_FO_ALL))
def fl78_fo60_post(p, c):
    return _fl78_fo(p, c, L=(60,), win=(0, 10))


@_a78("__fo75_post", _DPOST.format(n=9, L=75, kinds=_FO_ALL))
def fl78_fo75_post(p, c):
    return _fl78_fo(p, c, L=(75,), win=(0, 10))


@_a78("__fo105_post", _DPOST.format(n=9, L=105, kinds=_FO_ALL))
def fl78_fo105_post(p, c):
    return _fl78_fo(p, c, L=(105,), win=(0, 10))


@_a78("__fo120_post", _DPOST.format(n=9, L=120, kinds=_FO_ALL))
def fl78_fo120_post(p, c):
    return _fl78_fo(p, c, L=(120,), win=(0, 10))


@_a78("__fo90_post5", _DPOST.format(n=4, L=90, kinds=_FO_ALL))
def fl78_fo90_post5(p, c):
    return _fl78_fo(p, c, L=(90,), win=(0, 5))


@_a78("__fo90_post21", _DPOST.format(n=20, L=90, kinds=_FO_ALL))
def fl78_fo90_post21(p, c):
    return _fl78_fo(p, c, L=(90,), win=(0, 21))


@_a78("__fo90_b7_post", _DPOST.format(n=9, L=90, kinds="424B7 resale by selling holders only"))
def fl78_fo90_b7_post(p, c):
    return _fl78_fo(p, c, L=(90,), bits=_FL78_B7, win=(0, 10))


# =========================================================================== FL91
# FL91 ``declaration_delay``: boards declare the regular dividend on a schedule; when the
# usual date passes with no declaration the board is deliberating, mostly about a cut.
# Report: docs/alpha_research/reports/filings_events/FL91.md.
#
# Data: Massive's cash-dividend records (``raw/dividends.parquet``; one snapshot, fetched
# 2026-12-09, with no availability column), amount > 0 in the record's currency (Canadian
# cross-listings pay CAD), mapped to securities through the ticker map on the ex-date
# (``veyra.clean.prices._resolve_security``: the record's own ticker period, else for USD the
# security that later carries the ticker, resolved record by record; see
# ``_fl91_records``), one record per (security, ex-date, amount). A record is known from the first
# session after its ``declaration_date`` (catalogue convention); one without a declaration
# date (or with one on or after its ex-date) is known only at its ex-date and has no
# declaration date for E or the regularity test (never filled from the ex-date). Records are
# read only when known by min(panel end, ``_LAST``). ``ctx.get`` keys, float32 (T, N) at the
# known row: ``r2fl91_ex`` ex-date and ``r2fl91_dec`` declaration date (days since 1970; 0 =
# none), ``r2fl91_amt`` cash per share. Two records of a security known on one session: the
# one with the later ex-date moves to the next free session (later, never earlier).
#
# State, updated on each known row k of a security from its records known on rows k-630 .. k:
# - regular records: split-adjusted amount within 0.5x-2x the window's median (a
#   non-recursive form of the convention's amount rule; its spacing rule is replaced by the
#   year-over-year date test below);
# - L = the regular record with the latest ex-date; A = the regular record whose ex-date is
#   nearest ex(L) - 364 days (within max(7, 0.3 x median spacing) days); B = the regular
#   record after A. E = decl(B) + 364 days (the same quarter's declaration last year + 364)
#   when B is dated; ``__med``: E = decl(L) + the median gap between dated declarations. E must
#   fall 7-400 days after the session k.
# - regular payer: at least 6 dated regular declarations in the window, and the SD of their
#   year-over-year shifts (decl - the dated decl nearest 364 days before, within 30 days,
#   - 364) under 6 days over at least 3 shifts.
# Score (catalogue): from the first session after E + g calendar days (g = 7) with no new
# record known, -1; from the first session after E + 30, -2; it ends at the next known record
# of the security, R = 63 sessions after the flag starts, or 378 sessions after k. Members only;
# others 0, sessions with no live name NaN.
# Look-back (decision 12): a flag on row t comes from a state at k >= t - 377, which reads
# records known on rows k-630 .. k and the splits on those rows: within rows t-1007 .. t. The
# deal-spell filter (``__xdeal``) reads target events up to 378 + 252 rows back.

_FL91 = "r2_fl91_declaration_delay"
_FL91_DIVS = config.RAW_DIR / "dividends.parquet"
_FL91_W, _FL91_HMAX = 630, 378
_FL91_DATA: dict[tuple, dict[str, np.ndarray]] = {}
_FL91_UPD: dict[tuple, np.ndarray] = {}
_FL91_TGT, _FL91_DONE, _FL91_TERM, _FL91_DELIST = 1, 2, 4, 8


def _fl91_records(p, end: _dt.date | None = None) -> pl.DataFrame:
    """Dividend records of panel securities known by min(panel end, ``end``, ``_LAST``):
    col, ex, dec (days since 1970; dec -1 when none), amt, known (panel row)."""
    from veyra.clean import identity, prices

    last = min(p.dates[-1].astype("datetime64[D]").item(), _LAST, end or _LAST)
    raw = (
        pl.read_parquet(
            _FL91_DIVS,
            columns=["ticker", "ex_dividend_date", "declaration_date", "cash_amount", "currency"],
        )  # fmt: skip
        .with_columns(
            pl.col("ex_dividend_date").str.to_date(strict=False).alias("event_date"),
            pl.col("declaration_date").str.to_date(strict=False).alias("dec"),
        )
        .filter(pl.col("event_date").is_not_null() & (pl.col("cash_amount") > 0))
        # a declaration date on or after the ex-date is not used (known at the ex-date)
        .with_columns(
            pl.when(pl.col("dec") < pl.col("event_date")).then(pl.col("dec")).alias("dec")
        )
        .filter(pl.coalesce(pl.col("dec"), pl.col("event_date")) <= last)
        .with_row_index("_eid")
    )
    tmap = identity.load_ticker_map().select("security_id", "ticker", "start_date", "end_date")
    # Each record on its own ticker's period (``current_ticker=False``); a USD record with no
    # such period goes to the security that later carries the ticker (Massive files some
    # history under the current ticker: Atlantica's 2015 dividends under AY, though it traded
    # as ABY). The fallback is resolved on those records alone: the clean bars' guard ("only
    # into a ticker period with no records of its own") reads every record, also later ones,
    # so a later record could drop an earlier one (the truncation check found it). A
    # point-in-time guard replaces it below.
    # The ticker's holder on the declaration day: whether it still trades on the ex-date (weeks
    # later) is not known yet. The ex-date only where no one held the ticker (a new ticker).
    ex_day = raw.select("_eid", "ticker", "event_date")
    dec_day = raw.filter(pl.col("dec").is_not_null()).select(
        "_eid", "ticker", pl.col("dec").alias("event_date"))  # fmt: skip
    own = prices._resolve_security(dec_day, tmap, current_ticker=False)
    own = pl.concat([own, prices._resolve_security(
        ex_day.join(own, on="_eid", how="anti"), tmap, current_ticker=False)])  # fmt: skip
    own = own.select("_eid", "security_id")
    rest = raw.filter(pl.col("currency") == "USD").join(own, on="_eid", how="anti")
    fb = prices._resolve_security(rest.select("_eid", "ticker", "event_date"), tmap)
    sec = pl.concat([
        own.with_columns(pl.lit(False).alias("fb")),
        fb.select("_eid", "security_id").with_columns(pl.lit(True).alias("fb")),
    ])  # fmt: skip
    d = raw.join(sec, on="_eid")
    pdates = p.dates.astype("datetime64[D]")
    ex = d["event_date"].to_numpy().astype("datetime64[D]")
    dec = d["dec"].to_numpy().astype("datetime64[D]")
    has = ~np.isnat(dec)
    known = np.where(
        has,
        np.searchsorted(pdates, np.where(has, dec, ex), side="right"),
        np.searchsorted(pdates, ex, side="left"),
    )
    out = pl.DataFrame({
        "col": _cols(p, d["security_id"].to_list()),
        "ex": ex.astype(np.int64),
        "dec": np.where(has, dec.astype("datetime64[D]").astype(np.int64), -1),
        "amt": d["cash_amount"].to_numpy(),
        "known": known,
        "fb": d["fb"].to_numpy(),
    })  # fmt: skip
    # known inside the panel: from its first session (earlier records are not read)
    first = np.where(has, dec, ex - np.timedelta64(1, "D")) >= pdates[0]
    ok = (out["col"] >= 0) & (out["known"] < p.T) & pl.Series(first)
    out = out.filter(ok)
    out = out.filter(pdates[out["known"].to_numpy()] <= np.datetime64(last))
    # guard against importing another company's history (a reverse merger's ticker): a
    # fallback record is dropped when the security already has an own-ticker record known
    # by then with an ex-date in the 100 days up to its own
    own_r = out.filter(~pl.col("fb")).select("col", pl.col("ex").alias("ex_o"),
                                             pl.col("known").alias("kn_o"))  # fmt: skip
    clash = (
        out.with_row_index("_i").filter(pl.col("fb"))
        .join(own_r, on="col")
        .filter((pl.col("kn_o") <= pl.col("known")) & (pl.col("ex_o") <= pl.col("ex"))
                & (pl.col("ex_o") >= pl.col("ex") - 100))
        .select("_i").unique()
    )  # fmt: skip
    out = out.with_row_index("_i").join(clash, on="_i", how="anti").drop("_i", "fb")
    # one record per (security, ex-date, amount): the first known
    return (
        out.sort("col", "ex", "amt", "known", "dec")
        .unique(["col", "ex", "amt"], keep="first", maintain_order=True)
        .sort("col", "known", "ex", "amt")
    )


def _fl91_load(p, end: _dt.date | None = None) -> dict[str, np.ndarray]:
    """``ex``, ``dec``, ``amt`` (T, N) float32 at each record's known row (see the header)."""
    key = (*_panel_key(p), end)
    if key in _FL91_DATA:
        return _FL91_DATA[key]
    r = _fl91_records(p, end)
    col, kn = r["col"].to_numpy(), r["known"].to_numpy().copy()
    # one record per (row, col): a collision moves to the next free row of its column
    taken: set[tuple[int, int]] = set()
    for i in range(len(kn)):
        while (int(kn[i]), int(col[i])) in taken:
            kn[i] += 1
        taken.add((int(kn[i]), int(col[i])))
    ok = kn < p.T
    out = {}
    for name, v in (("ex", r["ex"].to_numpy()), ("dec", np.maximum(r["dec"].to_numpy(), 0)),
                    ("amt", r["amt"].to_numpy())):  # fmt: skip
        a = np.zeros((p.T, p.N), dtype=np.float32)
        a[kn[ok], col[ok]] = v[ok]
        out[name] = a
    _FL91_DATA[key] = out
    return out


def _fl91_get(p, c, k: str) -> np.ndarray:
    return c.get(f"r2fl91_{k}", lambda: _fl91_load(p)[k])


def _fl91_updates(p, c, emode: str = "yoy") -> np.ndarray:
    """One row per known record (state update): col, k, k_next, E (days; -1 when none), reg
    (1 regular payer), sd, n_dated, early (1 when this record is a dated regular declaration
    at least 7 days before the previous state's E of a regular payer), lag (decl - previous
    E, days; NaN when not comparable), ratio (this record's split-adjusted amount over the
    previous L's, for a record with a later ex-date; diagnostics only), regular (1 when this
    record is regular). ``early`` needs the previous update within 357 rows (look-back)."""
    ex_p = _fl91_get(p, c, "ex")
    dec_p = _fl91_get(p, c, "dec")
    amt_p = _fl91_get(p, c, "amt")
    pdays = p.dates.astype("datetime64[D]").astype(np.int64)
    sp = p.split if p.split is not None else np.ones((p.T, p.N), dtype=np.float32)
    rr, cc = np.nonzero(np.nan_to_num(ex_p) > 1000)
    o = np.lexsort((rr, cc))
    rr, cc = rr[o], cc[o]
    rows_out = []
    starts = np.searchsorted(cc, np.arange(p.N + 1), side="left")
    for j in np.unique(cc):
        rows = rr[starts[j] : starts[j + 1]]
        ex = np.rint(ex_p[rows, j].astype(np.float64)).astype(np.int64)
        dec = np.rint(np.nan_to_num(dec_p[rows, j]).astype(np.float64)).astype(np.int64)
        dec = np.where(dec > 1000, dec, -1)
        amt = np.nan_to_num(amt_p[rows, j].astype(np.float64))
        s = sp[:, j].astype(np.float64)
        ls = np.cumsum(np.log(np.where(np.isfinite(s) & (s > 0), s, 1.0)))
        n = len(rows)
        prev_E, prev_reg, prev_Lex, prev_k = -1, False, -(10**9), -(10**9)
        prev_La, prev_Lr = np.nan, 0  # previous L's cash amount and known row
        lo = 0
        for u in range(n):
            k = int(rows[u])
            while rows[lo] < k - _FL91_W:
                lo += 1
            w = slice(lo, u + 1)
            # amounts on the share basis of row k (splits between each record and k)
            adj = amt[w] * np.exp(ls[rows[w]] - ls[k])
            med = np.median(adj)
            regm = (adj >= 0.5 * med) & (adj <= 2.0 * med) & (adj > 0)
            idx = np.nonzero(regm)[0]
            E, reg, sd, nd = -1, False, np.nan, 0
            early, lag, ratio = 0, np.nan, np.nan
            this_reg = bool(regm[-1])
            if ex[u] > prev_Lex and prev_La > 0:
                ratio = adj[-1] / (prev_La * np.exp(ls[prev_Lr] - ls[k]))
            if this_reg and dec[u] > 0 and prev_E > 0 and ex[u] > prev_Lex:
                lag = float(dec[u] - prev_E)
                if prev_reg and dec[u] <= prev_E - 7 and k - prev_k < _FL91_HMAX - 21:
                    early = 1
            Lex, La, Lr = prev_Lex, prev_La, prev_Lr
            if len(idx):
                gi = np.arange(lo, u + 1)[idx]
                gx = ex[gi]
                gd = dec[gi]
                oo = np.argsort(gx, kind="stable")
                gi, gx, gd = gi[oo], gx[oo], gd[oo]
                Lex, La, Lr = int(gx[-1]), float(amt[gi[-1]]), int(rows[gi[-1]])
                dd = np.unique(gd[gd > 0])
                nd = len(dd)
                if nd >= 2:
                    sh = []
                    for x in dd:
                        dif = x - dd - 364
                        m = np.abs(dif) <= 30
                        if m.any():
                            sh.append(dif[m][np.argmin(np.abs(dif[m]))])
                    if len(sh) >= 3:
                        sd = float(np.std(sh, ddof=1))
                reg = nd >= 6 and np.isfinite(sd) and sd < 6.0
                ux = np.unique(gx)
                spacing = float(np.median(np.diff(ux))) if len(ux) >= 2 else np.nan
                if emode == "yoy" and np.isfinite(spacing):
                    tol = max(7.0, 0.3 * spacing)
                    dist = np.abs(gx - (gx[-1] - 364))
                    a = int(np.argmin(dist))
                    if dist[a] <= tol and a + 1 < len(gx) and gd[a + 1] > 0:
                        E = int(gd[a + 1]) + 364
                elif emode == "med" and gd[-1] > 0 and len(dd) >= 2:
                    gaps = np.diff(dd)
                    gaps = gaps[gaps > 7]
                    if len(gaps):
                        E = int(gd[-1] + np.median(gaps))
                if E > 0 and not (pdays[k] + 7 <= E <= pdays[k] + 400):
                    E = -1
            k_next = int(rows[u + 1]) if u + 1 < n else p.T
            rows_out.append((j, k, k_next, E, float(reg), sd, nd, early, lag, ratio,
                             float(this_reg)))  # fmt: skip
            prev_E, prev_reg, prev_Lex, prev_La, prev_Lr, prev_k = E, reg, Lex, La, Lr, k
    if not rows_out:
        return np.zeros((0, 11))
    return np.array(rows_out, dtype=np.float64)


def _fl91_upd(p, c, emode: str = "yoy") -> np.ndarray:
    """``_fl91_updates``, memoised on the panel and the input arrays (shared by the alphas of
    a batch, whose context drops its own intermediates between alphas)."""
    arrs = [_fl91_get(p, c, k) for k in ("ex", "dec", "amt")]
    sp = p.split if p.split is not None else np.zeros(1)
    key = (_panel_key(p), emode, *(float(np.nansum(a, dtype=np.float64)) for a in arrs),
           float(np.nansum(sp, dtype=np.float64)))  # fmt: skip
    if key not in _FL91_UPD:
        if len(_FL91_UPD) > 6:
            _FL91_UPD.clear()
        _FL91_UPD[key] = _fl91_updates(p, c, emode)
    return _FL91_UPD[key]


def _fl91_deal(p, c) -> np.ndarray:
    """(T, N) bool: an open target spell (catalogue convention, see ``_fl91_spells``)."""
    return c.get("r2fl91_spell", lambda: _fl91_spells(p, c).astype(np.float32)) > 0


def _fl91_deal_load(p, end: _dt.date | None = None) -> np.ndarray:
    """(T, N) float32 bit code at the known row: 1 target-side event, 2 8-K 2.01 or 5.01,
    4 8-K 1.02, 8 delisting (events known by min(panel end, ``end``, ``_LAST``))."""
    end = min(p.dates[-1].astype("datetime64[D]").item(), _LAST, end or _LAST)
    tgt = (
        (pl.col("side") == "target") & pl.col("event_type").is_in(
            ["merger_communication", "tender_offer_third_party", "tender_offer_response",
             "merger_proxy"])
    ) | ((pl.col("event_type") == "going_private") & (pl.col("role") == "subject"))  # fmt: skip
    code = (
        pl.when(tgt).then(_FL91_TGT)
        .when(pl.col("event_type").is_in(["8k_2.01", "8k_5.01"])).then(_FL91_DONE)
        .when(pl.col("event_type") == "8k_1.02").then(_FL91_TERM)
        .when(pl.col("event_type") == "delisting").then(_FL91_DELIST)
        .otherwise(0)
    )  # fmt: skip
    e = (
        pl.scan_parquet(_EVENTS)
        .filter(pl.col("known") <= end, pl.col("security_id").is_not_null())
        .select("security_id", "known", code.alias("code"))
        .filter(pl.col("code") > 0)
        .unique()
        .collect()
    )
    r = _rows(p, e["known"].to_numpy())
    col = _cols(p, e["security_id"].to_list())
    ok = (r < p.T) & (col >= 0)
    a = np.zeros((p.T, p.N), dtype=np.int64)
    np.bitwise_or.at(a, (r[ok], col[ok]), e["code"].to_numpy()[ok].astype(np.int64))
    return a.astype(np.float32)


def _fl91_spells(p, c) -> np.ndarray:
    """Open target spells: a spell starts at a target-side event with none in the 252 rows
    before; it is open from that row until a completion (2.01 / 5.01) or delisting row
    (inclusive), a termination (a 1.02 with no completion or delisting on the 10 rows after
    it: closed from the 10th), or 378 rows."""
    d = np.rint(np.nan_to_num(c.get("r2fl91_deal", lambda: _fl91_deal_load(p)))).astype(np.int64)
    out = np.zeros((p.T, p.N), dtype=bool)
    for j in np.nonzero((d & _FL91_TGT).any(axis=0))[0]:
        col = d[:, j]
        tr = np.nonzero(col & _FL91_TGT)[0]
        for i, s in enumerate(tr):
            if i > 0 and s - tr[i - 1] <= 252:
                continue
            e = min(s + 378, p.T)
            for r in range(s, e):
                x = col[r]
                if x & (_FL91_DONE | _FL91_DELIST):
                    e = r + 1
                    break
                if x & _FL91_TERM and r + 10 < p.T:
                    nxt = col[r + 1 : r + 11]
                    if not (nxt & (_FL91_DONE | _FL91_DELIST)).any():
                        e = r + 10
                        break
            out[s:e, j] = True
    return out


def _fl91_finish(p, s: np.ndarray) -> np.ndarray:
    """Members only (0 for non-members); NaN rows where no member has a live score."""
    s = np.where(p.member, s, 0.0).astype(np.float32)
    s[~(s != 0).any(axis=1)] = np.nan
    return s


def _fl91_score(p, c, g: int = 7, R: int = 63, two: bool = True, emode: str = "yoy",
                reg: bool = True, early: bool = False, only30: bool = False,
                xdeal: bool = False, cycle: bool = False, until30: bool = False,
                raw: bool = False) -> np.ndarray:  # fmt: skip
    """The flag score (see the header). ``only30``: -1 only from E + 30. ``until30``: the
    flag ends at E + 30 (late, before the probable omission). ``early``: + 1 on rows k ..
    k+20 of an early declaration. ``xdeal``: 0 in open target spells. ``cycle`` (control):
    -1 on the flag window of every state of a regular payer, whether or not a record came
    (ends only at R or 378 rows after k). ``raw``: the summed paint, before ``_fl91_finish``."""
    U = _fl91_upd(p, c, emode)
    pdays = p.dates.astype("datetime64[D]").astype(np.int64)
    s = np.zeros((p.T, p.N), dtype=np.float32)
    for j, k, kn, E, rg, *_r in U[:, :5]:
        if E <= 0 or (reg and rg < 1):
            continue
        j, k, kn, E = int(j), int(k), int(kn), int(E)
        s1 = int(np.searchsorted(pdays, E + g, side="right"))
        s2 = int(np.searchsorted(pdays, E + 30, side="right"))
        stop = min(s1 + R, k + _FL91_HMAX, p.T) if cycle else min(kn, s1 + R, k + _FL91_HMAX)
        if until30:
            stop = min(stop, s2)
        a = max(s2, s1) if only30 else s1
        if a < stop:
            s[a:stop, j] -= 1.0
        if two and not only30 and max(s2, s1) < stop:
            s[max(s2, s1) : stop, j] -= 1.0
    if early:
        for j, k in U[U[:, 7] > 0][:, :2]:
            s[int(k) : min(int(k) + 21, p.T), int(j)] += 1.0
    if xdeal:
        s[_fl91_deal(p, c)] = 0.0
    return s if raw else _fl91_finish(p, s)


def _fl91_vs(p, c, R: int = 63, **kw) -> np.ndarray:
    """Gated: among regular payers in the cycle window of a state (``cycle``, rows from E +
    7 for R sessions), -1 where the late flag is live, 0 for the on-time payers; NaN outside
    (members only)."""
    win = _fl91_score(p, c, R=R, cycle=True, two=False, raw=True, **kw) != 0
    late = _fl91_score(p, c, R=R, two=False, raw=True, **kw) != 0
    s = np.where(late, -1.0, 0.0).astype(np.float32)
    return np.where(p.member & (win | late), s, np.nan).astype(np.float32)


_D91 = (
    "FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in "
    "the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same "
    "quarter's declaration date last year + 364 days; with no new dividend record known, -1 "
    "from the first session after E + {g} days and -2 after E + 30, ending when a record is "
    "known or {R} sessions after the flag starts; members only, others 0, sessions with no "
    "live name NaN"
)


def _a91(suffix: str, desc: str, **kw):
    return alpha(f"{_FL91}{suffix}", FAMILY, "FL91", desc, horizon="1-3m", **kw)


@_a91("", _D91.format(g=7, R=63))
def fl91_main(p, c):
    return _fl91_score(p, c)


@_a91("__g5", _D91.format(g=5, R=63))
def fl91_g5(p, c):
    return _fl91_score(p, c, g=5)


@_a91("__g14", _D91.format(g=14, R=63))
def fl91_g14(p, c):
    return _fl91_score(p, c, g=14)


@_a91("__med", _D91.format(g=7, R=63).replace(
    "E = the same quarter's declaration date last year + 364 days",
    "E = the latest declaration + the firm's median gap between declarations"))  # fmt: skip
def fl91_med(p, c):
    return _fl91_score(p, c, emode="med")


@_a91("__early", _D91.format(g=7, R=63) + "; plus +1 on the 21 sessions from a regular "
      "declaration known at least 7 days before E")  # fmt: skip
def fl91_early(p, c):
    return _fl91_score(p, c, early=True)


@_a91("__noreg", _D91.format(g=7, R=63).replace(
    "for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of "
    "year-over-year date shifts under 6 days)", "for every payer with an E (no regularity "
    "filter)"))  # fmt: skip
def fl91_noreg(p, c):
    return _fl91_score(p, c, reg=False)


@_a91("__omit", _D91.format(g=7, R=63).replace(
    "-1 from the first session after E + 7 days and -2 after E + 30",
    "-1 only from the first session after E + 30 days (probable omission)"))  # fmt: skip
def fl91_omit(p, c):
    return _fl91_score(p, c, only30=True)


@_a91("__xdeal", _D91.format(g=7, R=63) + "; 0 in open target deal spells")
def fl91_xdeal(p, c):
    return _fl91_score(p, c, xdeal=True)


@_a91("__h21", _D91.format(g=7, R=21))
def fl91_h21(p, c):
    return _fl91_score(p, c, R=21)


@_a91("__h126", _D91.format(g=7, R=126))
def fl91_h126(p, c):
    return _fl91_score(p, c, R=126)


@_a91("__ctrl_cycle", "FL91 control (dividend cycle, not lateness): -1 from the first session "
      "after E + 7 days and -2 after E + 30 for every regular payer state, whether or not a "
      "new record comes, for 63 sessions; members only, others 0, sessions with no live name "
      "NaN")  # fmt: skip
def fl91_ctrl_cycle(p, c):
    return _fl91_score(p, c, cycle=True)


# ---- FL91, second batch (after the first and the scratch event study on ex rows: the late
# flag's returns fall in the first weeks after E + 7 and turn up after E + 30, where the late
# group is half cuts and omissions already priced; regular payers right after an on-time
# declaration also lag (-31 bp over 63 sessions, the dividend-month pattern). Post hoc: shorter
# holds, the window before E + 30 only, and late against on-time payers in the same window.


@_a91("__h10", _D91.format(g=7, R=10) + "; post hoc")
def fl91_h10(p, c):
    return _fl91_score(p, c, R=10)


@_a91("__pre30", _D91.format(g=7, R=63).replace(
    "-1 from the first session after E + 7 days and -2 after E + 30",
    "-1 from the first session after E + 7 days until E + 30 (before the probable omission)")
    + "; post hoc")  # fmt: skip
def fl91_pre30(p, c):
    return _fl91_score(p, c, until30=True)


@_a91("__vs_ontime", "FL91 late against on-time (gated, post hoc): among regular payers in the "
      "63 sessions from E + 7 days (E as in the main), -1 while no new dividend record is "
      "known, 0 for those whose record came; names outside the window neutral; members only",
      gated=True)  # fmt: skip
def fl91_vs_ontime(p, c):
    return _fl91_vs(p, c)


@_a91("__vs_ontime_h21", "FL91 late against on-time (gated, post hoc): among regular payers "
      "in the 21 sessions from E + 7 days (E as in the main), -1 while no new dividend record "
      "is known, 0 for those whose record came; names outside the window neutral; members "
      "only", gated=True)  # fmt: skip
def fl91_vs_ontime_h21(p, c):
    return _fl91_vs(p, c, R=21)
