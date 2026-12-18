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

FAMILY = "FL"
_EVENTS = config.DATA_DIR / "clean" / "sec" / "events.parquet"
_LAST = _dt.date(2023, 12, 31)  # never read 2024+ (decision 9)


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
