"""Round-2 alphas from the insider_trades catalogue (docs/alpha_research/ideas/insider_trades.md).

IN1 ``buy_scaled``: insider purchases are the classic small-cap signal, yet a fixed dollar
threshold keeps large-cap trades and drops most small-cap ones. Each discretionary purchase
by an officer or director is measured against the company's market capitalisation
(``LB`` = ln(1 + basis points of market cap), capped at ln 51), so a $60,000 purchase in a
$300M company counts as much as $6M in a $30B one; the score is the linearly decayed sum of
those event sizes over the owners. Report: docs/alpha_research/reports/insider_trades/IN1.md.

Timing (decision 1, catalogue I0): a Form 4 counts from ``K``, the first session on or after
its ``known`` (accepted before 15:30 New York time: that day; later: the next day). Every
price-based quantity of an event at row K reads full bars through K-1 only: the reference
price of the trade (catalogue I2's ``px(trans_date)``) is the close of the trade's session,
or of K-1 when the trade's session is K itself; the market cap is the one at the close of
K-1; the dollar volume is the mean over K-63 .. K-1; the fall before the event (``__dip``)
is the log return K-22 .. K-1. The position taken at the close of K earns from K+1 on.

Look-back (decision 12): a score at row t reads events at most ``H`` - 1 sessions back
(H <= 120) and those events read at most 63 sessions before them, so at most 183 sessions.
Only Form 4/5 lines known by ``LAST_KNOWN`` are read (2023-12-31 sealed; the holdout end when
open).
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import DEV_END

FAMILY = "IN"
# last ``known`` date read: the panel's end (``panel.DEV_END``): 2023-12-31 while the holdout is
# sealed, never a holdout filing; the holdout end when it is open (its own data root)
LAST_KNOWN = DEV_END
MIN_LIVE = 20  # catalogue I7: fewer names with a live event on a session -> no score
MIN_VALUE = 10_000.0  # EV_BUY: owner-day discretionary purchases of at least $10,000
LB_CAP = float(np.log(51.0))  # LB(x) = ln(1 + bps(x)), capped at ln 51

# catalogue I4: owner names that are entities, not people
_ENTITY = (
    r"\b(llc|lp|l\.p\.|llp|inc|corp|corporation|company|ltd|limited|funds?|partners|"
    r"partnership|capital|holdings?|management|advisors?|advisers?|associates|ventures?|"
    r"investments?|investors|trust|foundation|group|gmbh|plc|bank|equity|asset)\b"
)
_VP = r"(senior |executive |group |assistant |sr\.? |exec\.? )*vice[ -]?president|\b[seag]?vp\b"
_TOP = (
    r"chief executive|\bceo\b|principal executive|chief financial|\bcfo\b|principal financial"
    r"|chief operating|\bcoo\b|president|chair"
)


# --------------------------------------------------------------------------- purchase lines


def _first_owner(key: list[str]) -> pl.Expr:
    """True on the lines (same ``key``) of the owner who reported them first (``known``; the
    lower CIK of two on one day): a later copy must not replace a line already public."""
    first = pl.col("owner_cik").sort_by("known", "owner_cik").first()
    return pl.col("owner_cik") == first.over(key)


@lru_cache(maxsize=1)
def _buy_lines() -> pl.DataFrame:
    """Discretionary purchase lines of officers and directors who are people (catalogue I1,
    I4, I5), mapped to securities: one row per (line, security) with ``security_id``,
    ``owner_cik``, ``known``, ``trans_date``, ``shares``, ``price`` and ``top`` (CEO, CFO, COO,
    president or chair). The price band against the stock's own price is applied on the
    panel (``_events``)."""
    from veyra.sec import insider as INS

    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            pl.col("code") == "P",
            ~pl.col("derivative"),
            pl.col("acq_disp") == "A",
            pl.col("form").is_in(["4", "5"]),
            ~pl.col("amendment"),
            pl.col("in_universe"),
            pl.col("known") <= LAST_KNOWN,
            pl.col("trans_date").is_not_null(),
            pl.col("trans_date") <= pl.col("filed"),
            pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
            pl.col("shares") > 0,
            pl.col("price") > 0,
        )
        .select(
            "issuer_cik",
            "owner_cik",
            "owner_name",
            "is_officer",
            "is_director",
            "officer_title",
            "other_text",
            "known",
            "trans_date",
            "shares",
            "price",
            "plan_fn",
            "aff10b5one",
        )  # fmt: skip
        .collect()
    )
    title = (
        pl.when(
            pl.col("officer_title").is_null()
            | pl.col("officer_title").str.to_lowercase().str.contains("see remarks")
        )
        .then(pl.col("other_text"))
        .otherwise(pl.col("officer_title"))
        .fill_null("")
        .str.to_lowercase()
        .str.replace_all(_VP, " ")
    )
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(_ENTITY)
    officer = pl.col("is_officer").fill_null(False)
    inside = person & (officer | pl.col("is_director").fill_null(False))
    plan = pl.col("plan_fn").fill_null(False) | pl.col("aff10b5one").fill_null(False)
    t = t.with_columns((person & officer & title.str.contains(_TOP)).alias("top")).filter(
        inside & ~plan
    )
    # related owners (I3): the same line reported by two owners counts once (filed first)
    key = ["issuer_cik", "trans_date", "shares", "price"]
    t = t.filter(_first_owner(key))
    t = t.select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price", "top")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(t, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "shares", "price", "top"
    )


def _events(p, c: Ctx) -> pl.DataFrame:
    """EV_BUY owner-day events on panel ``p``: one row per (column, owner, K) with ``r`` (the
    row of K), ``c`` (column), ``dpv`` (discretionary purchase value, lines priced within
    +-20% of the reference close), ``top``, ``lb`` (``LB(dpv)`` on the market cap of K-1;
    NaN without one), ``dvx`` (ln(1 + dpv / mean dollar volume K-63 .. K-1)) and ``fall``
    (log return K-22 .. K-1), and ``ctr`` = ``lb`` - ln 2 (ln((1 + bps) / 2): above 0 for a purchase
    of more than 1 bp). Built from bars through K-1 only."""
    lines = _buy_lines()
    dates = p.dates.astype("datetime64[D]")
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in lines["security_id"].to_list()], dtype=np.int64)
    rk = np.searchsorted(dates, lines["known"].to_numpy().astype("datetime64[D]"), "left")
    rtd = np.searchsorted(dates, lines["trans_date"].to_numpy().astype("datetime64[D]"),
                          "right") - 1  # fmt: skip
    ok = (col >= 0) & (rk >= 1) & (rk < p.T)
    col, rk, rtd = col[ok], rk[ok], rtd[ok]
    lines = lines.filter(pl.Series(ok))
    rpx = np.minimum(rtd, rk - 1)
    good = rpx >= 0
    px = np.full(len(rk), np.nan)
    px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
    price = lines["price"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        band = np.abs(price / px - 1.0) <= 0.2
    lines = lines.with_columns(
        pl.Series("r", rk), pl.Series("c", col),
        (pl.col("shares") * pl.col("price")).alias("v"),
    ).filter(pl.Series(band))  # fmt: skip
    ev = lines.group_by("r", "c", "owner_cik").agg(
        pl.col("v").sum().alias("dpv"), pl.col("top").any()
    )
    ev = ev.filter(pl.col("dpv") >= MIN_VALUE).sort("r", "c", "owner_cik")
    r = ev["r"].to_numpy()
    cc = ev["c"].to_numpy()
    mcap = np.asarray(c.fund("mcap")[r - 1, cc], dtype=np.float64)
    dv63 = np.asarray(c.dv_mean(63)[r - 1, cc], dtype=np.float64)
    lp = p.logp
    r22 = np.maximum(r - 22, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        bps = 1e4 * ev["dpv"].to_numpy() / np.where(mcap > 0, mcap, np.nan)
        lb = np.minimum(np.log1p(bps), LB_CAP)
        dvx = np.log1p(ev["dpv"].to_numpy() / np.where(dv63 > 0, dv63, np.nan))
        fall = np.where(r >= 22, lp[r - 1, cc] - lp[r22, cc], np.nan)
    return ev.with_columns(
        pl.Series("bps", bps), pl.Series("lb", lb),
        pl.Series("ctr", lb - np.log(2.0)), pl.Series("dvx", dvx),
        pl.Series("fall", fall),
    )  # fmt: skip


def _dec(p, c: Ctx, ev: pl.DataFrame, x: np.ndarray, h: int) -> np.ndarray:
    """Catalogue I7's ``DEC(x, h)``: at row t the sum of x (1 - (t - K) / h) over events with
    t - h < K <= t (0 where no live event); NaN on sessions with fewer than ``MIN_LIVE``
    universe names with a live event."""
    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    ok = np.isfinite(x) & (x != 0)
    r, cc, x = r[ok], cc[ok], x[ok].astype(np.float64)
    out = np.zeros((p.T, p.N), dtype=np.float64)
    live = np.zeros((p.T, p.N), dtype=bool)
    for a in range(h):
        ra = r + a
        m = ra < p.T
        np.add.at(out, (ra[m], cc[m]), x[m] * (1.0 - a / h))
        live[ra[m], cc[m]] = True
    out = out.astype(np.float32)
    out[(live & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


def _score(p, c: Ctx, field: str = "lb", h: int = 40, where=None) -> np.ndarray:
    """``DEC(field, h)`` over the EV_BUY events (``where``: a polars filter on them)."""
    ev = _events(p, c)
    if where is not None:
        ev = ev.filter(where)
    x = np.ones(ev.height) if field == "one" else ev[field].to_numpy().astype(np.float64)
    return _dec(p, c, ev, x, h)


# --------------------------------------------------------------------------- IN1 buy_scaled

_N = "r2_in1_buy_scaled"
_DESC = (
    "IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of "
    "the close) by officers and directors who are people, per owner and known session, of at "
    "least $10,000"
)


@alpha(_N, FAMILY, "IN1", _DESC + "; size ln(1 + bps of market cap) capped at ln 51, linearly "
       "decayed over 40 sessions, summed over owners", horizon="1-3m")  # fmt: skip
def in1_main(p, c):
    return _score(p, c)


@alpha(f"{_N}__h10", FAMILY, "IN1", _DESC + "; size LB, decayed over 10 sessions (variant a)",
       horizon="weeks")  # fmt: skip
def in1_h10(p, c):
    return _score(p, c, h=10)


@alpha(f"{_N}__h120", FAMILY, "IN1", _DESC + "; size LB, decayed over 120 sessions (variant "
       "a)", horizon="3-6m")  # fmt: skip
def in1_h120(p, c):
    return _score(p, c, h=120)


@alpha(f"{_N}__dv", FAMILY, "IN1", _DESC + "; size ln(1 + value / mean dollar volume of the 63 "
       "sessions before), decayed over 40 sessions (variant b)", horizon="1-3m")  # fmt: skip
def in1_dv(p, c):
    return _score(p, c, field="dvx")


@alpha(f"{_N}__cnt", FAMILY, "IN1", _DESC + "; 1 per owner-day (count), decayed over 40 "
       "sessions (variant c)", horizon="1-3m")  # fmt: skip
def in1_cnt(p, c):
    return _score(p, c, field="one")


@alpha(f"{_N}__top", FAMILY, "IN1", _DESC + "; CEO, CFO, COO, president or chair only; size LB, "
       "decayed over 40 sessions (variant d)", horizon="1-3m")  # fmt: skip
def in1_top(p, c):
    return _score(p, c, where=pl.col("top"))


@alpha(f"{_N}__bps1", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market cap; "
       "size LB, decayed over 40 sessions (variant e)", horizon="1-3m")  # fmt: skip
def in1_bps1(p, c):
    return _score(p, c, where=pl.col("bps") >= 1.0)


@alpha(f"{_N}__usd250", FAMILY, "IN1", _DESC + "; control: the old fixed-dollar rule, 1 per "
       "owner-day of at least $250,000, decayed over 40 sessions", horizon="1-3m")  # fmt: skip
def in1_usd250(p, c):
    return _score(p, c, field="one", where=pl.col("dpv") >= 250_000.0)


@alpha(f"{_N}__z", FAMILY, "IN1", _DESC + "; size LB, decayed over 40 sessions, z-scored (the "
       "size of the purchase sets the weight)", horizon="1-3m", transform="z")  # fmt: skip
def in1_z(p, c):
    return _score(p, c)


@alpha(f"{_N}__in", FAMILY, "IN1", _DESC + "; size LB, decayed over 40 sessions, ranked among "
       "the names with a live purchase only (does the scaled size order buyers?)",
       horizon="1-3m", gated=True)  # fmt: skip
def in1_in(p, c):
    s = _score(p, c)
    return ops.gate(s, s > 0)


def _half(c: Ctx, small: bool) -> np.ndarray:
    """The smaller (or larger) half of the universe by mean dollar volume through t-1."""
    lr = ops.delay(c.liq_rank(63), 1)
    return (lr < 0) if small else (lr >= 0)


@alpha(f"{_N}__small", FAMILY, "IN1", _DESC + "; size LB, decayed over 40 sessions, traded in "
       "the less liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="1-3m", gated=True)  # fmt: skip
def in1_small(p, c):
    return ops.gate(_score(p, c), _half(c, True))


@alpha(f"{_N}__large", FAMILY, "IN1", _DESC + "; size LB, decayed over 40 sessions, traded in "
       "the more liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="1-3m", gated=True)  # fmt: skip
def in1_large(p, c):
    return ops.gate(_score(p, c), _half(c, False))


@alpha(f"{_N}__dip", FAMILY, "IN1", _DESC + "; only purchases after a fall (log return over "
       "the 21 sessions before the known session < 0); size LB, decayed over 40 sessions",
       horizon="1-3m")  # fmt: skip
def in1_dip(p, c):
    return _score(p, c, where=pl.col("fall") < 0)


# second round (after the first 13): the market-cap scale matters through which purchases
# count (``__bps1``: IC t 3.8, both sides pay), not through how buyers are ordered (``__in``
# about 0); the first batch's P&L also loses to a few extreme moves (clipped Sharpe twice
# the raw one) and CEO/CFO purchases in large caps lose money (``__top``).


def _bps(lo: float, hi: float = np.inf) -> pl.Expr:
    return (pl.col("bps") >= lo) & (pl.col("bps") < hi)


@alpha(f"{_N}__bps0p3", FAMILY, "IN1", _DESC + "; only purchases of at least 0.3 bp of market "
       "cap; size LB, decayed over 40 sessions", horizon="1-3m")  # fmt: skip
def in1_bps0p3(p, c):
    return _score(p, c, where=_bps(0.3))


@alpha(f"{_N}__bps3", FAMILY, "IN1", _DESC + "; only purchases of at least 3 bp of market cap; "
       "size LB, decayed over 40 sessions", horizon="1-3m")  # fmt: skip
def in1_bps3(p, c):
    return _score(p, c, where=_bps(3.0))


@alpha(f"{_N}__bps10", FAMILY, "IN1", _DESC + "; only purchases of at least 10 bp of market "
       "cap; size LB, decayed over 40 sessions", horizon="1-3m")  # fmt: skip
def in1_bps10(p, c):
    return _score(p, c, where=_bps(10.0))


@alpha(f"{_N}__tiny", FAMILY, "IN1", _DESC + "; diagnostic: only purchases below 1 bp of market "
       "cap (the ones the scale discounts), 1 per owner-day, decayed over 40 sessions",
       horizon="1-3m")  # fmt: skip
def in1_tiny(p, c):
    return _score(p, c, field="one", where=_bps(0.0, 1.0))


@alpha(f"{_N}__bps1_cnt", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market "
       "cap, 1 per owner-day, decayed over 40 sessions", horizon="1-3m")  # fmt: skip
def in1_bps1_cnt(p, c):
    return _score(p, c, field="one", where=_bps(1.0))


@alpha(f"{_N}__bps1_h10", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market "
       "cap; size LB, decayed over 10 sessions", horizon="weeks")  # fmt: skip
def in1_bps1_h10(p, c):
    return _score(p, c, h=10, where=_bps(1.0))


@alpha(f"{_N}__bps1_h120", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market "
       "cap; size LB, decayed over 120 sessions", horizon="3-6m")  # fmt: skip
def in1_bps1_h120(p, c):
    return _score(p, c, h=120, where=_bps(1.0))


@alpha(f"{_N}__vol", FAMILY, "IN1", _DESC + "; size LB, decayed over 40 sessions, sized by "
       "inverse volatility", horizon="1-3m", scale="vol")  # fmt: skip
def in1_vol(p, c):
    return _score(p, c)


@alpha(f"{_N}__bps1_vol", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market "
       "cap; size LB, decayed over 40 sessions, sized by inverse volatility", horizon="1-3m",
       scale="vol")  # fmt: skip
def in1_bps1_vol(p, c):
    return _score(p, c, where=_bps(1.0))


@alpha(f"{_N}__bps1_z", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market "
       "cap; size LB, decayed over 40 sessions, z-scored", horizon="1-3m",
       transform="z")  # fmt: skip
def in1_bps1_z(p, c):
    return _score(p, c, where=_bps(1.0))


@alpha(f"{_N}__rise", FAMILY, "IN1", _DESC + "; only purchases after a rise (log return over "
       "the 21 sessions before the known session >= 0; the mirror of __dip); size LB, decayed "
       "over 40 sessions", horizon="1-3m")  # fmt: skip
def in1_rise(p, c):
    return _score(p, c, where=pl.col("fall") >= 0)


# third round: the scaled size sets the sign (``__tiny`` loses, ``__bps3`` and ``__bps10``
# gain), sparse thresholds need a longer window (``__bps10`` scores 10% of sessions), and
# ``__bps1_z`` is the steadiest so far.


@alpha(f"{_N}__ctr1", FAMILY, "IN1", _DESC + "; signed size ln((1 + bps) / 2): purchases above "
       "1 bp of market cap count for, smaller ones against; decayed over 40 sessions",
       horizon="1-3m")  # fmt: skip
def in1_ctr1(p, c):
    return _score(p, c, field="ctr")


@alpha(f"{_N}__ctr1_z", FAMILY, "IN1", _DESC + "; signed size ln((1 + bps) / 2), decayed over "
       "40 sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in1_ctr1_z(p, c):
    return _score(p, c, field="ctr")


@alpha(f"{_N}__bps3_h120", FAMILY, "IN1", _DESC + "; only purchases of at least 3 bp of market "
       "cap; size LB, decayed over 120 sessions", horizon="3-6m")  # fmt: skip
def in1_bps3_h120(p, c):
    return _score(p, c, h=120, where=_bps(3.0))


@alpha(f"{_N}__bps10_h120", FAMILY, "IN1", _DESC + "; only purchases of at least 10 bp of "
       "market cap; size LB, decayed over 120 sessions", horizon="3-6m")  # fmt: skip
def in1_bps10_h120(p, c):
    return _score(p, c, h=120, where=_bps(10.0))


@alpha(f"{_N}__bps1_z_small", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of "
       "market cap; size LB, decayed over 40 sessions, z-scored, traded in the less liquid half "
       "only", horizon="1-3m", transform="z", gated=True)  # fmt: skip
def in1_bps1_z_small(p, c):
    return ops.gate(_score(p, c, where=_bps(1.0)), _half(c, True))


@alpha(f"{_N}__bps1_z_large", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of "
       "market cap; size LB, decayed over 40 sessions, z-scored, traded in the more liquid half "
       "only", horizon="1-3m", transform="z", gated=True)  # fmt: skip
def in1_bps1_z_large(p, c):
    return ops.gate(_score(p, c, where=_bps(1.0)), _half(c, False))


@alpha(f"{_N}__bps1_rise_z", FAMILY, "IN1", _DESC + "; only purchases of at least 1 bp of market "
       "cap made after a rise (21 sessions before K); size LB, decayed over 40 sessions, "
       "z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in1_bps1_rise_z(p, c):
    return _score(p, c, where=_bps(1.0) & (pl.col("fall") >= 0))


# fourth round: ``__ctr1_z`` (signed around 1 bp) is the best so far (styled gross 0.87 at
# h40, 0.73 at h0); its plateau (centre, window), size halves, CEO/CFO token buys, and a
# fixed-dollar centre as the control for the market-cap scale.


def _ctr(p, c: Ctx, centre: float = 1.0, h: int = 40, where=None) -> np.ndarray:
    """``DEC(LB - ln(1 + centre), h)``: purchases above ``centre`` bp of market cap count
    for, smaller ones against."""
    ev = _events(p, c)
    if where is not None:
        ev = ev.filter(where)
    x = ev["lb"].to_numpy().astype(np.float64) - np.log1p(centre)
    return _dec(p, c, ev, x, h)


_CTR = "; signed size ln((1 + bps) / (1 + centre))"


@alpha(f"{_N}__ctr0p3_z", FAMILY, "IN1", _DESC + _CTR + ", centre 0.3 bp, decayed over 40 "
       "sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in1_ctr0p3_z(p, c):
    return _ctr(p, c, 0.3)


@alpha(f"{_N}__ctr3_z", FAMILY, "IN1", _DESC + _CTR + ", centre 3 bp, decayed over 40 sessions, "
       "z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in1_ctr3_z(p, c):
    return _ctr(p, c, 3.0)


@alpha(f"{_N}__ctr1_z_h20", FAMILY, "IN1", _DESC + _CTR + ", centre 1 bp, decayed over 20 "
       "sessions, z-scored", horizon="1m", transform="z")  # fmt: skip
def in1_ctr1_z_h20(p, c):
    return _ctr(p, c, 1.0, h=20)


@alpha(f"{_N}__ctr1_z_h120", FAMILY, "IN1", _DESC + _CTR + ", centre 1 bp, decayed over 120 "
       "sessions, z-scored", horizon="3-6m", transform="z")  # fmt: skip
def in1_ctr1_z_h120(p, c):
    return _ctr(p, c, 1.0, h=120)


@alpha(f"{_N}__ctr1_z_small", FAMILY, "IN1", _DESC + _CTR + ", centre 1 bp, decayed over 40 "
       "sessions, z-scored, traded in the less liquid half only", horizon="1-3m",
       transform="z", gated=True)  # fmt: skip
def in1_ctr1_z_small(p, c):
    return ops.gate(_ctr(p, c, 1.0), _half(c, True))


@alpha(f"{_N}__ctr1_z_large", FAMILY, "IN1", _DESC + _CTR + ", centre 1 bp, decayed over 40 "
       "sessions, z-scored, traded in the more liquid half only", horizon="1-3m",
       transform="z", gated=True)  # fmt: skip
def in1_ctr1_z_large(p, c):
    return ops.gate(_ctr(p, c, 1.0), _half(c, False))


@alpha(f"{_N}__ctr1_z_xtop", FAMILY, "IN1", _DESC + "; without CEO, CFO, COO, president and "
       "chair purchases" + _CTR + ", centre 1 bp, decayed over 40 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in1_ctr1_z_xtop(p, c):
    return _ctr(p, c, 1.0, where=~pl.col("top"))


@alpha(f"{_N}__usdctr_z", FAMILY, "IN1", _DESC + "; control for the market-cap scale: signed "
       "size ln(value / $100,000), capped at ln 51, decayed over 40 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in1_usdctr_z(p, c):
    ev = _events(p, c)
    x = np.minimum(np.log(ev["dpv"].to_numpy() / 1e5), LB_CAP)
    return _dec(p, c, ev, x, 40)


# =========================================================================== IN2 buy_vs_pay
# IN2 ``buy_vs_pay``: what matters is how much of their own money an insider commits. Each
# EV_BUY purchase (as IN1) is measured against the buyer's own equity pay, ``PAY`` (catalogue
# I8): the value of the stock awards, units and options the issuer granted the owner in the
# 400 calendar days before K (grant lines known by K; each valued at the close of its trade
# session, or of its own K-1 if that is earlier, so never later than the purchase's K-1;
# options at 0.35 of the stock price). r = dpV / max(PAY, $50,000); an owner without a grant
# in the window takes the median PAY of the issuer's roster members of the same tier (officer
# or outside director; owners with a Form 3/4/5 known in the 400 days whose latest filing in
# that window is not flagged "no longer subject to Section 16"); with no such member the
# event is dropped. x = ln(1 + r), capped at ln 6; score = DEC(x, 60).
# Report: docs/alpha_research/reports/insider_trades/IN2.md.
# Look-back: events at most H - 1 <= 119 sessions back; each reads grants and roster filings
# at most 400 calendar days (about 276 sessions) before its K, and bars through K-1.

PAY_DAYS = 400  # calendar days of grants in PAY (catalogue I8)
PAY_FLOOR = 50_000.0  # r = dpV / max(PAY, $50,000)
R_CAP = float(np.log(6.0))  # x = ln(1 + r) capped at ln 6
OPT_VALUE = 0.35  # an at-the-money option's value as a share of the stock price


def _person_inside(officer: pl.Expr, director: pl.Expr) -> pl.Expr:
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(_ENTITY)
    return person & (officer.fill_null(False) | director.fill_null(False))


@lru_cache(maxsize=1)
def _pay_buy_lines() -> pl.DataFrame:
    """IN1's discretionary purchase lines (``_buy_lines``) with ``off`` (the buyer is an
    officer, not only a director) in place of ``top``."""
    from veyra.sec import insider as INS

    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            pl.col("code") == "P",
            ~pl.col("derivative"),
            pl.col("acq_disp") == "A",
            pl.col("form").is_in(["4", "5"]),
            ~pl.col("amendment"),
            pl.col("in_universe"),
            pl.col("known") <= LAST_KNOWN,
            pl.col("trans_date").is_not_null(),
            pl.col("trans_date") <= pl.col("filed"),
            pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
            pl.col("shares") > 0,
            pl.col("price") > 0,
        )
        .select(
            "issuer_cik",
            "owner_cik",
            "owner_name",
            "is_officer",
            "is_director",
            "known",
            "trans_date",
            "shares",
            "price",
            "plan_fn",
            "aff10b5one",
        )  # fmt: skip
        .collect()
    )
    plan = pl.col("plan_fn").fill_null(False) | pl.col("aff10b5one").fill_null(False)
    t = t.filter(_person_inside(pl.col("is_officer"), pl.col("is_director")) & ~plan)
    t = t.with_columns(pl.col("is_officer").fill_null(False).alias("off"))
    key = ["issuer_cik", "trans_date", "shares", "price"]
    t = t.filter(_first_owner(key))
    t = t.select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price", "off")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(t, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "shares", "price", "off"
    )


@lru_cache(maxsize=1)
def _grant_lines() -> pl.DataFrame:
    """Catalogue I8's grant lines (code A, acquired, Form 4/5, no amendments, known by
    ``LAST_KNOWN``): ``kind`` 0 = stock award (non-derivative; counted only if its price is null or
    below 0.2 of the stock price, on the panel), 1 = unit (derivative, no exercise price),
    2 = option (derivative, exercise price > 0); ``sh`` = shares, or underlying shares for
    derivatives. Mapped to securities."""
    from veyra.sec import insider as INS

    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            pl.col("code") == "A",
            pl.col("acq_disp") == "A",
            pl.col("form").is_in(["4", "5"]),
            ~pl.col("amendment"),
            pl.col("in_universe"),
            pl.col("known") <= LAST_KNOWN,
            pl.col("trans_date").is_not_null(),
            pl.col("trans_date") <= pl.col("filed"),
            pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
        )
        .select(
            "issuer_cik",
            "owner_cik",
            "known",
            "trans_date",
            "derivative",
            "shares",
            "underlying_shares",
            "price",
            "exercise_price",
        )  # fmt: skip
        .collect()
    )
    xp = pl.col("exercise_price").fill_null(0.0)
    t = t.with_columns(
        pl.when(~pl.col("derivative")).then(0).when(xp > 0).then(2).otherwise(1)
        .cast(pl.Int8).alias("kind"),
        pl.when(pl.col("derivative")).then(pl.col("underlying_shares"))
        .otherwise(pl.col("shares")).alias("sh"),
    ).filter(pl.col("sh") > 0)  # fmt: skip
    t = t.select("issuer_cik", "owner_cik", "known", "trans_date", "kind", "sh", "price")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(t, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "kind", "sh", "price"
    )


@lru_cache(maxsize=1)
def _roster_lines() -> pl.DataFrame:
    """Catalogue I4's ``ROSTER`` filings: every Form 3, 4 or 5 (amendments included) of an
    officer or director who is a person, known by ``LAST_KNOWN``: ``owner_cik``, ``known``,
    ``off`` (officer) and ``nsub`` (the filing says the owner is no longer subject to Section
    16). Mapped to securities."""
    from veyra.sec import insider as INS

    o = (
        pl.scan_parquet(INS.OWNERS_PATH)
        .filter(pl.col("in_universe"), pl.col("known") <= LAST_KNOWN)
        .filter(_person_inside(pl.col("is_officer"), pl.col("is_director")))
        .select(
            "accn",
            "issuer_cik",
            "owner_cik",
            "known",
            pl.col("is_officer").fill_null(False).alias("off"),
        )  # fmt: skip
        .collect()
    )
    ns = [
        pl.scan_parquet(path)
        .filter(pl.col("in_universe"), pl.col("known") <= LAST_KNOWN, pl.col("not_subject_sec16"))
        .select("accn")
        .unique()
        .collect()
        for path in (INS.TRADES_PATH, INS.HOLDINGS_PATH)
    ]
    nsub = pl.concat(ns).unique().with_columns(pl.lit(True).alias("nsub"))
    o = o.join(nsub, on="accn", how="left").with_columns(pl.col("nsub").fill_null(False))
    o = o.select("issuer_cik", "owner_cik", "known", "off", "nsub")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(o, "issuer_cik").select(
        "security_id", "owner_cik", "known", "off", "nsub"
    )


def _cols_rows(p, frame: pl.DataFrame) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Panel column, row of ``known`` (first session on or after it) and row of the last
    session on or before ``trans_date`` (if the frame has one) of each row of ``frame``."""
    dates = p.dates.astype("datetime64[D]")
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in frame["security_id"].to_list()], dtype=np.int64)
    rk = np.searchsorted(dates, frame["known"].to_numpy().astype("datetime64[D]"), "left")
    if "trans_date" not in frame.columns:
        return col, rk, rk
    td = frame["trans_date"].to_numpy().astype("datetime64[D]")
    return col, rk, np.searchsorted(dates, td, "right") - 1


def _grant_values(p, opt: float = OPT_VALUE, fmv: bool = False) -> pl.DataFrame:
    """Each grant line's value (``val``) on panel ``p``, per (``c``, ``owner_cik``,
    ``known``), with its running sum ``cum`` and count ``n`` over the owner's grants at that
    column. Prices: the close of the grant's trade session, or of its own K-1 if earlier.
    ``opt``: an option's value as a share of the stock price; ``fmv``: also count stock awards
    reported at a price near the market (catalogue I8 counts only those priced below 0.2 of
    it)."""
    g = _grant_lines()
    col, rk, rtd = _cols_rows(p, g)
    rpx = np.minimum(rtd, rk - 1)
    ok = (col >= 0) & (rpx >= 0) & (rk < p.T)
    px = np.full(len(col), np.nan)
    px[ok] = np.asarray(p.close[rpx[ok], col[ok]], dtype=np.float64)
    kind = g["kind"].to_numpy()
    price = g["price"].to_numpy()
    with np.errstate(invalid="ignore"):
        award = ~(price >= 0.2 * px) | fmv  # stock awards: price null or below 0.2 of the stock's
        val = g["sh"].to_numpy() * px * np.where(kind == 2, opt, 1.0)
    keep = ok & np.isfinite(val) & (val > 0) & ((kind != 0) | award)
    out = (
        g.select("owner_cik", "known")
        .with_columns(pl.Series("c", col), pl.Series("val", val))
        .filter(pl.Series(keep))
        .group_by("c", "owner_cik", "known")
        .agg(pl.col("val").sum(), pl.len().alias("k"))
        .sort("c", "owner_cik", "known")
    )
    return out.with_columns(
        pl.col("val").cum_sum().over("c", "owner_cik").alias("cum"),
        pl.col("k").cum_sum().over("c", "owner_cik").alias("n"),
    ).select("c", "owner_cik", "known", "cum", "n")


def _pay_at(q: pl.DataFrame, gv: pl.DataFrame, owner: str = "owner_cik") -> pl.DataFrame:
    """``q`` (``c``, ``owner``, ``day``) with ``pay`` and ``npay``: the sum and count of the
    owner's grants known in (day - 400 days, day]."""
    gv = gv.rename({"owner_cik": owner}) if owner != "owner_cik" else gv
    q = q.with_columns((pl.col("day") - pl.duration(days=PAY_DAYS)).alias("day0"))
    a = q.sort("day").join_asof(gv, left_on="day", right_on="known", by=["c", owner],
                                strategy="backward").drop("known")  # fmt: skip
    a = a.sort("day0").join_asof(
        gv.rename({"cum": "cum0", "n": "n0"}), left_on="day0", right_on="known",
        by=["c", owner], strategy="backward",
    ).drop("known")  # fmt: skip
    return a.with_columns(
        (pl.col("cum").fill_null(0.0) - pl.col("cum0").fill_null(0.0)).alias("pay"),
        (pl.col("n").fill_null(0) - pl.col("n0").fill_null(0)).alias("npay"),
    ).drop("cum", "cum0", "n", "n0", "day0")


def _pay_events(p, c: Ctx, **gkw) -> pl.DataFrame:
    """IN2's EV_BUY events on panel ``p``: one row per (``r``, ``c``, ``owner_cik``) with
    ``dpv``, ``off``, ``bps`` and ``lb`` (as IN1), ``pay`` (the owner's own PAY, or the roster
    median of the same tier), ``own`` (the owner had a grant in the 400 days), ``ratio``
    (dpV / max(pay, $50,000)) and ``x`` (ln(1 + ratio), capped at ln 6). Events with neither
    an own grant nor a same-tier roster member are dropped. Bars through K-1 only. ``gkw``
    go to ``_grant_values``."""
    lines = _pay_buy_lines()
    dates = p.dates.astype("datetime64[D]")
    col, rk, rtd = _cols_rows(p, lines)
    ok = (col >= 0) & (rk >= 1) & (rk < p.T)
    col, rk, rtd = col[ok], rk[ok], rtd[ok]
    lines = lines.filter(pl.Series(ok))
    rpx = np.minimum(rtd, rk - 1)
    good = rpx >= 0
    px = np.full(len(rk), np.nan)
    px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        band = np.abs(lines["price"].to_numpy() / px - 1.0) <= 0.2
    lines = lines.with_columns(
        pl.Series("r", rk), pl.Series("c", col),
        (pl.col("shares") * pl.col("price")).alias("v"),
    ).filter(pl.Series(band))  # fmt: skip
    ev = lines.group_by("r", "c", "owner_cik").agg(
        pl.col("v").sum().alias("dpv"), pl.col("off").any()
    )
    ev = ev.filter(pl.col("dpv") >= MIN_VALUE).sort("r", "c", "owner_cik")
    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    mcap = np.asarray(c.fund("mcap")[r - 1, cc], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        bps = 1e4 * ev["dpv"].to_numpy() / np.where(mcap > 0, mcap, np.nan)
    ev = ev.with_columns(
        pl.Series("bps", bps), pl.Series("lb", np.minimum(np.log1p(bps), LB_CAP)),
        pl.Series("day", dates[r]).cast(pl.Date), pl.Series("eid", np.arange(ev.height)),
    )  # fmt: skip
    gv = _grant_values(p, **gkw)
    ev = _pay_at(ev, gv).sort("eid").with_columns((pl.col("npay") > 0).alias("own"))
    # owners without a grant: the median PAY of the issuer's same-tier roster members
    need = ev.filter(~pl.col("own")).select("eid", "c", "owner_cik", "day", "off")
    ros = (
        _roster_lines().with_columns(pl.Series("c", _cols_rows(p, _roster_lines())[0]))
        .filter(pl.col("c") >= 0)
        .group_by("c", "owner_cik", "known").agg(pl.col("off").last(), pl.col("nsub").any())
        .sort("c", "owner_cik", "known")
        .rename({"owner_cik": "m", "off": "m_off"})
    )  # fmt: skip
    pairs = need.join(ros.select("c", "m").unique(), on="c").filter(
        pl.col("m") != pl.col("owner_cik")
    )
    pairs = pairs.sort("day").join_asof(ros, left_on="day", right_on="known", by=["c", "m"],
                                        strategy="backward")  # fmt: skip
    pairs = pairs.filter(
        pl.col("known") > pl.col("day") - pl.duration(days=PAY_DAYS),
        ~pl.col("nsub"),
        pl.col("m_off") == pl.col("off"),
    ).select("eid", "c", "m", "day")
    med = _pay_at(pairs, gv, owner="m").group_by("eid").agg(pl.col("pay").median().alias("med"))
    ev = ev.join(med, on="eid", how="left").sort("eid")
    ev = ev.with_columns(
        pl.when(pl.col("own")).then(pl.col("pay")).otherwise(pl.col("med")).alias("pay")
    )
    ev = ev.filter(pl.col("pay").is_not_null())
    ratio = pl.col("dpv") / pl.max_horizontal(pl.col("pay"), pl.lit(PAY_FLOOR))
    ev = ev.with_columns(ratio.alias("ratio"))
    return ev.with_columns(pl.min_horizontal(pl.col("ratio").log1p(), pl.lit(R_CAP)).alias("x"))


def _pay_score(p, c: Ctx, field="x", h: int = 60, where=None, **gkw) -> np.ndarray:
    """``DEC(field, h)`` over IN2's events (``field``: a column name or a polars expression;
    ``where``: a polars filter on the events; ``gkw``: how grants are valued)."""
    ev = _pay_events(p, c, **gkw)
    if where is not None:
        ev = ev.filter(where)
    e = pl.col(field) if isinstance(field, str) else field
    x = ev.with_columns(e.cast(pl.Float64).alias("_x"))["_x"].to_numpy()
    return _dec(p, c, ev, x, h)


_N2 = "r2_in2_buy_vs_pay"
_DESC2 = (
    "IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within "
    "20% of the close, officers and directors who are people, owner-days of at least $10,000) "
    "measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants "
    "of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster "
    "median)"
)
_X = "; x = ln(1 + r) capped at ln 6"


@alpha(_N2, FAMILY, "IN2", _DESC2 + _X + ", linearly decayed over 60 sessions, summed over "
       "owners", horizon="1-3m")  # fmt: skip
def in2_main(p, c):
    return _pay_score(p, c)


@alpha(f"{_N2}__h20", FAMILY, "IN2", _DESC2 + _X + ", decayed over 20 sessions (variant a)",
       horizon="1m")  # fmt: skip
def in2_h20(p, c):
    return _pay_score(p, c, h=20)


@alpha(f"{_N2}__h120", FAMILY, "IN2", _DESC2 + _X + ", decayed over 120 sessions (variant a)",
       horizon="3-6m")  # fmt: skip
def in2_h120(p, c):
    return _pay_score(p, c, h=120)


@alpha(f"{_N2}__ge1", FAMILY, "IN2", _DESC2 + "; 1 per purchase of at least a year of equity "
       "pay (r >= 1), decayed over 60 sessions (variant b)", horizon="1-3m")  # fmt: skip
def in2_ge1(p, c):
    return _pay_score(p, c, field=pl.lit(1.0), where=pl.col("ratio") >= 1.0)


@alpha(f"{_N2}__off", FAMILY, "IN2", _DESC2 + _X + ", officers only, decayed over 60 sessions "
       "(variant c)", horizon="1-3m")  # fmt: skip
def in2_off(p, c):
    return _pay_score(p, c, where=pl.col("off"))


@alpha(f"{_N2}__dir", FAMILY, "IN2", _DESC2 + _X + ", outside directors only (the mirror of "
       "variant c), decayed over 60 sessions", horizon="1-3m")  # fmt: skip
def in2_dir(p, c):
    return _pay_score(p, c, where=~pl.col("off"))


@alpha(f"{_N2}__xlb", FAMILY, "IN2", _DESC2 + "; x = min(r, 5) x ln(1 + bps of market cap) "
       "(capped at ln 51), decayed over 60 sessions (variant d)", horizon="1-3m")  # fmt: skip
def in2_xlb(p, c):
    return _pay_score(p, c, field=pl.min_horizontal(pl.col("ratio"), 5.0) * pl.col("lb"))


@alpha(f"{_N2}__z", FAMILY, "IN2", _DESC2 + _X + ", decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_z(p, c):
    return _pay_score(p, c)


@alpha(f"{_N2}__own", FAMILY, "IN2", _DESC2 + _X + ", only buyers with a grant of their own "
       "in the 400 days (no roster fallback), decayed over 60 sessions",
       horizon="1-3m")  # fmt: skip
def in2_own(p, c):
    return _pay_score(p, c, where=pl.col("own"))


@alpha(f"{_N2}__in", FAMILY, "IN2", _DESC2 + _X + ", decayed over 60 sessions, ranked among "
       "the names with a live purchase only (does r order buyers?)", horizon="1-3m",
       gated=True)  # fmt: skip
def in2_in(p, c):
    s = _pay_score(p, c)
    return ops.gate(s, s > 0)


@alpha(f"{_N2}__large", FAMILY, "IN2", _DESC2 + _X + ", decayed over 60 sessions, traded in "
       "the more liquid half only (catalogue: adds most in ranks 1-1,000)", horizon="1-3m",
       gated=True)  # fmt: skip
def in2_large(p, c):
    return ops.gate(_pay_score(p, c), _half(c, False))


@alpha(f"{_N2}__small", FAMILY, "IN2", _DESC2 + _X + ", decayed over 60 sessions, traded in "
       "the less liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in2_small(p, c):
    return ops.gate(_pay_score(p, c), _half(c, True))


# second round: the catalogue form is flat (styled 0.13) and r does not order buyers among
# themselves (``__in``); event returns rise with r (r < 0.05: -30 bp over 40 sessions, r > 3:
# +97 bp), but officers' purchases lose (``__off``) and r adds little to IN1's market-cap
# scale in a pooled regression. As IN1, try the scale as a sign: small purchases against pay
# count against.


def _rctr(centre) -> pl.Expr:
    """ln((1 + r) / (1 + centre)) with ln(1 + r) capped at ln 6: purchases above ``centre``
    years of equity pay count for, smaller ones against (``centre``: a number or an
    expression)."""
    c0 = centre if isinstance(centre, pl.Expr) else pl.lit(float(centre))
    return pl.col("x") - (1.0 + c0).log()


_RC = "; signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6)"


@alpha(f"{_N2}__ctr0p15_z", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.15, decayed over 60 "
       "sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p15_z(p, c):
    return _pay_score(p, c, field=_rctr(0.15))


@alpha(f"{_N2}__ctr0p5_z", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 60 "
       "sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z(p, c):
    return _pay_score(p, c, field=_rctr(0.5))


@alpha(f"{_N2}__ctr1_z", FAMILY, "IN2", _DESC2 + _RC + ", centre 1 (a year of equity pay), "
       "decayed over 60 sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr1_z(p, c):
    return _pay_score(p, c, field=_rctr(1.0))


@alpha(f"{_N2}__ctr0p5", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 60 "
       "sessions", horizon="1-3m")  # fmt: skip
def in2_ctr0p5(p, c):
    return _pay_score(p, c, field=_rctr(0.5))


@alpha(f"{_N2}__ctrtier_z", FAMILY, "IN2", _DESC2 + _RC + ", centre by tier (officers 0.1, "
       "outside directors 0.75: about each tier's median r), decayed over 60 sessions, "
       "z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctrtier_z(p, c):
    return _pay_score(p, c, field=_rctr(pl.when(pl.col("off")).then(0.1).otherwise(0.75)))


@alpha(f"{_N2}__both_z", FAMILY, "IN2", _DESC2 + "; signed x = ln((1 + r) / 1.5) + ln((1 + "
       "bps of market cap) / 2) (IN1's signed scale added), decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_both_z(p, c):
    return _pay_score(p, c, field=_rctr(0.5) + pl.col("lb") - np.log(2.0))


@alpha(f"{_N2}__agree", FAMILY, "IN2", _DESC2 + "; +1 when the purchase is large against both "
       "pay (r >= 0.5) and market cap (>= 1 bp), -1 when small against both, else 0; decayed "
       "over 60 sessions", horizon="1-3m")  # fmt: skip
def in2_agree(p, c):
    big_r, big_b = pl.col("ratio") >= 0.5, pl.col("bps") >= 1.0
    return _pay_score(p, c, field=pl.when(big_r & big_b).then(1.0)
                      .when(~big_r & ~big_b).then(-1.0).otherwise(0.0))  # fmt: skip


@alpha(f"{_N2}__ge3", FAMILY, "IN2", _DESC2 + "; 1 per purchase of at least three years of "
       "equity pay (r >= 3), decayed over 60 sessions", horizon="1-3m")  # fmt: skip
def in2_ge3(p, c):
    return _pay_score(p, c, field=pl.lit(1.0), where=pl.col("ratio") >= 3.0)


@alpha(f"{_N2}__ctr0p5_z_large", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 60 "
       "sessions, z-scored, traded in the more liquid half only", horizon="1-3m",
       transform="z", gated=True)  # fmt: skip
def in2_ctr0p5_z_large(p, c):
    return ops.gate(_pay_score(p, c, field=_rctr(0.5)), _half(c, False))


@alpha(f"{_N2}__ctr0p5_z_small", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 60 "
       "sessions, z-scored, traded in the less liquid half only", horizon="1-3m",
       transform="z", gated=True)  # fmt: skip
def in2_ctr0p5_z_small(p, c):
    return ops.gate(_pay_score(p, c, field=_rctr(0.5)), _half(c, True))


# third round: the signed form works (``__ctr0p5_z`` styled 0.65 at h60, 0.50 at h0; P&L
# correlation 0.46 with IN1's main, residual Sharpe 0.28 after it, 0.46 in the more liquid
# half). Its plateau (centre, window), where it lives (officers or directors, own grants or
# the roster fallback, events with a market cap), and a fixed-dollar control.


@alpha(f"{_N2}__ctr0p3_z", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.3, decayed over 60 "
       "sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p3_z(p, c):
    return _pay_score(p, c, field=_rctr(0.3))


@alpha(f"{_N2}__ctr0p75_z", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.75, decayed over 60 "
       "sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p75_z(p, c):
    return _pay_score(p, c, field=_rctr(0.75))


@alpha(f"{_N2}__ctr0p5_z_h20", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 20 "
       "sessions, z-scored", horizon="1m", transform="z")  # fmt: skip
def in2_ctr0p5_z_h20(p, c):
    return _pay_score(p, c, field=_rctr(0.5), h=20)


@alpha(f"{_N2}__ctr0p5_z_h120", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 120 "
       "sessions, z-scored", horizon="3-6m", transform="z")  # fmt: skip
def in2_ctr0p5_z_h120(p, c):
    return _pay_score(p, c, field=_rctr(0.5), h=120)


@alpha(f"{_N2}__ctr0p5_z_off", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, officers only, "
       "decayed over 60 sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z_off(p, c):
    return _pay_score(p, c, field=_rctr(0.5), where=pl.col("off"))


@alpha(f"{_N2}__ctr0p5_z_dir", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, outside directors "
       "only, decayed over 60 sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z_dir(p, c):
    return _pay_score(p, c, field=_rctr(0.5), where=~pl.col("off"))


@alpha(f"{_N2}__ctr0p5_z_own", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, only buyers with a "
       "grant of their own (no roster fallback), decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z_own(p, c):
    return _pay_score(p, c, field=_rctr(0.5), where=pl.col("own"))


@alpha(f"{_N2}__ctr0p5_z_mcap", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, only purchases "
       "with a market cap at K-1 (IN1's event set), decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z_mcap(p, c):
    return _pay_score(p, c, field=_rctr(0.5), where=pl.col("lb").is_finite())


@alpha(f"{_N2}__usd_z", FAMILY, "IN2", _DESC2 + "; control for the pay scale: the same signed "
       "form with a fixed $200,000 in place of PAY, ln((1 + value / $200,000) / 1.5) (ln(1 + "
       "...) capped at ln 6), decayed over 60 sessions, z-scored", horizon="1-3m",
       transform="z")  # fmt: skip
def in2_usd_z(p, c):
    fx = pl.min_horizontal((pl.col("dpv") / 200_000.0).log1p(), pl.lit(R_CAP)) - np.log(1.5)
    return _pay_score(p, c, field=fx)


# fourth round: a plateau over the centre (0.5-1) and the window (20-120 sessions); both
# tiers positive; own grants alone keep it; a fixed-dollar denominator does not (``__usd_z``
# 0.26). Robustness of PAY's definition (option value, awards reported at market prices) and
# the 20-session window in the more liquid half, where IN2 adds most to IN1.


@alpha(f"{_N2}__ctr0p5_z_opt0p25", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, options valued "
       "at 0.25 of the stock price, decayed over 60 sessions, z-scored", horizon="1-3m",
       transform="z")  # fmt: skip
def in2_ctr0p5_z_opt0p25(p, c):
    return _pay_score(p, c, field=_rctr(0.5), opt=0.25)


@alpha(f"{_N2}__ctr0p5_z_opt0p5", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, options valued "
       "at 0.5 of the stock price, decayed over 60 sessions, z-scored", horizon="1-3m",
       transform="z")  # fmt: skip
def in2_ctr0p5_z_opt0p5(p, c):
    return _pay_score(p, c, field=_rctr(0.5), opt=0.5)


@alpha(f"{_N2}__ctr0p5_z_fmv", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, PAY also counting "
       "stock awards reported at a price near the market, decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z_fmv(p, c):
    return _pay_score(p, c, field=_rctr(0.5), fmv=True)


@alpha(f"{_N2}__ctr0p5_z_h40", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over 40 "
       "sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p5_z_h40(p, c):
    return _pay_score(p, c, field=_rctr(0.5), h=40)


@alpha(f"{_N2}__ctr0p5_z_h20_large", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, decayed over "
       "20 sessions, z-scored, traded in the more liquid half only", horizon="1m",
       transform="z", gated=True)  # fmt: skip
def in2_ctr0p5_z_h20_large(p, c):
    return ops.gate(_pay_score(p, c, field=_rctr(0.5), h=20), _half(c, False))


# fifth round: counting stock awards reported at market prices in PAY helps (``__ctr0p5_z_fmv``
# 0.77 vs 0.65); the option value does not matter. The plateau of that definition.


@alpha(f"{_N2}__ctr0p3_z_fmv", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.3, PAY also counting "
       "stock awards reported at a price near the market, decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr0p3_z_fmv(p, c):
    return _pay_score(p, c, field=_rctr(0.3), fmv=True)


@alpha(f"{_N2}__ctr1_z_fmv", FAMILY, "IN2", _DESC2 + _RC + ", centre 1, PAY also counting stock "
       "awards reported at a price near the market, decayed over 60 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in2_ctr1_z_fmv(p, c):
    return _pay_score(p, c, field=_rctr(1.0), fmv=True)


@alpha(f"{_N2}__ctr0p5_z_fmv_h20", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, PAY also "
       "counting stock awards reported at a price near the market, decayed over 20 sessions, "
       "z-scored", horizon="1m", transform="z")  # fmt: skip
def in2_ctr0p5_z_fmv_h20(p, c):
    return _pay_score(p, c, field=_rctr(0.5), h=20, fmv=True)


@alpha(f"{_N2}__ctr0p5_z_fmv_large", FAMILY, "IN2", _DESC2 + _RC + ", centre 0.5, PAY also "
       "counting stock awards reported at a price near the market, decayed over 60 sessions, "
       "z-scored, traded in the more liquid half only", horizon="1-3m", transform="z",
       gated=True)  # fmt: skip
def in2_ctr0p5_z_fmv_large(p, c):
    return ops.gate(_pay_score(p, c, field=_rctr(0.5), fmv=True), _half(c, False))


# =========================================================================== IN5 buy_breadth
# IN5 ``buy_breadth``: one buyer may have private reasons; several insiders buying within weeks
# share a view of the firm, and the share of the roster buying says how widely it is held.
# Events are IN1's EV_BUY owner-days (same lines, price band, $10,000 floor; ``_ev5``).
# ``NB(t)`` = distinct owners with an event whose K is in (t - W, t], CEO, CFO, COO, president
# or chair counted twice; ``ROSTER`` (catalogue I4) = officers and directors who are people
# with a Form 3/4/5 known in the 400 calendar days up to t whose latest filing is not flagged
# "no longer subject to Section 16" (IN2's ``_roster_lines``). Catalogue score: NB /
# sqrt(|ROSTER| + 1) where NB >= 2, else 0; a session with fewer than 20 universe names with a
# non-zero score is NaN for every name (catalogue I7).
# Report: docs/alpha_research/reports/insider_trades/IN5.md.
# Timing: as IN1 (an event counts from K, public by 15:30; its price band and market cap use
# bars through K-1); roster filings count from their own K. Look-back: W - 1 <= 59 sessions of
# events (each reading bars 63 sessions before it at most), 400 calendar days of roster
# filings, and for the seasonal variant the same windows 252, 504 and 756 sessions back
# (at most 756 + 59 sessions).

W5 = 30  # NB window, sessions
TIGHT5 = 5  # variant (c): buyers' trade dates within 5 sessions of each other
ROSTER_DAYS = 400  # calendar days of roster filings (catalogue I4)


def _ev5(p, c: Ctx, xsame: bool = False) -> pl.DataFrame:
    """IN1's EV_BUY owner-day events (``_buy_lines``, the +-20% price band on the reference
    close of K-1 or earlier, at least $10,000): one row per (``r``, ``c``, ``owner_cik``) with
    ``dpv``, ``top``, ``td0`` and ``td1`` (rows of the first and last trade dates: the session
    on or before each) and ``bps`` (value in bp of the market cap at K-1; NaN without one).
    ``xsame``: drop lines whose (trade date, price to the cent) another owner of the issuer
    also reported (insiders buying together at one price: an offering or placement), using
    only lines known by the line's own K."""
    lines = _buy_lines()
    col, rk, rtd = _cols_rows(p, lines)
    ok = (col >= 0) & (rk >= 1) & (rk < p.T)
    col, rk, rtd = col[ok], rk[ok], rtd[ok]
    lines = lines.filter(pl.Series(ok))
    rpx = np.minimum(rtd, rk - 1)
    good = rpx >= 0
    px = np.full(len(rk), np.nan)
    px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        band = np.abs(lines["price"].to_numpy() / px - 1.0) <= 0.2
    lines = lines.with_columns(
        pl.Series("r", rk), pl.Series("c", col), pl.Series("td", rtd),
        (pl.col("shares") * pl.col("price")).alias("v"),
    ).filter(pl.Series(band))  # fmt: skip
    if xsame:
        # owners at the same (column, trade date, price) known by this line's K
        k = ["c", "td", "pc"]
        lines = lines.with_columns((pl.col("price") * 100).round().cast(pl.Int64).alias("pc"))
        first = lines.group_by(k + ["owner_cik"]).agg(pl.col("r").min().alias("r0"))
        pairs = lines.select(k + ["r", "owner_cik"]).unique().join(first, on=k, suffix="_o")
        n = (
            pairs.filter(pl.col("r0") <= pl.col("r"))
            .group_by(k + ["r", "owner_cik"])
            .agg(pl.col("owner_cik_o").n_unique().alias("nown"))
        )
        lines = lines.join(n, on=k + ["r", "owner_cik"], how="left").filter(
            pl.col("nown").fill_null(1) < 2
        )
    ev = lines.group_by("r", "c", "owner_cik").agg(
        pl.col("v").sum().alias("dpv"), pl.col("top").any(),
        pl.col("td").min().alias("td0"), pl.col("td").max().alias("td1"),
    )  # fmt: skip
    ev = ev.filter(pl.col("dpv") >= MIN_VALUE).sort("r", "c", "owner_cik")
    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    mcap = np.asarray(c.fund("mcap")[r - 1, cc], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        bps = 1e4 * ev["dpv"].to_numpy() / np.where(mcap > 0, mcap, np.nan)
    return ev.with_columns(pl.Series("bps", bps))


def _live_owners(p, ev: pl.DataFrame, w: int) -> np.ndarray:
    """(T, N) int32: at row t, the number of distinct owners per column with an event in ``ev``
    whose row is in (t - w, t] (the union of each owner's windows [r, r + w))."""
    out = np.zeros((p.T + 1, p.N), dtype=np.int32)
    if ev.height:
        f = ev.select("r", "c", "owner_cik").unique().sort("c", "owner_cik", "r")
        gap = pl.col("r").diff().over("c", "owner_cik")
        f = f.with_columns((gap.is_null() | (gap >= w)).cum_sum().alias("b"))
        b = f.group_by("b").agg(pl.col("c").first(), pl.col("r").min().alias("s"),
                                pl.col("r").max().alias("e"))  # fmt: skip
        cc, s = b["c"].to_numpy(), b["s"].to_numpy()
        e = np.minimum(b["e"].to_numpy() + w, p.T)
        np.add.at(out, (s, cc), 1)
        np.add.at(out, (e, cc), -1)
    return np.cumsum(out, axis=0, dtype=np.int32)[: p.T]


def _nb(p, c: Ctx, w: int = W5, top2: bool = True, where=None, xsame: bool = False) -> np.ndarray:
    """``NB``: distinct buyers with an event in (t - w, t], TOP owners counted twice when
    ``top2`` (``where``: a polars filter on the events; ``xsame``: see ``_ev5``). float32."""
    ev = _ev5(p, c, xsame)
    if where is not None:
        ev = ev.filter(where)
    nb = _live_owners(p, ev, w)
    if top2:
        nb = nb + _live_owners(p, ev.filter(pl.col("top")), w)
    return nb.astype(np.float32)


def _roster(p, c: Ctx) -> np.ndarray:
    """(T, N) float32 ``|ROSTER|``: officers and directors who are people with a Form 3/4/5
    known (first session on or after ``known``) in the 400 calendar days up to t, whose latest
    such filing is not flagged "no longer subject to Section 16"."""

    def build():
        ro = _roster_lines()
        col, rk, _ = _cols_rows(p, ro)
        dates = p.dates.astype("datetime64[D]")
        end = ro["known"].to_numpy().astype("datetime64[D]") + np.timedelta64(ROSTER_DAYS, "D")
        stop = np.searchsorted(dates, end, "left")  # first session >= known + 400 days
        f = (
            ro.select("owner_cik", "nsub")
            .with_columns(pl.Series("c", col), pl.Series("r", rk), pl.Series("x", stop))
            .filter((pl.col("c") >= 0) & (pl.col("r") < p.T))
            .group_by("c", "owner_cik", "r")
            .agg(pl.col("nsub").any(), pl.col("x").max())
            .sort("c", "owner_cik", "r")
        )
        nxt = pl.col("r").shift(-1).over("c", "owner_cik").fill_null(p.T)
        f = f.with_columns(pl.min_horizontal(pl.col("x"), nxt).alias("x"))
        f = f.filter(~pl.col("nsub") & (pl.col("x") > pl.col("r")))
        out = np.zeros((p.T + 1, p.N), dtype=np.int32)
        cc = f["c"].to_numpy()
        np.add.at(out, (f["r"].to_numpy(), cc), 1)
        np.add.at(out, (np.minimum(f["x"].to_numpy(), p.T), cc), -1)
        return np.cumsum(out, axis=0, dtype=np.int32)[: p.T].astype(np.float32)

    return c.get("r2in5_roster", build)


def _thin(c: Ctx, s: np.ndarray, live: np.ndarray) -> np.ndarray:
    """``s`` (float32) with NaN on every session with fewer than ``MIN_LIVE`` universe names
    in ``live`` (catalogue I7; no position, not a 0 book)."""
    s = s.astype(np.float32)
    s[(live & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return s


def _breadth(p, c: Ctx, w: int = W5, top2: bool = True, where=None, k: int = 2,
             denom: str = "sqrt", xsame: bool = False) -> np.ndarray:  # fmt: skip
    """NB / sqrt(|ROSTER| + 1) (``denom`` "sqrt"; "lin": / (|ROSTER| + 1); "none": NB) where
    NB >= ``k``, else 0."""
    nb = _nb(p, c, w, top2, where, xsame)
    if denom == "none":
        d = np.float32(1.0)
    else:
        r1 = _roster(p, c) + np.float32(1.0)
        d = np.sqrt(r1) if denom == "sqrt" else r1
    live = nb >= k
    return _thin(c, np.where(live, nb / d, np.float32(0.0)), live)


_N5 = "r2_in5_buy_breadth"
_DESC5 = (
    "IN5: how many insiders are buying. NB = distinct officers and directors (people) with a "
    "discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, "
    "no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, "
    "COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 "
    "known in the 400 days up to t"
)


@alpha(_N5, FAMILY, "IN5", _DESC5 + "; score NB / sqrt(ROSTER + 1) where NB >= 2, else 0; "
       "W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_main(p, c):
    return _breadth(p, c)


@alpha(f"{_N5}__w10", FAMILY, "IN5", _DESC5 + "; score NB / sqrt(ROSTER + 1) where NB >= 2; "
       "W = 10 sessions (variant a)", horizon="weeks")  # fmt: skip
def in5_w10(p, c):
    return _breadth(p, c, w=10)


@alpha(f"{_N5}__w60", FAMILY, "IN5", _DESC5 + "; score NB / sqrt(ROSTER + 1) where NB >= 2; "
       "W = 60 sessions (variant a)", horizon="1-3m")  # fmt: skip
def in5_w60(p, c):
    return _breadth(p, c, w=60)


@alpha(f"{_N5}__ge3", FAMILY, "IN5", _DESC5 + "; 1 where NB >= 3, else 0; W = 30 sessions "
       "(variant b)", horizon="1-3m")  # fmt: skip
def in5_ge3(p, c):
    nb = _nb(p, c)
    return _thin(c, (nb >= 3).astype(np.float32), nb >= 3)


def _tight(p, c: Ctx, w: int = W5, gap: int = TIGHT5, top2: bool = True) -> np.ndarray:
    """Variant (c): at row t the largest tight cluster known by then among events with K in
    (t - w, t]: for each event e, the distinct owners (TOP twice) with an event of the same
    column known at most w - 1 sessions before e (and not after it) whose first trade date
    is within ``gap`` sessions of e's; float32."""
    ev = _ev5(p, c).select("r", "c", "owner_cik", "top", "td0").with_row_index("e")
    o = ev.rename({"r": "r2", "owner_cik": "o2", "top": "top2", "td0": "td2"}).drop("e")
    j = ev.join(o, on="c").filter(
        (pl.col("r2") <= pl.col("r")) & (pl.col("r2") > pl.col("r") - w)
        & ((pl.col("td2") - pl.col("td0")).abs() <= gap)
    )  # fmt: skip
    wt = pl.when(pl.col("top2") & top2).then(2).otherwise(1)
    n = (
        j.group_by("e", "o2").agg(pl.col("r").first(), pl.col("c").first(), wt.max().alias("wt"))
        .group_by("e").agg(pl.col("r").first(), pl.col("c").first(), pl.col("wt").sum().alias("n"))
    )  # fmt: skip
    out = np.zeros((p.T, p.N), dtype=np.float32)
    r, cc, x = n["r"].to_numpy(), n["c"].to_numpy(), n["n"].to_numpy().astype(np.float32)
    for a in range(w):
        m = r + a < p.T
        np.maximum.at(out, (r[m] + a, cc[m]), x[m])
    return out


@alpha(f"{_N5}__tight", FAMILY, "IN5", _DESC5 + "; tight cluster: buyers whose first trade "
       "dates are within 5 sessions of each other (variant c), count / sqrt(ROSTER + 1) where "
       ">= 2; W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_tight(p, c):
    nb = _tight(p, c)
    live = nb >= 2
    s = np.where(live, nb / np.sqrt(_roster(p, c) + np.float32(1.0)), np.float32(0.0))
    return _thin(c, s, live)


@alpha(f"{_N5}__nb", FAMILY, "IN5", _DESC5 + "; NB alone, including single buyers, not scaled "
       "by the roster (variant d; the control for the buyer count); W = 30 sessions",
       horizon="1-3m")  # fmt: skip
def in5_nb(p, c):
    return _breadth(p, c, k=1, denom="none")


@alpha(f"{_N5}__seas", FAMILY, "IN5", _DESC5 + "; NB minus SEAS(NB), the mean NB of the "
       "windows ending 252, 504 and 756 sessions before (variant e); W = 30 sessions",
       horizon="1-3m")  # fmt: skip
def in5_seas(p, c):
    nb = _nb(p, c)
    seas = (ops.delay(nb, 252) + ops.delay(nb, 504) + ops.delay(nb, 756)) / np.float32(3.0)
    s = nb - seas
    live = np.isfinite(s) & (s != 0)
    return _thin(c, np.where(np.isfinite(s), s, np.float32(0.0)), live)


@alpha(f"{_N5}__frac", FAMILY, "IN5", _DESC5 + "; the share of the roster buying, NB / (ROSTER "
       "+ 1) where NB >= 2; W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_frac(p, c):
    return _breadth(p, c, denom="lin")


@alpha(f"{_N5}__eq", FAMILY, "IN5", _DESC5.replace(", CEO, CFO, COO, president or chair counted "
       "twice", "") + " (every buyer counted once); score NB / sqrt(ROSTER + 1) where NB >= 2; "
       "W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_eq(p, c):
    return _breadth(p, c, top2=False)


def _signed(p, c: Ctx, w: int = W5, top2: bool = True, centre: float = 1.5, where=None):
    """ln(NB / centre) where NB >= 1, else 0: single buyers count against, clusters for."""
    nb = _nb(p, c, w, top2, where)
    live = nb >= 1
    with np.errstate(divide="ignore"):
        s = np.where(live, np.log(np.maximum(nb, 1.0) / np.float32(centre)), np.float32(0.0))
    return _thin(c, s, live)


_SG = "; signed ln(NB / 1.5) where NB >= 1, else 0: a single buyer counts against, two or more for"


@alpha(f"{_N5}__sgn", FAMILY, "IN5", _DESC5 + _SG + "; W = 30 sessions", horizon="1-3m")
def in5_sgn(p, c):
    return _signed(p, c)


@alpha(f"{_N5}__sgn_z", FAMILY, "IN5", _DESC5 + _SG + "; W = 30 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in5_sgn_z(p, c):
    return _signed(p, c)


@alpha(f"{_N5}__big", FAMILY, "IN5", _DESC5 + "; only purchases of at least 1 bp of market cap "
       "(IN1's scale) count; NB / sqrt(ROSTER + 1) where NB >= 2; W = 30 sessions",
       horizon="1-3m")  # fmt: skip
def in5_big(p, c):
    return _breadth(p, c, where=pl.col("bps") >= 1.0)


@alpha(f"{_N5}__in", FAMILY, "IN5", _DESC5 + "; NB / sqrt(ROSTER + 1) where NB >= 2, ranked "
       "among names with at least one live buyer only (does breadth order buyers?); W = 30 "
       "sessions", horizon="1-3m", gated=True)  # fmt: skip
def in5_in(p, c):
    nb = _nb(p, c)
    s = np.where(nb >= 2, nb / np.sqrt(_roster(p, c) + np.float32(1.0)), np.float32(0.0))
    return _thin(c, ops.gate(s, nb >= 1), nb >= 1)


@alpha(f"{_N5}__small", FAMILY, "IN5", _DESC5 + "; NB / sqrt(ROSTER + 1) where NB >= 2, traded "
       "in the less liquid half only; W = 30 sessions", horizon="1-3m", gated=True)  # fmt: skip
def in5_small(p, c):
    return ops.gate(_breadth(p, c), _half(c, True))


@alpha(f"{_N5}__large", FAMILY, "IN5", _DESC5 + "; NB / sqrt(ROSTER + 1) where NB >= 2, traded "
       "in the more liquid half only; W = 30 sessions", horizon="1-3m", gated=True)  # fmt: skip
def in5_large(p, c):
    return ops.gate(_breadth(p, c), _half(c, False))


# second round: clusters lose against single buyers (``__sgn`` -0.56: forward 40-session excess
# return 2012-2021 is +9 bp for one buyer, -97 bp for two, -185 bp for five or more), mostly
# where the cluster's purchases are small for the company; the seasonal excess (``__seas``,
# 0.86 at h60, both sides paying) is the one reading that works. Its plateau and its two legs
# (buying now that is new for the season; habitual buyers now silent), the roster scale on it,
# breadth signed by IN1's market-cap scale, and clusters without same-price group purchases.


def _seas(p, c: Ctx, w: int = W5, top2: bool = True, lags=(252, 504, 756), leg: str = "both",
          roster: bool = False) -> np.ndarray:  # fmt: skip
    """NB - SEAS(NB), SEAS = the mean NB of the windows ending ``lags`` sessions before (all
    lags inside the panel, else no score). ``leg`` "new": NB where SEAS = 0, else 0; "hist":
    -SEAS where NB = 0, else 0. ``roster``: divided by sqrt(|ROSTER| + 1)."""
    nb = _nb(p, c, w, top2)
    seas = sum(ops.delay(nb, k) for k in lags) / np.float32(len(lags))
    if leg == "new":
        s = np.where(seas == 0, nb, np.float32(0.0))
    elif leg == "hist":
        s = np.where(nb == 0, -seas, np.float32(0.0))
    else:
        s = nb - seas
    if roster:
        s = s / np.sqrt(_roster(p, c) + np.float32(1.0))
    s = np.where(np.isfinite(seas), s, np.float32(np.nan))
    live = np.isfinite(s) & (s != 0)
    return _thin(c, np.where(np.isfinite(s), s, np.float32(0.0)), live)


_SE = "; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before"


@alpha(f"{_N5}__seas_w10", FAMILY, "IN5", _DESC5 + _SE + "; W = 10 sessions", horizon="1-3m")
def in5_seas_w10(p, c):
    return _seas(p, c, w=10)


@alpha(f"{_N5}__seas_w60", FAMILY, "IN5", _DESC5 + _SE + "; W = 60 sessions", horizon="1-3m")
def in5_seas_w60(p, c):
    return _seas(p, c, w=60)


@alpha(f"{_N5}__seas1", FAMILY, "IN5", _DESC5 + "; NB minus NB of the window ending 252 "
       "sessions before (one year only); W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_seas1(p, c):
    return _seas(p, c, lags=(252,))


@alpha(f"{_N5}__seas_z", FAMILY, "IN5", _DESC5 + _SE + "; W = 30 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in5_seas_z(p, c):
    return _seas(p, c)


@alpha(f"{_N5}__seas_new", FAMILY, "IN5", _DESC5 + "; NB where SEAS(NB) = 0 (no buying in the "
       "same windows 252, 504, 756 sessions before), else 0: the new-for-the-season leg; W = 30 "
       "sessions", horizon="1-3m")  # fmt: skip
def in5_seas_new(p, c):
    return _seas(p, c, leg="new")


@alpha(f"{_N5}__seas_hist", FAMILY, "IN5", _DESC5 + "; -SEAS(NB) where NB = 0, else 0: the "
       "habitual buyers who are silent now (windows ending 252, 504, 756 sessions before); "
       "W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_seas_hist(p, c):
    return _seas(p, c, leg="hist")


@alpha(f"{_N5}__seas_eq", FAMILY, "IN5", _DESC5 + _SE + "; every buyer counted once; W = 30 "
       "sessions", horizon="1-3m")  # fmt: skip
def in5_seas_eq(p, c):
    return _seas(p, c, top2=False)


@alpha(f"{_N5}__seas_ros", FAMILY, "IN5", _DESC5 + _SE + ", divided by sqrt(ROSTER + 1); W = 30 "
       "sessions", horizon="1-3m")  # fmt: skip
def in5_seas_ros(p, c):
    return _seas(p, c, roster=True)


@alpha(f"{_N5}__netbig", FAMILY, "IN5", _DESC5 + "; signed breadth: distinct buyers of at least "
       "1 bp of market cap minus distinct buyers of less (IN1's scale), TOP twice; W = 30 "
       "sessions", horizon="1-3m")  # fmt: skip
def in5_netbig(p, c):
    big = _nb(p, c, where=pl.col("bps") >= 1.0)
    small = _nb(p, c, where=pl.col("bps") < 1.0)
    s = big - small
    live = (big + small) > 0
    return _thin(c, s, live)


@alpha(f"{_N5}__xsame", FAMILY, "IN5", _DESC5 + "; without purchases that another insider of "
       "the issuer reported at the same trade date and price (group purchases in an offering "
       "or placement); NB / sqrt(ROSTER + 1) where NB >= 2; W = 30 sessions",
       horizon="1-3m")  # fmt: skip
def in5_xsame(p, c):
    return _breadth(p, c, xsame=True)


@alpha(f"{_N5}__xsame_nb", FAMILY, "IN5", _DESC5 + "; without same-date same-price group "
       "purchases; NB alone including single buyers; W = 30 sessions", horizon="1-3m")  # fmt: skip
def in5_xsame_nb(p, c):
    return _breadth(p, c, k=1, denom="none", xsame=True)


# third round: SEAS works through its "habitual buyers now silent" leg (``__seas_hist`` 0.83 at
# h0 and h60, P&L correlation with IN1/IN2 near 0); the new-for-the-season leg is weak. Is it
# the season? The same legs against off-season windows (126, 378, 630 sessions back) and
# against all past windows (every 63 sessions to 756), the window plateau of the silent leg,
# and the size halves.

_OFF = (126, 378, 630)  # half a year off each seasonal lag
_PAST = tuple(range(63, 757, 63))  # every quarter back to three years


@alpha(f"{_N5}__offseas", FAMILY, "IN5", _DESC5 + "; control for the season: NB minus the mean NB "
       "of the windows ending 126, 378 and 630 sessions before (off-season); W = 30 sessions",
       horizon="1-3m")  # fmt: skip
def in5_offseas(p, c):
    return _seas(p, c, lags=_OFF)


@alpha(f"{_N5}__offseas_hist", FAMILY, "IN5", _DESC5 + "; control for the season: -(mean NB of "
       "the windows ending 126, 378 and 630 sessions before) where NB = 0, else 0; W = 30 "
       "sessions", horizon="1-3m")  # fmt: skip
def in5_offseas_hist(p, c):
    return _seas(p, c, lags=_OFF, leg="hist")


@alpha(f"{_N5}__past_hist", FAMILY, "IN5", _DESC5 + "; past buying in general: -(mean NB of the "
       "windows ending every 63 sessions from 63 to 756 before) where NB = 0, else 0; W = 30 "
       "sessions", horizon="1-3m")  # fmt: skip
def in5_past_hist(p, c):
    return _seas(p, c, lags=_PAST, leg="hist")


@alpha(f"{_N5}__seas_hist_w10", FAMILY, "IN5", _DESC5 + "; -SEAS(NB) where NB = 0, else 0 "
       "(windows ending 252, 504, 756 sessions before); W = 10 sessions", horizon="1-3m")  # fmt: skip
def in5_seas_hist_w10(p, c):
    return _seas(p, c, w=10, leg="hist")


@alpha(f"{_N5}__seas_hist_w60", FAMILY, "IN5", _DESC5 + "; -SEAS(NB) where NB = 0, else 0 "
       "(windows ending 252, 504, 756 sessions before); W = 60 sessions", horizon="1-3m")  # fmt: skip
def in5_seas_hist_w60(p, c):
    return _seas(p, c, w=60, leg="hist")


@alpha(f"{_N5}__seas_small", FAMILY, "IN5", _DESC5 + _SE + "; W = 30 sessions, traded in the less "
       "liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in5_seas_small(p, c):
    return ops.gate(_seas(p, c), _half(c, True))


@alpha(f"{_N5}__seas_large", FAMILY, "IN5", _DESC5 + _SE + "; W = 30 sessions, traded in the more "
       "liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in5_seas_large(p, c):
    return ops.gate(_seas(p, c), _half(c, False))


@alpha(f"{_N5}__seas_hist_small", FAMILY, "IN5", _DESC5 + "; -SEAS(NB) where NB = 0, else 0; W = "
       "30 sessions, traded in the less liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in5_seas_hist_small(p, c):
    return ops.gate(_seas(p, c, leg="hist"), _half(c, True))


@alpha(f"{_N5}__seas_hist_large", FAMILY, "IN5", _DESC5 + "; -SEAS(NB) where NB = 0, else 0; W = "
       "30 sessions, traded in the more liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in5_seas_hist_large(p, c):
    return ops.gate(_seas(p, c, leg="hist"), _half(c, False))


# =========================================================================== IN10 buy_dip
# IN10 ``buy_dip``: after a sharp fall nobody knows whether it is news or noise; an insider who
# buys within days says the fall was overdone, and the sellers are slow to come back. Events
# are IN1's EV_BUY owner-days (``_ev5``: code P, no 10b5-1 flag, priced within 20% of the
# reference close, officers and directors who are people) of at least $25,000. The fall is
# catalogue I2's ``Z(td_first - L, td_first - 1)``: the sum of the abnormal log return ``ar``
# (log return minus the 2-digit SIC mean, ``Ctx.rel_lr``; minus the equal-weighted market
# where the industry has under 3 members) over the L sessions before the first trade date,
# divided by sigma63 (the standard deviation of ``ar`` over the 63 sessions before the window)
# times sqrt(L). Catalogue score: events with Z <= -2, x = min(-Z, 4) / 2, DEC(x, 20); names
# with no live event score 0, and a session with fewer than 20 live names is NaN for every
# name (catalogue I7: no position).
# Report: docs/alpha_research/reports/insider_trades/IN10.md.
# Timing: an event counts from K (public by 15:30) and is traded at the close of K. The first
# trade date is on or before K (trans_date <= filed <= known), so the fall window ends at
# td_first - 1 <= K - 1: it reads only bars before the filing became known (``__k`` measures it
# to K - 1 itself). Purchases whose first trade is more than 63 sessions before K are dropped.
# Look-back: H - 1 <= 39 sessions of events, each reading at most 63 sessions back to its first
# trade, then L <= 63 sessions of fall and 63 of sigma: at most 39 + 63 + 63 + 63 + 1 = 229.

DIP_MIN = 25_000.0  # catalogue IN10: dpV >= $25,000
DIP_STALE = 63  # sessions from the first trade date to K at most


def _ar(c: Ctx) -> np.ndarray:
    """(T, N) abnormal log return (catalogue I2's ``ar``): the log return minus the 2-digit SIC
    mean (``rel_lr``), or minus the log of the equal-weighted market return where the industry
    mean is missing. Row t contains the close of t."""

    def build():
        lr, rel = c.lr, c.rel_lr
        mk = np.log1p(np.asarray(c.mkt, dtype=np.float64)).astype(lr.dtype)[:, None]
        return np.where(np.isfinite(rel), rel, lr - mk)

    return c.get("r2in10_ar", build)


def _ar_cs(c: Ctx) -> np.ndarray:
    """(T, N) float64 running sum of ``ar`` (missing returns count 0)."""
    return c.get("r2in10_cs", lambda: np.cumsum(np.nan_to_num(_ar(c)), axis=0,
                                                dtype=np.float64), double=True)  # fmt: skip


def _sig63(c: Ctx) -> np.ndarray:
    """sigma63 at row a: the standard deviation of ``ar`` over a - 63 .. a - 1."""
    return c.get("r2in10_sig", lambda: ops.delay(ops.ts_std(_ar(c), 63), 1))


def _zev(c: Ctx, a: np.ndarray, b: np.ndarray, col: np.ndarray) -> np.ndarray:
    """``Z(a, b)`` = (sum of ``ar`` over rows a .. b) / (sigma63[a] sqrt(b - a + 1)) per
    event; NaN where a < 1."""
    cs, sig = _ar_cs(c), _sig63(c)
    z = np.full(len(a), np.nan)
    ok = (a >= 1) & (b >= a)
    a, b, col = a[ok], b[ok], col[ok]
    with np.errstate(invalid="ignore", divide="ignore"):
        s = np.asarray(sig[a, col], dtype=np.float64)
        z[ok] = (cs[b, col] - cs[a - 1, col]) / (np.where(s > 0, s, np.nan) * np.sqrt(b - a + 1))
    return z


def _zpanel(c: Ctx, w: int) -> np.ndarray:
    """(T, N) ``Z(t - w, t - 1)``: the fall over the w sessions before t, through t - 1."""

    def build():
        cs = _ar_cs(c)
        car = np.full(cs.shape, np.nan)
        car[w + 1 :] = cs[w:-1] - cs[: -w - 1]
        with np.errstate(invalid="ignore", divide="ignore"):
            s = ops.delay(_sig63(c), w).astype(np.float64)
            z = car / (np.where(s > 0, s, np.nan) * np.sqrt(w))
        return z.astype(np.float32)

    return c.get(f"r2in10_z{w}", build)


def _ev10(p, c: Ctx, w: int = 10, anchor: str = "td") -> pl.DataFrame:
    """IN1's EV_BUY owner-days (``_ev5``) with ``z``: the fall Z over the w sessions before the
    first trade date (``anchor`` "td") or before K ("k"); purchases first traded more than
    ``DIP_STALE`` sessions before K dropped."""
    ev = _ev5(p, c).filter(pl.col("r") - pl.col("td0") <= DIP_STALE)
    r, cc, td = ev["r"].to_numpy(), ev["c"].to_numpy(), ev["td0"].to_numpy()
    # the first trade is on or before K in the data (trans_date <= filed <= known); the
    # minimum keeps the fall before K even for a line that broke that rule
    end = (np.minimum(td, r) if anchor == "td" else r) - 1
    return ev.with_columns(pl.Series("z", _zev(c, end - w + 1, end, cc)))


def _dip(p, c: Ctx, w: int = 10, thr: float = -2.0, h: int = 20, anchor: str = "td",
         vmin: float = DIP_MIN, where=None, x: str = "cat") -> np.ndarray:  # fmt: skip
    """DEC(x, h) over EV_BUY events of at least ``vmin`` (``where``: a polars filter on them).
    ``x`` "cat": min(-Z, 4) / 2 where Z <= ``thr``, else no event (catalogue); "one": 1 where
    Z <= thr; "sgn": clip(-Z, -4, 4) / 2 on every purchase; "nofall": 1 where Z > thr."""
    ev = _ev10(p, c, w, anchor).filter(pl.col("dpv") >= vmin)
    if where is not None:
        ev = ev.filter(where)
    z = ev["z"].to_numpy()
    with np.errstate(invalid="ignore"):
        if x == "cat":
            xv = np.where(z <= thr, np.minimum(-z, 4.0) / 2.0, 0.0)
        elif x == "one":
            xv = np.where(z <= thr, 1.0, 0.0)
        elif x == "sgn":
            xv = np.clip(-z, -4.0, 4.0) / 2.0
        else:
            xv = np.where(z > thr, 1.0, 0.0)
    return _dec(p, c, ev, xv, h)


def _falls(p, c: Ctx, w: int = 10, thr: float = -2.0, h: int = 20) -> np.ndarray:
    """The same falls with or without a purchase: DEC(min(-Z, 4) / 2, h) over the sessions t of
    universe names where Z(t - w, t - 1) <= ``thr`` first (not at t - 1)."""
    z = _zpanel(c, w)
    on = (z <= thr) & c.univ
    prev = np.zeros_like(on)
    prev[1:] = z[:-1] <= thr
    r, cc = np.nonzero(on & ~prev)
    ev = pl.DataFrame({"r": r, "c": cc})
    return _dec(p, c, ev, np.minimum(-z[r, cc].astype(np.float64), 4.0) / 2.0, h)


_N10 = "r2_in10_buy_dip"
_DESC10 = (
    "IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's "
    "EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who "
    "are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over "
    "the L sessions before the first trade date / (sigma63 sqrt(L))"
)
_CAT10 = "; events with Z <= -2, x = min(-Z, 4) / 2"


@alpha(_N10, FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 10, linearly decayed over 20 sessions "
       "(catalogue)", horizon="weeks")  # fmt: skip
def in10_main(p, c):
    return _dip(p, c)


@alpha(f"{_N10}__f5", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 5 (variant a), decayed over 20 "
       "sessions", horizon="weeks")  # fmt: skip
def in10_f5(p, c):
    return _dip(p, c, w=5)


@alpha(f"{_N10}__f21", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 21 (variant a), decayed over 20 "
       "sessions", horizon="weeks")  # fmt: skip
def in10_f21(p, c):
    return _dip(p, c, w=21)


@alpha(f"{_N10}__thr1p5", FAMILY, "IN10", _DESC10 + "; events with Z <= -1.5 (variant b), x = "
       "min(-Z, 4) / 2, L = 10, decayed over 20 sessions", horizon="weeks")  # fmt: skip
def in10_thr1p5(p, c):
    return _dip(p, c, thr=-1.5)


@alpha(f"{_N10}__thr3", FAMILY, "IN10", _DESC10 + "; events with Z <= -3 (variant b), x = "
       "min(-Z, 4) / 2, L = 10, decayed over 20 sessions", horizon="weeks")  # fmt: skip
def in10_thr3(p, c):
    return _dip(p, c, thr=-3.0)


@alpha(f"{_N10}__top", FAMILY, "IN10", _DESC10 + _CAT10 + ", CEO, CFO, COO, president or chair "
       "only (variant c), L = 10, decayed over 20 sessions", horizon="weeks")  # fmt: skip
def in10_top(p, c):
    return _dip(p, c, where=pl.col("top"))


@alpha(f"{_N10}__h10", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 10, decayed over 10 sessions "
       "(variant d)", horizon="weeks")  # fmt: skip
def in10_h10(p, c):
    return _dip(p, c, h=10)


@alpha(f"{_N10}__h40", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 10, decayed over 40 sessions "
       "(variant d)", horizon="1-3m")  # fmt: skip
def in10_h40(p, c):
    return _dip(p, c, h=40)


@alpha(f"{_N10}__k", FAMILY, "IN10", _DESC10 + _CAT10 + ", the fall measured over the 10 "
       "sessions before K (the fall the market sees at disclosure) instead of before the trade; "
       "decayed over 20 sessions", horizon="weeks")  # fmt: skip
def in10_k(p, c):
    return _dip(p, c, anchor="k")


@alpha(f"{_N10}__bps1", FAMILY, "IN10", _DESC10 + _CAT10 + ", only purchases of at least 1 bp of "
       "market cap at K-1 (IN1's scale), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_bps1(p, c):
    return _dip(p, c, where=pl.col("bps") >= 1.0)


@alpha(f"{_N10}__one", FAMILY, "IN10", _DESC10 + "; 1 per event with Z <= -2 (the depth of the "
       "fall does not weigh), L = 10, decayed over 20 sessions", horizon="weeks")  # fmt: skip
def in10_one(p, c):
    return _dip(p, c, x="one")


@alpha(f"{_N10}__z", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 10, decayed over 20 sessions, "
       "z-scored", horizon="weeks", transform="z")  # fmt: skip
def in10_z(p, c):
    return _dip(p, c)


@alpha(f"{_N10}__sgn", FAMILY, "IN10", _DESC10 + "; every purchase, x = clip(-Z, -4, 4) / 2 "
       "(after a fall for, after a rise against), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_sgn(p, c):
    return _dip(p, c, x="sgn")


@alpha(f"{_N10}__nofall", FAMILY, "IN10", _DESC10 + "; diagnostic, the complement: 1 per "
       "purchase with Z > -2 (no sharp fall before it), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_nofall(p, c):
    return _dip(p, c, x="nofall")


@alpha(f"{_N10}__vs", FAMILY, "IN10", _DESC10 + "; confirmed against unconfirmed falls: names "
       "with a live purchase after a fall (Z <= -2, L = 10) score its DEC(min(-Z, 4) / 2, 20), "
       "names with a fall of Z(t - 10, t - 1) <= -2 in the last 20 sessions and no such purchase "
       "score minus the same DEC over the fall", horizon="weeks")  # fmt: skip
def in10_vs(p, c):
    b = np.nan_to_num(_dip(p, c))
    f = np.nan_to_num(_falls(p, c))
    s = np.where(b > 0, b, -f)
    return _thin(c, s, s != 0)


@alpha(f"{_N10}__small", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 10, decayed over 20 sessions, "
       "traded in the less liquid half only", horizon="weeks", gated=True)  # fmt: skip
def in10_small(p, c):
    return ops.gate(_dip(p, c), _half(c, True))


@alpha(f"{_N10}__large", FAMILY, "IN10", _DESC10 + _CAT10 + ", L = 10, decayed over 20 sessions, "
       "traded in the more liquid half only", horizon="weeks", gated=True)  # fmt: skip
def in10_large(p, c):
    return ops.gate(_dip(p, c), _half(c, False))


# controls: the same fall without the purchase, and plain reversal over the same windows


@alpha(f"{_N10}__fall_ctrl", FAMILY, "IN10", "IN10 control: the same falls without the purchase. "
       "Sessions where a universe name's Z(t - 10, t - 1) (industry-adjusted log return over the "
       "10 sessions before t / (sigma63 sqrt 10)) first reaches -2 or below; DEC(min(-Z, 4) / 2, "
       "20) (long the fallen names)", horizon="weeks")  # fmt: skip
def in10_fall_ctrl(p, c):
    return _falls(p, c)


@alpha(f"{_N10}__rev10_ctrl", FAMILY, "IN10", "IN10 control: minus Z(t - 10, t - 1), the "
       "industry-adjusted log return over the 10 sessions through t - 1 / (sigma63 sqrt 10), on "
       "every name (reversal over the fall window)", horizon="weeks")  # fmt: skip
def in10_rev10_ctrl(p, c):
    return -_zpanel(c, 10)


@alpha(f"{_N10}__rev21_ctrl", FAMILY, "IN10", "IN10 control: minus the 21-session log return "
       "through t - 1 (plain 1-month reversal)", horizon="1m")  # fmt: skip
def in10_rev21_ctrl(p, c):
    lp = p.logp
    out = np.full(lp.shape, np.nan, dtype=np.float32)
    out[22:] = -(lp[21:-1] - lp[:-22])
    return out


@alpha(f"{_N10}__rev63_ctrl", FAMILY, "IN10", "IN10 control: minus the 63-session log return "
       "through t - 1 (plain 3-month reversal)", horizon="1-3m")  # fmt: skip
def in10_rev63_ctrl(p, c):
    lp = p.logp
    out = np.full(lp.shape, np.nan, dtype=np.float32)
    out[64:] = -(lp[63:-1] - lp[:-64])
    return out


# second round: the catalogue form is flat (styled -0.34 at h0, momentum beta -0.30). Event
# study (2012-2021): purchases after a fall lose on average, but only the small ones; dip
# purchases of at least 1 bp of market cap earn +53 bp the first session and +27 bp over 5,
# those below 1 bp lose (-55 bp over 5). As in IN1, the purchase's size against the company
# sets the sign. Signed dip scores (IN1's ln((1 + bps) / 2) on the dip events only), their
# information horizon (5, 10, 20 sessions), a looser fall, the depth as a weight, and the
# complement (the signed scale on purchases without a fall) to see what the fall adds.


def _dipc(p, c: Ctx, w: int = 10, thr: float = -2.0, h: int = 20, depth: bool = False,
          where=None, fall: bool = True) -> np.ndarray:  # fmt: skip
    """DEC(x, h) with IN1's signed size x = min(ln(1 + bps), ln 51) - ln 2 over the purchases of
    at least $25,000 with Z <= ``thr`` (``fall`` False: Z > thr, or no Z); ``depth``: x times
    min(-Z, 4) / 2."""
    ev = _ev10(p, c, w).filter(pl.col("dpv") >= DIP_MIN)
    dip = pl.col("z") <= thr
    ev = ev.filter(dip if fall else ~dip.fill_null(False))
    if where is not None:
        ev = ev.filter(where)
    with np.errstate(invalid="ignore", divide="ignore"):
        x = np.minimum(np.log1p(ev["bps"].to_numpy()), LB_CAP) - np.log(2.0)
        if depth:
            x = x * np.minimum(-ev["z"].to_numpy(), 4.0) / 2.0
    return _dec(p, c, ev, x, h)


_SG10 = (
    "; signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp "
    "count for, smaller ones against) on the events with Z <= -2"
)


@alpha(f"{_N10}__ctr1", FAMILY, "IN10", _DESC10 + _SG10 + ", L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1(p, c):
    return _dipc(p, c)


@alpha(f"{_N10}__ctr1_z", FAMILY, "IN10", _DESC10 + _SG10 + ", L = 10, decayed over 20 sessions, "
       "z-scored", horizon="weeks", transform="z")  # fmt: skip
def in10_ctr1_z(p, c):
    return _dipc(p, c)


@alpha(f"{_N10}__ctr1_h5", FAMILY, "IN10", _DESC10 + _SG10 + ", L = 10, decayed over 5 sessions",
       horizon="1w")  # fmt: skip
def in10_ctr1_h5(p, c):
    return _dipc(p, c, h=5)


@alpha(f"{_N10}__ctr1_h10", FAMILY, "IN10", _DESC10 + _SG10 + ", L = 10, decayed over 10 "
       "sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_h10(p, c):
    return _dipc(p, c, h=10)


@alpha(f"{_N10}__ctr1_thr1", FAMILY, "IN10", _DESC10 + "; signed size ln((1 + bps) / 2) on the "
       "events with Z <= -1 (a looser fall), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_thr1(p, c):
    return _dipc(p, c, thr=-1.0)


@alpha(f"{_N10}__ctr1_depth", FAMILY, "IN10", _DESC10 + _SG10 + ", times min(-Z, 4) / 2 (the "
       "depth of the fall as a weight), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_depth(p, c):
    return _dipc(p, c, depth=True)


@alpha(f"{_N10}__ctr1_nodip", FAMILY, "IN10", _DESC10 + "; diagnostic, the complement: signed "
       "size ln((1 + bps) / 2) on the purchases WITHOUT a fall (Z > -2), L = 10, decayed over 20 "
       "sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_nodip(p, c):
    return _dipc(p, c, fall=False)


@alpha(f"{_N10}__bps1_h10", FAMILY, "IN10", _DESC10 + _CAT10 + ", only purchases of at least 1 bp "
       "of market cap at K-1, L = 10, decayed over 10 sessions", horizon="weeks")  # fmt: skip
def in10_bps1_h10(p, c):
    return _dip(p, c, h=10, where=pl.col("bps") >= 1.0)


@alpha(f"{_N10}__ctr1_small", FAMILY, "IN10", _DESC10 + _SG10 + ", L = 10, decayed over 20 "
       "sessions, traded in the less liquid half only", horizon="weeks", gated=True)  # fmt: skip
def in10_ctr1_small(p, c):
    return ops.gate(_dipc(p, c), _half(c, True))


# third round: the signed dip score works once the fall is looser (``__ctr1_thr1``, Z <= -1:
# styled 1.02 at h0, residual after IN1's main 0.82, after the reversal controls 1.1). Its
# plateau (threshold, fall window, information horizon), the same signed score on every
# purchase and after a rise (is it the fall?), the fall to K-1, and the liquidity halves.


def _sc(p, c: Ctx, cond=None, w: int = 10, h: int = 20, anchor: str = "td") -> np.ndarray:
    """DEC(min(ln(1 + bps), ln 51) - ln 2, h) over the purchases of at least $25,000 that meet
    ``cond`` (a polars filter on the events, with the fall ``z``; None: every purchase)."""
    ev = _ev10(p, c, w, anchor).filter(pl.col("dpv") >= DIP_MIN)
    if cond is not None:
        ev = ev.filter(cond)
    with np.errstate(invalid="ignore", divide="ignore"):
        x = np.minimum(np.log1p(ev["bps"].to_numpy()), LB_CAP) - np.log(2.0)
    return _dec(p, c, ev, x, h)


def _zle(v: float) -> pl.Expr:
    return pl.col("z") <= v


_SG1 = "; signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with "


@alpha(f"{_N10}__ctr1_thr0", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= 0 (any fall), L = 10, "
       "decayed over 20 sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_thr0(p, c):
    return _sc(p, c, _zle(0.0))


@alpha(f"{_N10}__ctr1_thr1p5", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1.5, L = 10, decayed over "
       "20 sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_thr1p5(p, c):
    return _sc(p, c, _zle(-1.5))


@alpha(f"{_N10}__ctr1_thr1_h10", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 10, decayed over "
       "10 sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_thr1_h10(p, c):
    return _sc(p, c, _zle(-1.0), h=10)


@alpha(f"{_N10}__ctr1_thr1_h40", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 10, decayed over "
       "40 sessions", horizon="1-3m")  # fmt: skip
def in10_ctr1_thr1_h40(p, c):
    return _sc(p, c, _zle(-1.0), h=40)


@alpha(f"{_N10}__ctr1_thr1_f5", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 5, decayed over 20 "
       "sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_thr1_f5(p, c):
    return _sc(p, c, _zle(-1.0), w=5)


@alpha(f"{_N10}__ctr1_thr1_f21", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 21, decayed over "
       "20 sessions", horizon="weeks")  # fmt: skip
def in10_ctr1_thr1_f21(p, c):
    return _sc(p, c, _zle(-1.0), w=21)


@alpha(f"{_N10}__ctr1_thr1_k", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, the fall measured over "
       "the 10 sessions before K instead of before the trade, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_thr1_k(p, c):
    return _sc(p, c, _zle(-1.0), anchor="k")


@alpha(f"{_N10}__ctr1_all", FAMILY, "IN10", _DESC10 + "; control, no fall condition: signed size "
       "ln((1 + bps) / 2) on every purchase of at least $25,000, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_all(p, c):
    return _sc(p, c)


@alpha(f"{_N10}__ctr1_rise1", FAMILY, "IN10", _DESC10 + "; mirror: signed size ln((1 + bps) / 2) "
       "on the events after a rise, Z >= 1, L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_rise1(p, c):
    return _sc(p, c, pl.col("z") >= 1.0)


@alpha(f"{_N10}__ctr1_mid", FAMILY, "IN10", _DESC10 + "; signed size ln((1 + bps) / 2) on the "
       "events with -1 < Z < 1 (no clear move), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_mid(p, c):
    return _sc(p, c, (pl.col("z") > -1.0) & (pl.col("z") < 1.0))


@alpha(f"{_N10}__ctr1_thr1_z", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 10, decayed over 20 "
       "sessions, z-scored", horizon="weeks", transform="z")  # fmt: skip
def in10_ctr1_thr1_z(p, c):
    return _sc(p, c, _zle(-1.0))


@alpha(f"{_N10}__ctr1_thr1_small", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 10, decayed "
       "over 20 sessions, traded in the less liquid half only", horizon="weeks",
       gated=True)  # fmt: skip
def in10_ctr1_thr1_small(p, c):
    return ops.gate(_sc(p, c, _zle(-1.0)), _half(c, True))


@alpha(f"{_N10}__ctr1_thr1_large", FAMILY, "IN10", _DESC10 + _SG1 + "Z <= -1, L = 10, decayed "
       "over 20 sessions, traded in the more liquid half only", horizon="weeks",
       gated=True)  # fmt: skip
def in10_ctr1_thr1_large(p, c):
    return ops.gate(_sc(p, c, _zle(-1.0)), _half(c, False))


# fourth round: the threshold profile peaks at Z <= -1 (Z <= 0 / -1 / -1.5 / -2: 0.52 / 1.02 /
# 0.52 / 0.43 at h0) while the event study's big-minus-small spread is wide after every fall
# of Z <= -1 (5 sessions: +72 to +99 bp) and about 0 without one. The band -2 < Z <= -1 alone,
# and a smooth weight on the fall in place of a threshold.


@alpha(f"{_N10}__ctr1_band", FAMILY, "IN10", _DESC10 + "; signed size ln((1 + bps) / 2) on the "
       "events with -2 < Z <= -1 (moderate falls only), L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_band(p, c):
    return _sc(p, c, (pl.col("z") > -2.0) & (pl.col("z") <= -1.0))


@alpha(f"{_N10}__ctr1_wfall", FAMILY, "IN10", _DESC10 + "; no threshold: signed size ln((1 + bps) "
       "/ 2) times clip(1 - Z, 0, 4) / 2 (0 after a rise of Z >= 1, 1 at Z = -1, 2 at Z <= -3) on "
       "every purchase with a fall measure, L = 10, decayed over 20 sessions",
       horizon="weeks")  # fmt: skip
def in10_ctr1_wfall(p, c):
    ev = _ev10(p, c).filter(pl.col("dpv") >= DIP_MIN)
    with np.errstate(invalid="ignore", divide="ignore"):
        x = np.minimum(np.log1p(ev["bps"].to_numpy()), LB_CAP) - np.log(2.0)
        x = x * np.clip(1.0 - ev["z"].to_numpy(), 0.0, 4.0) / 2.0
    return _dec(p, c, ev, x, 20)


# =========================================================================== IN25 sell_abnormal_breadth
# IN25 ``sell_abnormal_breadth``: in a firm that pays in stock, insiders sell all the time, and a
# count of sellers mostly measures pay practice. What carries information is the difference
# from the firm's own norm for the season: more sellers than usual is bad news, fewer is good.
# Events: XS21's EV_SELL owner-days (``cross_source._ev_sell21``: code S, non-derivative, no
# 10b5-1 flag, not linked to an exercise (XLINK) or a tax withholding / zero-strike unit
# conversion (VLINK), priced within 20% of the reference close, officers and directors who are
# people, >= $10,000 per owner and K, first trade at most 63 sessions before K).
# NS(t) = distinct owners with an event whose K is in (t - W, t] (IN5's ``_live_owners``).
# b = SEAS(NS) (catalogue I13) = the mean NS of the windows ending 252, 504 and 756 sessions
# before t, over the windows the issuer's Form 4 history covers: a window counts when an
# officer or director (person) of the issuer has a Form 3/4/5 known between t - 1,000 sessions
# and the window's first session (IN2's roster filings); at least two windows (about two years
# of history), else no score. Catalogue score: -(NS - b) / sqrt(b + 1), carried (0 where
# NS = b, including names with no selling now or in the baseline).
# Report: docs/alpha_research/reports/insider_trades/IN25.md.
# Timing: an event counts from K (public by 15:30) and is traded at the close of K; its price
# band and market cap use bars through K-1. History filings count from their own K.
# Look-back: the oldest window ends 756 sessions back and spans W - 1 <= 125 more, each event
# reading bars at most 63 sessions before it (756 + 125 + 63 + 1 < 1,008); history filings
# at most 1,000 sessions back.

W25 = 63  # NS window, sessions
SEAS25 = (252, 504, 756)  # catalogue I13
OFF25 = (126, 378, 630)  # control: half a year off each seasonal lag
HIST25 = 1000  # sessions: history filings older than this never count (decision 12)


def _fcum25(p, c: Ctx) -> np.ndarray:
    """(T + 1, N) int32: row t + 1 holds the number of Form 3/4/5 filings of the column's
    officers and directors (people; ``_roster_lines``) known by row t."""

    def build():
        ro = _roster_lines()
        col, rk, _ = _cols_rows(p, ro)
        ok = (col >= 0) & (rk < p.T)
        f = np.zeros((p.T + 1, p.N), dtype=np.int32)
        np.add.at(f, (rk[ok] + 1, col[ok]), 1)
        return np.cumsum(f, axis=0, dtype=np.int32)

    return c.get("r2in25_fcum", build)


def _seas25(p, c: Ctx, x: np.ndarray, w: int, lags=SEAS25, need: int = 2) -> np.ndarray:
    """SEAS(x): the mean of x at t - L over the lags L whose window (t - L - w, t - L] the
    issuer's Form 4 history covers (a filing known in rows max(t - 1,000, 0) .. t - L - w + 1);
    NaN where fewer than ``need`` lags count. float32."""
    f = _fcum25(p, c)
    rows = np.arange(p.T)
    lo = np.maximum(rows - HIST25, 0)
    acc = np.zeros(x.shape, dtype=np.float32)
    n = np.zeros(x.shape, dtype=np.float32)
    for lag in lags:
        hi = rows - lag - w + 1
        r = np.flatnonzero(hi >= lo)
        av = np.zeros(x.shape, dtype=bool)
        av[r] = f[hi[r] + 1] > f[lo[r]]
        acc += np.where(av, np.nan_to_num(ops.delay(x, lag)), np.float32(0.0))
        n += av
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(n >= need, acc / n, np.float32(np.nan)).astype(np.float32)


def _ev25(p, c: Ctx, src: str = "ds") -> pl.DataFrame:
    """EV_SELL owner-days. ``src`` "ds": XS21's (``cross_source._ev_sell21``); "top": the same
    from CEO, CFO, COO, president or chair sales only; "nv": every S line except VLINK
    (10b5-1 plans and exercise-linked sales included; catalogue variant e)."""
    from veyra.research.alphas.r2 import cross_source as CS

    if src == "ds":
        return CS._ev_sell21(p, c)
    lines = _sell_nv25() if src == "nv" else CS._sell_lines21().join(
        _sell_top25(), on=["security_id", "owner_cik", "known", "trans_date", "shares", "price"],
        how="semi")  # fmt: skip
    return _ev_lines25(p, c, lines)


def _ev_lines25(p, c: Ctx, lines: pl.DataFrame) -> pl.DataFrame:
    """``cross_source._ev_sell21`` on other sale lines (same price band, $10,000 floor and
    63-session staleness rule): (``r``, ``c``, ``owner_cik``) with ``dsv``, ``td0``, ``bps``."""
    from veyra.research.alphas.r2 import cross_source as CS

    col, rk, rtd = _cols_rows(p, lines)
    ok = (col >= 0) & (rk >= 1) & (rk < p.T)
    col, rk, rtd = col[ok], rk[ok], rtd[ok]
    lines = lines.filter(pl.Series(ok))
    rpx = np.minimum(rtd, rk - 1)
    good = rpx >= 0
    px = np.full(len(rk), np.nan)
    px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        band = np.abs(lines["price"].to_numpy() / px - 1.0) <= 0.2
    lines = lines.with_columns(
        pl.Series("r", rk), pl.Series("c", col), pl.Series("td", rtd),
        (pl.col("shares") * pl.col("price")).alias("v"),
    ).filter(pl.Series(band))  # fmt: skip
    ev = lines.group_by("r", "c", "owner_cik").agg(
        pl.col("v").sum().alias("dsv"), pl.col("td").min().alias("td0")
    )
    ev = ev.filter((pl.col("dsv") >= MIN_VALUE) & (pl.col("r") - pl.col("td0") <= CS.STALE21))
    ev = ev.sort("r", "c", "owner_cik")
    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    mcap = np.asarray(c.fund("mcap")[r - 1, cc], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        bps = 1e4 * ev["dsv"].to_numpy() / np.where(mcap > 0, mcap, np.nan)
    return ev.with_columns(pl.Series("bps", bps))


def _sale_base25():
    """Lazy frame of the Form 4/5 lines IN25's extra loaders start from (catalogue I1)."""
    from veyra.sec import insider as INS

    return pl.scan_parquet(INS.TRADES_PATH).filter(
        pl.col("form").is_in(["4", "5"]), ~pl.col("amendment"), pl.col("in_universe"),
        pl.col("known") <= LAST_KNOWN, pl.col("trans_date").is_not_null(),
        pl.col("trans_date") <= pl.col("filed"),
        pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
    )  # fmt: skip


def _sale_lines25(base) -> pl.LazyFrame:
    """Code S non-derivative disposals of officers and directors who are people."""
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(_ENTITY)
    inside = person & (
        pl.col("is_officer").fill_null(False) | pl.col("is_director").fill_null(False)
    )
    return base.filter(pl.col("code") == "S", ~pl.col("derivative"), pl.col("acq_disp") == "D",
                       pl.col("shares") > 0, pl.col("price") > 0, inside)  # fmt: skip


@lru_cache(maxsize=1)
def _sell_top25() -> pl.DataFrame:
    """Keys (``security_id``, ``owner_cik``, ``known``, ``trans_date``, ``shares``, ``price``)
    of sale lines whose owner is a TOP officer on that filing (CEO, CFO, COO, president or
    chair; IN1's title rule)."""
    title = (
        pl.when(
            pl.col("officer_title").is_null()
            | pl.col("officer_title").str.to_lowercase().str.contains("see remarks")
        )
        .then(pl.col("other_text"))
        .otherwise(pl.col("officer_title"))
        .fill_null("")
        .str.to_lowercase()
        .str.replace_all(_VP, " ")
    )
    t = (
        _sale_lines25(_sale_base25())
        .filter(pl.col("is_officer").fill_null(False) & title.str.contains(_TOP))
        .select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price")
        .unique()
        .collect()
    )
    from veyra.research.alphas.dx import _ev_common as E

    k = ["security_id", "owner_cik", "known", "trans_date", "shares", "price"]
    return E.with_security(t, "issuer_cik").select(k).unique()


@lru_cache(maxsize=1)
def _sell_nv25() -> pl.DataFrame:
    """Variant (e)'s sale lines: every code S disposal of an officer or director who is a
    person, 10b5-1 plans and exercise-linked (XLINK) sales included, VLINK sales (an F line,
    or the M line of a zero-strike unit, by the owner in the 5 calendar days up to the sale,
    known by the sale's own known date; XS21's rule) excluded; related owners once."""
    base = _sale_base25()
    s = (
        _sale_lines25(base)
        .select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price")
        .collect()
    )
    key = ["issuer_cik", "trans_date", "shares", "price"]
    s = s.filter(_first_owner(key))
    zero = pl.col("exercise_price").is_null() | (pl.col("exercise_price") == 0)
    vl = (
        base.filter(
            (pl.col("code") == "F") | (pl.col("derivative") & (pl.col("code") == "M") & zero)
        )
        .group_by("issuer_cik", "owner_cik", "trans_date")
        .agg(pl.col("known").min().alias("lk"))
        .rename({"trans_date": "ld"})
        .collect()
        .sort("ld")
    )
    s = s.with_row_index("i").sort("trans_date")
    j = s.join_asof(vl, left_on="trans_date", right_on="ld", by=["issuer_cik", "owner_cik"],
                    strategy="backward", check_sortedness=False)  # fmt: skip
    hit = (
        pl.col("ld").is_not_null()
        & ((pl.col("trans_date") - pl.col("ld")).dt.total_days() <= 5)
        & (pl.col("lk") <= pl.col("known"))
    )
    s = s.filter(~pl.col("i").is_in(j.filter(hit)["i"])).drop("i")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(s, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "shares", "price"
    )


def _ns25(p, c: Ctx, w: int = W25, src: str = "ds") -> np.ndarray:
    """NS: distinct sellers with an EV_SELL whose K is in (t - w, t]; float32."""
    return c.get(f"r2in25_ns_{src}_{w}",
                 lambda: _live_owners(p, _ev25(p, c, src), w).astype(np.float32))  # fmt: skip


def _ab25(p, c: Ctx, w: int = W25, src: str = "ds", lags=SEAS25, side: str = "both",
          scale: str = "sqrt") -> np.ndarray:  # fmt: skip
    """-(NS - b) / sqrt(b + 1), b = SEAS(NS); ``side`` "exc": only the excess max(NS - b, 0),
    "short": only the shortfall min(NS - b, 0); ``scale`` "none": -(NS - b). Carried: NaN only
    where the history has fewer than two baseline windows."""
    ns = _ns25(p, c, w, src)
    b = _seas25(p, c, ns, w, lags)
    d = ns - b
    if side == "exc":
        d = np.maximum(d, np.float32(0.0))
    elif side == "short":
        d = np.minimum(d, np.float32(0.0))
    if scale == "sqrt":
        d = d / np.sqrt(b + np.float32(1.0))
    return (-d).astype(np.float32)


_N25 = "r2_in25_sell_abnormal_breadth"
_DESC25 = (
    "IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = "
    "distinct officers and directors (people) with a discretionary sale owner-day of at least "
    "$10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, "
    "priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of "
    "the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history "
    "covers (at least two)"
)
_CAT25 = "; score -(NS - b) / sqrt(b + 1), carried"


@alpha(_N25, FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 63 sessions", horizon="1-3m")
def in25_main(p, c):
    return _ab25(p, c)


@alpha(f"{_N25}__w21", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 21 sessions (variant a)",
       horizon="1-3m")  # fmt: skip
def in25_w21(p, c):
    return _ab25(p, c, w=21)


@alpha(f"{_N25}__w126", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 126 sessions (variant a)",
       horizon="1-3m")  # fmt: skip
def in25_w126(p, c):
    return _ab25(p, c, w=126)


@alpha(f"{_N25}__z", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 63 sessions, z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in25_z(p, c):
    return _ab25(p, c)


@alpha(f"{_N25}__raw", FAMILY, "IN25", _DESC25 + "; control for the doubt clause: the raw count, "
       "-NS, on the same names (those with a baseline); W = 63 sessions",
       horizon="1-3m")  # fmt: skip
def in25_raw(p, c):
    ns = _ns25(p, c)
    return np.where(np.isfinite(_seas25(p, c, ns, W25)), -ns, np.float32(np.nan))


@alpha(f"{_N25}__offseas", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "126, 378 and "
       "630") + " (control for the season: off-season windows); score -(NS - b) / sqrt(b + 1); "
       "W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_offseas(p, c):
    return _ab25(p, c, lags=OFF25)


@alpha(f"{_N25}__exc", FAMILY, "IN25", _DESC25 + "; the excess side only: -max(NS - b, 0) / "
       "sqrt(b + 1) (variant c); W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_exc(p, c):
    return _ab25(p, c, side="exc")


@alpha(f"{_N25}__short", FAMILY, "IN25", _DESC25 + "; the shortfall side only: -min(NS - b, 0) / "
       "sqrt(b + 1) (variant c); W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_short(p, c):
    return _ab25(p, c, side="short")


@alpha(f"{_N25}__top", FAMILY, "IN25", _DESC25 + _CAT25 + "; CEO, CFO, COO, president or chair "
       "sellers only (variant d); W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_top(p, c):
    return _ab25(p, c, src="top")


@alpha(f"{_N25}__nv", FAMILY, "IN25", _DESC25 + _CAT25 + "; every sale except withholding-linked "
       "ones (VLINK), 10b5-1 plans and exercise-linked sales included (variant e); W = 63 "
       "sessions", horizon="1-3m")  # fmt: skip
def in25_nv(p, c):
    return _ab25(p, c, src="nv")


def _val25(p, c: Ctx, w: int = W25) -> np.ndarray:
    """Variant (b): -(ln(1 + V) - ln(1 + SEAS(V))), V = the sum over EV_SELL owner-days with K
    in (t - w, t] of the sale value in bp of the market cap at K-1."""

    def build():
        ev = _ev25(p, c).filter(pl.col("bps").is_finite())
        a = np.zeros((p.T + 1, p.N), dtype=np.float64)
        np.add.at(a, (ev["r"].to_numpy() + 1, ev["c"].to_numpy()), ev["bps"].to_numpy())
        a = np.cumsum(a, axis=0)
        v = a[1:].copy()
        v[w:] -= a[1 : p.T + 1 - w]
        return np.maximum(v, 0.0).astype(np.float32)

    v = c.get(f"r2in25_val_{w}", build)
    b = _seas25(p, c, v, w)
    return (-(np.log1p(v) - np.log1p(b))).astype(np.float32)


@alpha(f"{_N25}__val", FAMILY, "IN25", _DESC25.replace("NS = distinct", "V = the summed value, in "
       "bp of market cap, of sales by distinct") + "; b = SEAS(V) likewise; score -(ln(1 + V) - "
       "ln(1 + b)) (variant b); W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_val(p, c):
    return _val25(p, c)


@alpha(f"{_N25}__act", FAMILY, "IN25", _DESC25 + _CAT25 + "; only firms whose insiders usually "
       "sell at this time of year (b > 0), others neutral; W = 63 sessions", horizon="1-3m",
       gated=True)  # fmt: skip
def in25_act(p, c):
    s = _ab25(p, c)
    b = _seas25(p, c, _ns25(p, c), W25)
    return ops.gate(s, b > 0)


# controls: the old dx scores the catalogue cites (dx_insider_sell_cluster, IN6, and its
# event-only rebuild IN6b, 21 sessions; dx_insider_silence, IN3, 60 sessions), registered under
# this thesis so that they are evaluated two-way on the current panel.


@alpha(f"{_N25}__ctrl_dxclu", FAMILY, "IN25", "IN25 control: the old dx_insider_sell_cluster "
       "(minus the number of officer/director non-plan sales of at least 20% of the direct "
       "holding over the last 21 sessions, residualised on the 126-session return rank)",
       horizon="1-3m")  # fmt: skip
def in25_ctrl_dxclu(p, c):
    from veyra.research.alphas.dx import ev_insider3 as X

    return X._in6(p, c, 21)


@alpha(f"{_N25}__ctrl_dxclu_ev", FAMILY, "IN25", "IN25 control: the old "
       "dx_insider_sell_cluster_ev (the same count with the 126-session return removed on the "
       "names with sales only), 21 sessions", horizon="1-3m")  # fmt: skip
def in25_ctrl_dxclu_ev(p, c):
    from veyra.research.alphas.dx import ev_insider3 as X

    return X._in6b(p, c, 21)


@alpha(f"{_N25}__ctrl_dxsil", FAMILY, "IN25", "IN25 control: the old dx_insider_silence (routine "
       "sellers of a calendar month in each of the 3 previous years who have not sold by the "
       "5th session of the next month, minus silent routine buyers, over the routine insiders "
       "due), summed over the last 60 sessions", horizon="1-3m")  # fmt: skip
def in25_ctrl_dxsil(p, c):
    from veyra.research.alphas.dx import ev_insider as X

    return X._in3(p, c, 60)


# second round: the catalogue form pays (0.60 at h0, residual 1.21) but so do the raw count -NS
# (0.53) and the off-season baseline (0.70), and both sides about equally (excess 0.54,
# shortfall 0.59); the event study on 2012-2021 has firms with no selling now or in the
# baseline lagging and new sellers (b = 0) lagging. Is it the firm's own norm, whatever the
# season? Its baseline over every past quarter, one year back only, a log ratio, the two
# legs IN5 found (habitual sellers now silent; sellers new for the season), the size halves and
# the industries where selling is routine.

PAST25 = tuple(range(63, 757, 63))  # every quarter back to three years
ROUTINE25 = (28, 36, 38, 73)  # catalogue: industries where selling is routine


@alpha(f"{_N25}__past", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 63 from 63 "
       "to 756") + " (the firm's norm over every past quarter, not the season; at least eight); "
       "score -(NS - b) / sqrt(b + 1); W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_past(p, c):
    ns = _ns25(p, c)
    b = _seas25(p, c, ns, W25, PAST25, need=8)
    return (-(ns - b) / np.sqrt(b + np.float32(1.0))).astype(np.float32)


@alpha(f"{_N25}__seas1", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "252") + " (one "
       "year back only); score -(NS - b) / sqrt(b + 1); W = 63 sessions",
       horizon="1-3m")  # fmt: skip
def in25_seas1(p, c):
    ns = _ns25(p, c)
    b = _seas25(p, c, ns, W25, (252,), need=1)
    return (-(ns - b) / np.sqrt(b + np.float32(1.0))).astype(np.float32)


@alpha(f"{_N25}__lr", FAMILY, "IN25", _DESC25 + "; score -ln((1 + NS) / (1 + b)), a log ratio; "
       "W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_lr(p, c):
    ns = _ns25(p, c)
    b = _seas25(p, c, ns, W25)
    return (-(np.log1p(ns) - np.log1p(b))).astype(np.float32)


@alpha(f"{_N25}__hist", FAMILY, "IN25", _DESC25 + "; the silent leg: b / sqrt(b + 1) where NS = 0 "
       "(habitual sellers of this season silent now), else 0; W = 63 sessions",
       horizon="1-3m")  # fmt: skip
def in25_hist(p, c):
    ns = _ns25(p, c)
    b = _seas25(p, c, ns, W25)
    return np.where(ns == 0, b / np.sqrt(b + np.float32(1.0)), np.float32(0.0) * b)


@alpha(f"{_N25}__new", FAMILY, "IN25", _DESC25 + "; the new-seller leg: -NS where b = 0 (selling "
       "that is new for the season), else 0; W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_new(p, c):
    ns = _ns25(p, c)
    b = _seas25(p, c, ns, W25)
    return np.where(b == 0, -ns, np.float32(0.0) * b)


@alpha(f"{_N25}__small", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 63 sessions, traded in the "
       "less liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in25_small(p, c):
    return ops.gate(_ab25(p, c), _half(c, True))


@alpha(f"{_N25}__large", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 63 sessions, traded in the "
       "more liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in25_large(p, c):
    return ops.gate(_ab25(p, c), _half(c, False))


@alpha(f"{_N25}__routine", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 63 sessions, traded only in "
       "2-digit SIC 28, 36, 38 and 73, where selling is routine (catalogue prediction)",
       horizon="1-3m", gated=True)  # fmt: skip
def in25_routine(p, c):
    return ops.gate(_ab25(p, c), np.isin(c.sic, ROUTINE25))


# third round: the season adds nothing (off-season 0.70, every past quarter 0.69, one year back
# only 0.22, against 0.60), the less liquid half carries it (1.04 against -0.07), and the P&L
# is 0.79 correlated with the raw count -NS (residual 0.30) and -0.72 with 12-1 momentum.
# W = 21 keeps more after the raw count (0.52). The window plateau around 21, the raw count at
# 21 as its control, the firm's norm over every past window at W = 21, the shortfall measured
# in the firm's own standard deviations, and the size halves of the shorter forms.


def _past25(p, c: Ctx, w: int, lags, need: int, z: bool = False, side: str = "both"
            ) -> np.ndarray:  # fmt: skip
    """-(NS - m) / sqrt(m + 1), m = the mean NS over the windows ending ``lags`` sessions back
    that the history covers (at least ``need``); ``z``: -(NS - m) / (s + 0.5), s their
    standard deviation. ``side`` "exc" / "short": only max(NS - m, 0) / min(NS - m, 0)."""
    ns = _ns25(p, c, w)
    m = _seas25(p, c, ns, w, lags, need)
    if not z:
        d = ns - m
        if side == "exc":
            d = np.maximum(d, np.float32(0.0))
        elif side == "short":
            d = np.minimum(d, np.float32(0.0))
        return (-d / np.sqrt(m + np.float32(1.0))).astype(np.float32)
    m2 = _seas25(p, c, ns * ns, w, lags, need)
    s = np.sqrt(np.maximum(m2 - m * m, np.float32(0.0)))
    return (-(ns - m) / (s + np.float32(0.5))).astype(np.float32)


@alpha(f"{_N25}__w10", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 10 sessions (window plateau)",
       horizon="1-3m")  # fmt: skip
def in25_w10(p, c):
    return _ab25(p, c, w=10)


@alpha(f"{_N25}__w42", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 42 sessions (window plateau)",
       horizon="1-3m")  # fmt: skip
def in25_w42(p, c):
    return _ab25(p, c, w=42)


@alpha(f"{_N25}__raw_w21", FAMILY, "IN25", _DESC25 + "; control for the doubt clause: the raw "
       "count, -NS, on the same names (those with a baseline); W = 21 sessions",
       horizon="1-3m")  # fmt: skip
def in25_raw_w21(p, c):
    ns = _ns25(p, c, 21)
    return np.where(np.isfinite(_seas25(p, c, ns, 21)), -ns, np.float32(np.nan))


@alpha(f"{_N25}__past_w21", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 21 from 21 "
       "to 756") + " (the firm's norm over every past window, at least 24); score -(NS - b) / "
       "sqrt(b + 1); W = 21 sessions", horizon="1-3m")  # fmt: skip
def in25_past_w21(p, c):
    return _past25(p, c, 21, tuple(range(21, 757, 21)), 24)


@alpha(f"{_N25}__past_z", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 63 from 63 "
       "to 756") + " (at least eight); score -(NS - b) / (s + 0.5), s the standard deviation of "
       "NS over those windows; W = 63 sessions", horizon="1-3m")  # fmt: skip
def in25_past_z(p, c):
    return _past25(p, c, W25, PAST25, 8, z=True)


@alpha(f"{_N25}__w21_small", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 21 sessions, traded in "
       "the less liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in25_w21_small(p, c):
    return ops.gate(_ab25(p, c, w=21), _half(c, True))


@alpha(f"{_N25}__w21_large", FAMILY, "IN25", _DESC25 + _CAT25 + "; W = 21 sessions, traded in "
       "the more liquid half only", horizon="1-3m", gated=True)  # fmt: skip
def in25_w21_large(p, c):
    return ops.gate(_ab25(p, c, w=21), _half(c, False))


# fourth round: the firm's norm over every past 21-session window (``__past_w21``, 0.94 at h0)
# is the best reading, and the raw count over 21 sessions (``__raw_w21``, 0.88) nearly matches
# it (P&L correlation 0.50; residual 0.59). Its plateau over the window (10 / 42) and over the
# baseline spacing (only windows a quarter apart), its two sides, and its size halves.

_P21 = tuple(range(21, 757, 21))
_PDESC = (" (the firm's norm over every past window, at least two years of them); score -(NS - "
          "b) / sqrt(b + 1)")  # fmt: skip


@alpha(f"{_N25}__past_w10", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 10 from 10 "
       "to 750") + _PDESC + "; W = 10 sessions", horizon="1-3m")  # fmt: skip
def in25_past_w10(p, c):
    return _past25(p, c, 10, tuple(range(10, 751, 10)), 50)


@alpha(f"{_N25}__past_w42", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 42 from 42 "
       "to 756") + _PDESC + "; W = 42 sessions", horizon="1-3m")  # fmt: skip
def in25_past_w42(p, c):
    return _past25(p, c, 42, tuple(range(42, 757, 42)), 12)


@alpha(f"{_N25}__past_w21_q", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 63 from "
       "63 to 756") + _PDESC + "; W = 21 sessions (windows a quarter apart only)",
       horizon="1-3m")  # fmt: skip
def in25_past_w21_q(p, c):
    return _past25(p, c, 21, PAST25, 8)


@alpha(f"{_N25}__past_w21_exc", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 21 "
       "from 21 to 756") + "; the excess side only: -max(NS - b, 0) / sqrt(b + 1); W = 21 "
       "sessions", horizon="1-3m")  # fmt: skip
def in25_past_w21_exc(p, c):
    return _past25(p, c, 21, _P21, 24, side="exc")


@alpha(f"{_N25}__past_w21_short", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 21 "
       "from 21 to 756") + "; the shortfall side only: -min(NS - b, 0) / sqrt(b + 1); W = 21 "
       "sessions", horizon="1-3m")  # fmt: skip
def in25_past_w21_short(p, c):
    return _past25(p, c, 21, _P21, 24, side="short")


@alpha(f"{_N25}__past_w21_small", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 21 "
       "from 21 to 756") + _PDESC + "; W = 21 sessions, traded in the less liquid half only",
       horizon="1-3m", gated=True)  # fmt: skip
def in25_past_w21_small(p, c):
    return ops.gate(_past25(p, c, 21, _P21, 24), _half(c, True))


@alpha(f"{_N25}__past_w21_large", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 21 "
       "from 21 to 756") + _PDESC + "; W = 21 sessions, traded in the more liquid half only",
       horizon="1-3m", gated=True)  # fmt: skip
def in25_past_w21_large(p, c):
    return ops.gate(_past25(p, c, 21, _P21, 24), _half(c, False))


# fifth round: the gain sits in short windows (W 10 / 21: 0.95 / 0.94; W 42 0.50) measured
# against every past window, and vanishes when the baseline windows are a quarter apart
# (``__past_w21_q`` 0.54, the same phase of the quarter as now). Insiders sell when the
# trading window opens after a release, so a short-window count against the firm's all-phase
# rate also says where the firm is in its earnings cycle: few sellers now = probably before
# the next release (long), many = just after one (short), the announcement premium. A control
# for the phase, and the main scores net of it: demeaned each session among names at the
# same distance from their last release.

PHASE25 = 126  # sessions: a release older than this gives no phase


def _phase25(c: Ctx) -> np.ndarray:
    """Sessions since the name's latest SEC release (XS18's events: a new ``eps_sue`` or
    ``revenue_sue``, release-dated, known by 15:30 of a); NaN with none in 126 sessions."""
    from veyra.research.alphas.r2 import cross_source as CS

    def f():
        rows = np.arange(c.p.T, dtype=np.float32)[:, None]
        last = ops.ffill(np.where(CS._any18(c), rows, np.float32(np.nan)), limit=PHASE25)
        return (rows - last).astype(np.float32)

    return c.get("r2in25_phase", f)


def _xph25(c: Ctx, s: np.ndarray, width: int = 10) -> np.ndarray:
    """``s`` less, each session, its mean over the universe names in the same phase bucket
    (sessions since the last release // ``width``, 90 and over together, no release one
    bucket of its own)."""
    ph = _phase25(c)
    g = np.where(np.isfinite(ph), np.minimum(ph, 90) // width, -1).astype(np.int64) + 1
    out = np.full_like(s, np.nan)
    ok = c.univ & np.isfinite(s)
    for t in np.flatnonzero(ok.any(axis=1)):
        m = ok[t]
        gt = g[t, m]
        v = s[t, m].astype(np.float64)
        mu = np.bincount(gt, weights=v) / np.maximum(np.bincount(gt), 1)
        out[t, m] = (v - mu[gt]).astype(np.float32)
    return out


@alpha(f"{_N25}__ctrl_phase", FAMILY, "IN25", "IN25 control for the earnings cycle: sessions "
       "since the name's latest SEC release (a new eps_sue or revenue_sue, known by 15:30), "
       "capped at 90; no score without a release in 126 sessions", horizon="1-3m")  # fmt: skip
def in25_ctrl_phase(p, c):
    return np.minimum(_phase25(c), np.float32(90.0))


@alpha(f"{_N25}__past_w21_xph", FAMILY, "IN25", _DESC25.replace("252, 504 and 756", "every 21 "
       "from 21 to 756") + _PDESC + "; W = 21 sessions; demeaned each session among names at "
       "the same distance from their last SEC release (10-session buckets)",
       horizon="1-3m")  # fmt: skip
def in25_past_w21_xph(p, c):
    return _xph25(c, _past25(p, c, 21, _P21, 24))


@alpha(f"{_N25}__raw_w21_xph", FAMILY, "IN25", _DESC25 + "; the raw count -NS on the names with "
       "a baseline, demeaned each session among names at the same distance from their last SEC "
       "release (10-session buckets); W = 21 sessions", horizon="1-3m")  # fmt: skip
def in25_raw_w21_xph(p, c):
    ns = _ns25(p, c, 21)
    return _xph25(c, np.where(np.isfinite(_seas25(p, c, ns, 21)), -ns, np.float32(np.nan)))


# =========================================================================== IN27 stake_depletion
# IN27 ``stake_depletion``: no single sale need be dramatic for insiders, as a group, to have
# sold a third of what they owned in a year. Catalogue score: DEP = sum over ROSTER owners with
# a valid STAKE of the shares they sold with K in the last W = 252 sessions, over the sum of
# (STAKE + sold); score -DEP, carried (0 where no owner sold), no score where no owner counts.
# - Sales: every code S non-derivative disposal of an officer or director who is a person,
#   10b5-1 plans and exercise-linked (XLINK) sales included, sell-to-cover (VLINK) excluded
#   (IN25's ``_sell_nv25``), first trade at most 63 sessions before K.
# - STAKE (catalogue I6): per account (direct, or indirect by normalised ``nature``) the latest
#   ``shares_after`` of a non-derivative common-stock line of a Form 3, 4 or 5 (trades and
#   holdings, no amendments) with K <= t; an account counts while its latest report is at most
#   400 calendar days old; an owner's STAKE is valid while one account counts.
# - ROSTER (catalogue I4, IN2's ``_roster_lines``): officers and directors who are people with
#   a Form 3/4/5 known in the 400 calendar days up to t, latest filing not "no longer subject
#   to Section 16". TOP (variant c) = the owner's roster filing of that day says CEO, CFO, COO,
#   president or chair (IN1's title rule).
# - Splits: every share count is divided by the column's cumulative split factor at its own
#   trade date (a stake report: its trade or period date, at most 21 sessions before K), so
#   counts of one column are on one basis; DEP is a ratio within a column, so the basis cancels.
# Report: docs/alpha_research/reports/insider_trades/IN27.md.
# Timing: a sale counts from its K (first session on or after ``known``, public by 15:30) and
# is traded at the close of K; stake reports and roster filings count from their own K. No
# price enters the score. Look-back: sales W - 1 <= 503 sessions back, their split basis 63
# more; stake reports and roster filings 400 calendar days (about 276 sessions) back plus 21;
# the 3-year-mean variant adds lags up to 693 sessions (693 + 251 + 63 < 1,008).

W27 = 252  # sessions of sales in DEP
STAKE_DAYS27 = 400  # calendar days: an account's latest report older than this no longer counts
SPLIT_LAG27 = 21  # sessions: a stake report's split basis is read at most this far before K
STALE27 = 63  # sessions from a sale's trade date to its K at most (XS21's rule)
SKIP27 = 63  # doubt clause: the last 63 sessions of sales removed
_COMMON27 = r"common|ordinary|class [a-c]|shares"
_NOTCOMMON27 = r"unit|option|right|preferred|warrant"
_SKEY27 = ["security_id", "owner_cik", "known", "trans_date", "shares", "price"]
# variant __cls: convertible class shares a dual-class firm reports as derivatives (Class B
# common stock without an exercise price, as Facebook's founder holds his)
_CLASS27 = r"class [a-c]"


@lru_cache(maxsize=2)
def _stake_lines27(cls: bool = False) -> pl.DataFrame:
    """Catalogue I6's stake reports: non-derivative common-stock lines (title matches
    ``_COMMON27`` and not ``_NOTCOMMON27``) with ``shares_after`` >= 0 of officers and
    directors who are people, from Form 4/5 trade lines (catalogue I1's filters) and Form 3/4/5
    holding lines, no amendments, known by ``LAST_KNOWN``. One row per (issuer, owner, account,
    known): the last line by acceptance, filing, date and line order. Mapped to securities:
    ``security_id``, ``owner_cik``, ``known``, ``trans_date`` (the line's trade date, or a
    holding's period date, never after ``known``), ``acct`` and ``sa`` (shares after).
    ``cls``: also derivative lines titled class A/B/C (``_CLASS27``) and common, with no or a
    zero exercise price (convertible class shares), as accounts of their own."""
    from veyra.sec import insider as INS

    title = pl.col("security_title").fill_null("").str.to_lowercase()
    common = title.str.contains(_COMMON27) & ~title.str.contains(_NOTCOMMON27)
    xp0 = pl.col("exercise_price").is_null() | (pl.col("exercise_price") == 0)
    dcls = pl.col("derivative") & common & title.str.contains(_CLASS27) & xp0
    keep = [
        pl.col("in_universe"), ~pl.col("amendment"), pl.col("known") <= LAST_KNOWN, common,
        (~pl.col("derivative") | dcls) if cls else ~pl.col("derivative"),
        pl.col("shares_after").is_not_null(), pl.col("shares_after") >= 0,
        _person_inside(pl.col("is_officer"), pl.col("is_director")),
    ]  # fmt: skip
    nat = pl.col("nature").fill_null("").str.to_lowercase().str.replace_all(r"[^a-z0-9]", "")
    acct = pl.when(pl.col("ownership") == "I").then(pl.lit("I") + nat).otherwise(pl.lit("D"))
    acct = pl.when(pl.col("derivative")).then(pl.lit("X") + acct).otherwise(acct)
    cols = ["issuer_cik", "owner_cik", "known", "accepted", "accn", "line_sk", "d", "acct",
            "shares_after"]  # fmt: skip
    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            *keep,
            pl.col("form").is_in(["4", "5"]),
            pl.col("trans_date").is_not_null(),
            pl.col("trans_date") <= pl.col("filed"),
            pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
        )  # fmt: skip
        .with_columns(pl.col("trans_date").alias("d"), acct.alias("acct"))
        .select(cols)
    )
    h = (
        pl.scan_parquet(INS.HOLDINGS_PATH)
        .filter(*keep, pl.col("form").is_in(["3", "4", "5"]))
        .with_columns(
            pl.min_horizontal(pl.col("period").fill_null(pl.col("known")), pl.col("known")).alias(
                "d"
            ),
            acct.alias("acct"),
        )  # fmt: skip
        .select(cols)
    )
    k = ["issuer_cik", "owner_cik", "acct", "known"]
    f = (
        pl.concat([t, h])
        .collect()
        .sort(k + ["accepted", "accn", "d", "line_sk"])
        .group_by(k, maintain_order=True)
        .agg(pl.col("d").last(), pl.col("shares_after").last().alias("sa"))
    )
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(f.rename({"d": "trans_date"}), "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "acct", "sa"
    )


@lru_cache(maxsize=1)
def _sell_plan27() -> pl.DataFrame:
    """Keys (``_SKEY27``) of sale lines (IN25's ``_sale_lines25``) with a 10b5-1 flag
    (``plan_fn`` or ``aff10b5one``; catalogue I5's PLAN)."""
    plan = pl.col("plan_fn").fill_null(False) | pl.col("aff10b5one").fill_null(False)
    t = (
        _sale_lines25(_sale_base25())
        .filter(plan)
        .select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price")
        .unique()
        .collect()
    )
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(t, "issuer_cik").select(_SKEY27).unique()


@lru_cache(maxsize=1)
def _roster_top27() -> pl.DataFrame:
    """(``security_id``, ``owner_cik``, ``known``) of Form 3/4/5 filings (owners table, known by
    ``LAST_KNOWN``) where the owner is a person and an officer titled CEO, CFO, COO, president or
    chair (IN1's title rule)."""
    from veyra.sec import insider as INS

    title = (
        pl.when(
            pl.col("officer_title").is_null()
            | pl.col("officer_title").str.to_lowercase().str.contains("see remarks")
        )
        .then(pl.col("other_text"))
        .otherwise(pl.col("officer_title"))
        .fill_null("")
        .str.to_lowercase()
        .str.replace_all(_VP, " ")
    )
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(_ENTITY)
    o = (
        pl.scan_parquet(INS.OWNERS_PATH)
        .filter(
            pl.col("in_universe"),
            pl.col("known") <= LAST_KNOWN,
            person,
            pl.col("is_officer").fill_null(False),
            title.str.contains(_TOP),
        )  # fmt: skip
        .select("issuer_cik", "owner_cik", "known")
        .unique()
        .collect()
    )
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(o, "issuer_cik").select("security_id", "owner_cik", "known").unique()


def _scum27(p, c: Ctx) -> np.ndarray:
    """(T, N) float64 cumulative split factor (new shares per old share) through each row."""

    def build():
        sp = np.asarray(p.split, dtype=np.float64)
        return np.cumprod(np.where(np.isfinite(sp) & (sp > 0), sp, 1.0), axis=0)

    return c.get("r2in27_scum", build, double=True)


def _stop27(p, known: pl.Series, days: int) -> np.ndarray:
    """Row of the first session on or after ``known`` + ``days`` calendar days."""
    dates = p.dates.astype("datetime64[D]")
    end = known.to_numpy().astype("datetime64[D]") + np.timedelta64(days, "D")
    return np.searchsorted(dates, end, "left")


def _stake_iv27(p, c: Ctx, cls: bool = False) -> pl.DataFrame:
    """Account intervals (``c``, ``owner_cik``, ``r``, ``e``, ``v``): from the K of a report
    (row ``r``) to the next report of the account or 400 days after (row ``e``, exclusive), the
    account holds ``v`` shares on the column's split basis (``cls``: see ``_stake_lines27``)."""
    f = _stake_lines27(cls)
    col, rk, rd = _cols_rows(p, f)
    ok = (col >= 0) & (rk < p.T)
    f, col, rk, rd = f.filter(pl.Series(ok)), col[ok], rk[ok], rd[ok]
    rd = np.clip(rd, np.maximum(rk - SPLIT_LAG27, 0), rk)
    v = f["sa"].to_numpy() / _scum27(p, c)[np.minimum(rd, p.T - 1), col]
    x = _stop27(p, f["known"], STAKE_DAYS27)
    g = (
        f.select("owner_cik", "acct", "known")
        .with_columns(
            pl.Series("c", col), pl.Series("r", rk), pl.Series("x", x), pl.Series("v", v)
        )  # fmt: skip
        .sort("c", "owner_cik", "acct", "r", "known", maintain_order=True)
        .group_by("c", "owner_cik", "acct", "r", maintain_order=True)
        .agg(pl.col("v").last(), pl.col("x").last())
    )
    nxt = pl.col("r").shift(-1).over("c", "owner_cik", "acct").fill_null(p.T)
    g = g.with_columns(pl.min_horizontal(pl.col("x"), nxt).alias("e"))
    return g.filter(pl.col("e") > pl.col("r")).select("c", "owner_cik", "r", "e", "v")


def _roster_iv27(p, c: Ctx) -> pl.DataFrame:
    """ROSTER intervals (``c``, ``owner_cik``, ``r``, ``e``, ``top``): IN5's ``_roster`` per
    owner (a filing counts from its K to 400 days after or the owner's next filing; none after a
    "no longer subject" filing); ``top``: that filing names a TOP officer."""
    ro = _roster_lines().join(
        _roster_top27().with_columns(pl.lit(True).alias("top")),
        on=["security_id", "owner_cik", "known"], how="left",
    ).with_columns(pl.col("top").fill_null(False))  # fmt: skip
    col, rk, _ = _cols_rows(p, ro)
    stop = _stop27(p, ro["known"], ROSTER_DAYS)
    f = (
        ro.select("owner_cik", "nsub", "top")
        .with_columns(pl.Series("c", col), pl.Series("r", rk), pl.Series("x", stop))
        .filter((pl.col("c") >= 0) & (pl.col("r") < p.T))
        .group_by("c", "owner_cik", "r")
        .agg(pl.col("nsub").any(), pl.col("top").any(), pl.col("x").max())
        .sort("c", "owner_cik", "r")
    )
    nxt = pl.col("r").shift(-1).over("c", "owner_cik").fill_null(p.T)
    f = f.with_columns(pl.min_horizontal(pl.col("x"), nxt).alias("e"))
    f = f.filter(~pl.col("nsub") & (pl.col("e") > pl.col("r")))
    return f.select("c", "owner_cik", "r", "e", "top")


def _sales27(p, c: Ctx) -> pl.DataFrame:
    """Sale lines (``_sell_nv25``) on the panel: ``c``, ``owner_cik``, ``r`` (row of K), ``s``
    (shares on the column's split basis at the trade date), ``plan`` (10b5-1 flag) and ``ds``
    (XS21's discretionary sale: no plan flag, not exercise-linked); first trade at most 63
    sessions before K."""
    from veyra.research.alphas.r2 import cross_source as CS

    lines = _sell_nv25()
    pl_keys = _sell_plan27().with_columns(pl.lit(True).alias("plan"))
    ds_keys = CS._sell_lines21().select(_SKEY27).unique().with_columns(pl.lit(True).alias("ds"))
    lines = (
        lines.join(pl_keys, on=_SKEY27, how="left")
        .join(ds_keys, on=_SKEY27, how="left")
        .with_columns(pl.col("plan").fill_null(False), pl.col("ds").fill_null(False))
    )
    col, rk, rtd = _cols_rows(p, lines)
    ok = (col >= 0) & (rk < p.T) & (rk - rtd <= STALE27)
    lines, col, rk, rtd = lines.filter(pl.Series(ok)), col[ok], rk[ok], rtd[ok]
    s = lines["shares"].to_numpy() / _scum27(p, c)[np.clip(rtd, 0, p.T - 1), col]
    return lines.select("owner_cik", "plan", "ds").with_columns(
        pl.Series("c", col), pl.Series("r", rk), pl.Series("s", s)
    )


def _dep27(p, c: Ctx, w: int = W27, sel: str = "all", skip: int = 0, who: str = "all",
           ew: bool = False, cls: bool = False) -> np.ndarray:  # fmt: skip
    """DEP (T, N) float32 in [0, 1]: sum over counted owners of the shares sold with K in
    (t - w, t - skip] over the sum of (STAKE + shares sold with K in (t - w, t]). Counted
    owners: on the ROSTER (TOP officers only when ``who`` == "top") with a valid STAKE.
    ``sel``: the sales in the numerator ("all", "plan", "np" = no plan flag, "ds" = XS21's
    discretionary sales); the denominator always holds every sale. ``ew``: the mean of each
    counted owner's own ratio instead. ``cls``: STAKE also counts convertible class shares
    reported as derivatives. 0 where no counted owner sold; NaN where none counts."""
    key = f"r2in27_dep_{w}_{sel}_{skip}_{who}_{int(ew)}_{int(cls)}"
    return c.get(key, lambda: _dep_build27(p, c, w, sel, skip, who, ew, cls))


def _dep_build27(p, c: Ctx, w, sel, skip, who, ew, cls=False) -> np.ndarray:
    T = p.T
    k = ["c", "owner_cik", "r"]
    z = pl.lit(0.0)
    st = _stake_iv27(p, c, cls)
    ro = _roster_iv27(p, c)
    if who == "top":
        ro = ro.filter(pl.col("top"))
    sa = _sales27(p, c)
    num = {"all": sa, "plan": sa.filter(pl.col("plan")), "np": sa.filter(~pl.col("plan")),
           "ds": sa.filter(pl.col("ds"))}[sel]  # fmt: skip
    cols = ["dst", "dval", "dros", "dsd", "dnd", "dsn", "dnn"]

    def ev(f, row, **vals):
        return f.select(
            "c", "owner_cik", row.alias("r"),
            *[vals.get(n, z).cast(pl.Float64).alias(n) for n in cols],
        )  # fmt: skip

    one = pl.lit(1.0)
    parts = [
        ev(st, pl.col("r"), dst=pl.col("v"), dval=one),
        ev(st, pl.col("e"), dst=-pl.col("v"), dval=-one),
        ev(ro, pl.col("r"), dros=one),
        ev(ro, pl.col("e"), dros=-one),
        ev(sa, pl.col("r"), dsd=pl.col("s"), dnd=one),
        ev(sa, pl.col("r") + w, dsd=-pl.col("s"), dnd=-one),
    ]
    if skip < w:
        parts += [
            ev(num, pl.col("r") + skip, dsn=pl.col("s"), dnn=one),
            ev(num, pl.col("r") + w, dsn=-pl.col("s"), dnn=-one),
        ]
    d = (
        pl.concat(parts)
        .filter(pl.col("r") < T)
        .group_by(k)
        .agg(pl.col(cols).sum())
        .sort(k)
        .with_columns(pl.col(cols).cum_sum().over("c", "owner_cik"))
    )
    # state of each owner from its row to its next row; counts are exact (whole numbers)
    inc = (pl.col("dros") > 0.5) & (pl.col("dval") > 0.5)
    stake = pl.when(pl.col("dval") > 0.5).then(pl.col("dst").clip(0.0)).otherwise(0.0)
    sd = pl.when(pl.col("dnd") > 0.5).then(pl.col("dsd").clip(0.0)).otherwise(0.0)
    sn = pl.when(pl.col("dnn") > 0.5).then(pl.col("dsn").clip(0.0)).otherwise(0.0)
    tot = stake + sd
    if ew:
        nv = pl.when(inc & (tot > 0)).then(sn / tot).otherwise(0.0)
        dv = pl.when(inc).then(1.0).otherwise(0.0)
    else:
        nv = pl.when(inc).then(sn).otherwise(0.0)
        dv = pl.when(inc).then(tot).otherwise(0.0)
    d = d.with_columns(
        nv.alias("nv"), dv.alias("dv"), inc.cast(pl.Int32).alias("cnt"),
        (inc & (pl.col("dnn") > 0.5)).cast(pl.Int32).alias("cs"),
    ).select(k + ["nv", "dv", "cnt", "cs"])  # fmt: skip
    vals = ["nv", "dv", "cnt", "cs"]
    d = d.with_columns([(pl.col(n) - pl.col(n).shift(1).over("c", "owner_cik").fill_null(0))
                        .alias(n) for n in vals])  # fmt: skip
    d = d.group_by("c", "r").agg(pl.col(vals).sum())
    cc, rr = d["c"].to_numpy(), d["r"].to_numpy()
    arr = {}
    for n in vals:
        a = np.zeros((T, p.N), dtype=np.float64 if n in ("nv", "dv") else np.int64)
        np.add.at(a, (rr, cc), d[n].to_numpy())
        arr[n] = np.cumsum(a, axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        dep = np.where(arr["cs"] > 0, arr["nv"] / arr["dv"], 0.0)
    dep = np.where(arr["cnt"] > 0, np.clip(dep, 0.0, 1.0), np.nan)
    return dep.astype(np.float32)


_N27 = "r2_in27_stake_depletion"
_DESC27 = (
    "IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, "
    "plans and exercise-linked sales included, sell-to-cover excluded) by officers and "
    "directors who are people on the roster with a known stake, with K in the last W "
    "sessions, over the sum of (stake + those sales); stake = the latest shares after of each "
    "common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted"
)
_CAT27 = "; score -DEP, carried (0 where no counted owner sold; no score where none counts)"


@alpha(_N27, FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 252 sessions", horizon="3-12m")
def in27_main(p, c):
    return -_dep27(p, c)


@alpha(f"{_N27}__w126", FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 126 sessions (variant a)",
       horizon="3-12m")  # fmt: skip
def in27_w126(p, c):
    return -_dep27(p, c, 126)


@alpha(f"{_N27}__w504", FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 504 sessions (variant a)",
       horizon="3-12m")  # fmt: skip
def in27_w504(p, c):
    return -_dep27(p, c, 504)


@alpha(
    f"{_N27}__ew",
    FAMILY,
    "IN27",
    _DESC27 + "; score minus the equal-weighted mean of each "
    "counted owner's own ratio (variant b), W = 252 sessions, carried",
    horizon="3-12m",
)
def in27_ew(p, c):
    return -_dep27(p, c, ew=True)


@alpha(f"{_N27}__top", FAMILY, "IN27", _DESC27 + _CAT27 + "; CEO, CFO, COO, president and chair "
       "only (variant c), W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_top(p, c):
    return -_dep27(p, c, who="top")


@alpha(
    f"{_N27}__np",
    FAMILY,
    "IN27",
    _DESC27 + _CAT27 + "; numerator: sales without a 10b5-1 "
    "flag only (variant d; denominator unchanged), W = 252 sessions",
    horizon="3-12m",
)
def in27_np(p, c):
    return -_dep27(p, c, sel="np")


@alpha(f"{_N27}__plan", FAMILY, "IN27", _DESC27 + _CAT27 + "; numerator: 10b5-1 plan sales "
       "only (doubt clause: the mirror of __np; denominator unchanged), W = 252 sessions",
       horizon="3-12m")  # fmt: skip
def in27_plan(p, c):
    return -_dep27(p, c, sel="plan")


@alpha(f"{_N27}__ds", FAMILY, "IN27", _DESC27 + _CAT27 + "; numerator: XS21's discretionary "
       "sales only (no plan flag, not exercise-linked; denominator unchanged), W = 252 sessions",
       horizon="3-12m")  # fmt: skip
def in27_ds(p, c):
    return -_dep27(p, c, sel="ds")


@alpha(f"{_N27}__skip63", FAMILY, "IN27", _DESC27 + _CAT27 + "; numerator: sales with K in "
       "(t - 252, t - 63] only, the last 63 sessions removed (doubt clause; denominator "
       "unchanged)", horizon="3-12m")  # fmt: skip
def in27_skip63(p, c):
    return -_dep27(p, c, skip=SKIP27)


DM_LAGS27 = tuple(range(0, 694, 21))  # DEP sampled monthly over about 3 years (34 samples)
DM_NEED27 = 24  # at least two years of the samples


def _dm27(x: np.ndarray, lags=DM_LAGS27, need: int = DM_NEED27) -> np.ndarray:
    """x minus the mean of x at the ``lags`` (NaN where fewer than ``need`` are finite)."""
    acc = np.zeros(x.shape, dtype=np.float64)
    n = np.zeros(x.shape, dtype=np.int32)
    for lag in lags:
        y = ops.delay(x, lag) if lag else x
        f = np.isfinite(y)
        acc += np.where(f, y, 0.0)
        n += f
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(n >= need, acc / n, np.nan)
    return (x - m).astype(np.float32)


@alpha(f"{_N27}__dm3y", FAMILY, "IN27", _DESC27 + "; score -(DEP - its own mean over the "
       "trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples) "
       "(variant e), W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_dm3y(p, c):
    return -_dm27(_dep27(p, c))


@alpha(f"{_N27}__sellers", FAMILY, "IN27", _DESC27 + _CAT27 + "; only firms where a counted "
       "owner sold (DEP > 0; gated): how much, given that they sold", horizon="3-12m",
       gated=True)  # fmt: skip
def in27_sellers(p, c):
    d = _dep27(p, c)
    return ops.gate(-d, d > 0)


@alpha(
    f"{_N27}__any",
    FAMILY,
    "IN27",
    "IN27 control: -1 where a counted owner sold in the last "
    "252 sessions (DEP > 0), 0 where none did; the same names as the main",
    horizon="3-12m",
)
def in27_any(p, c):
    d = _dep27(p, c)
    return np.where(np.isfinite(d), -(d > 0).astype(np.float32), np.float32(np.nan))


def _xmr27(p, c: Ctx, x: np.ndarray, min_n: int = 50) -> np.ndarray:
    """Each session, the residual of x on the ranks of 12-1 momentum (log return t-253 ..
    t-22) and 1-month reversal (t-22 .. t-1) across universe names with all three (OLS with
    a constant); bars through t-1."""
    lp = np.asarray(p.logp, dtype=np.float64)
    mom = ops.delay(lp, 22) - ops.delay(lp, 253)
    rev = ops.delay(lp, 1) - ops.delay(lp, 22)
    out = np.full(x.shape, np.nan, dtype=np.float32)
    u = c.univ
    for t in range(x.shape[0]):
        m = u[t] & np.isfinite(x[t]) & np.isfinite(mom[t]) & np.isfinite(rev[t])
        if m.sum() < min_n:
            continue
        a = np.argsort(np.argsort(mom[t, m])) / m.sum()
        b = np.argsort(np.argsort(rev[t, m])) / m.sum()
        X = np.column_stack([np.ones(m.sum()), a, b])
        y = x[t, m].astype(np.float64)
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        out[t, m] = (y - X @ beta).astype(np.float32)
    return out


@alpha(f"{_N27}__xmr", FAMILY, "IN27", _DESC27 + "; score -DEP's residual each session on the "
       "ranks of 12-1 momentum and 1-month reversal (insiders sell after run-ups), W = 252 "
       "sessions", horizon="3-12m")  # fmt: skip
def in27_xmr(p, c):
    return -_xmr27(p, c, _dep27(p, c))


@alpha(f"{_N27}__z", FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 252 sessions, z-scored (heavy "
       "depleters weigh more)", horizon="3-12m", transform="z")  # fmt: skip
def in27_z(p, c):
    return -_dep27(p, c)


@alpha(f"{_N27}__small", FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 252 sessions, the less liquid "
       "half of the universe only (63-session dollar volume through t-1)", horizon="3-12m",
       gated=True)  # fmt: skip
def in27_small(p, c):
    return ops.gate(-_dep27(p, c), _half(c, True))


@alpha(f"{_N27}__large", FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 252 sessions, the more liquid "
       "half of the universe only (63-session dollar volume through t-1)", horizon="3-12m",
       gated=True)  # fmt: skip
def in27_large(p, c):
    return ops.gate(-_dep27(p, c), _half(c, False))


@alpha(f"{_N27}__cls", FAMILY, "IN27", _DESC27 + _CAT27 + "; W = 252 sessions; stake also counts "
       "convertible class A/B/C shares reported as derivatives (no or a zero exercise price; "
       "dual-class founders)", horizon="3-12m")  # fmt: skip
def in27_cls(p, c):
    return -_dep27(p, c, cls=True)


# Round 2 (after batch 1's event study): returns rise with DEP up to about 30% and fall only
# in the heavy tail, while firms whose insiders sold nothing lag most. These forms keep only
# the tail: every name below the threshold ties at 0.
TAIL27 = 0.3  # DEP above this counts as heavy depletion


def _tail27(d: np.ndarray, thr: float = TAIL27) -> np.ndarray:
    """-max(DEP - thr, 0); NaN stays NaN."""
    return -np.maximum(d - np.float32(thr), np.float32(0.0))


@alpha(f"{_N27}__tail30", FAMILY, "IN27", _DESC27 + "; score -max(DEP - 0.3, 0): heavy "
       "depletion only, every name below 30% tied at 0, carried; W = 252 sessions",
       horizon="3-12m")  # fmt: skip
def in27_tail30(p, c):
    return _tail27(_dep27(p, c))


@alpha(f"{_N27}__tail50", FAMILY, "IN27", _DESC27 + "; score -1 where DEP >= 0.5, else 0 "
       "(carried); W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_tail50(p, c):
    d = _dep27(p, c)
    return np.where(np.isfinite(d), -(d >= 0.5).astype(np.float32), np.float32(np.nan))


@alpha(f"{_N27}__tail30_s", FAMILY, "IN27", _DESC27 + "; score -max(DEP - 0.3, 0) among firms "
       "where a counted owner sold (DEP > 0; gated: the no-selling firms left out); W = 252 "
       "sessions", horizon="3-12m", gated=True)  # fmt: skip
def in27_tail30_s(p, c):
    d = _dep27(p, c)
    return ops.gate(_tail27(d), d > 0)


@alpha(f"{_N27}__plan_tail30", FAMILY, "IN27", _DESC27 + "; numerator: 10b5-1 plan sales only; "
       "score -max(DEP - 0.3, 0), carried; W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_plan_tail30(p, c):
    return _tail27(_dep27(p, c, sel="plan"))


@alpha(
    f"{_N27}__np_tail30",
    FAMILY,
    "IN27",
    _DESC27 + "; numerator: sales without a 10b5-1 "
    "flag only; score -max(DEP - 0.3, 0), carried; W = 252 sessions",
    horizon="3-12m",
)
def in27_np_tail30(p, c):
    return _tail27(_dep27(p, c, sel="np"))


# Round 2: DEP against the firm's own history (variant e) works where the level does not;
# its plateau and the sale types inside it.
DM2_LAGS27 = tuple(range(0, 484, 21))  # about 2 years (24 samples)


@alpha(f"{_N27}__dm2y", FAMILY, "IN27", _DESC27 + "; score -(DEP - its own mean over the "
       "trailing 2 years, sampled every 21 sessions at lags 0 .. 483, at least 16 samples), "
       "W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_dm2y(p, c):
    return -_dm27(_dep27(p, c), DM2_LAGS27, 16)


@alpha(f"{_N27}__w126_dm3y", FAMILY, "IN27", _DESC27 + "; score -(DEP - its own mean over the "
       "trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), "
       "W = 126 sessions", horizon="3-12m")  # fmt: skip
def in27_w126_dm3y(p, c):
    return -_dm27(_dep27(p, c, 126))


@alpha(
    f"{_N27}__ds_dm3y",
    FAMILY,
    "IN27",
    _DESC27 + "; numerator: XS21's discretionary sales "
    "only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions "
    "at lags 0 .. 693, at least 24 samples), W = 252 sessions",
    horizon="3-12m",
)
def in27_ds_dm3y(p, c):
    return -_dm27(_dep27(p, c, sel="ds"))


@alpha(f"{_N27}__plan_dm3y", FAMILY, "IN27", _DESC27 + "; numerator: 10b5-1 plan sales only; "
       "score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags "
       "0 .. 693, at least 24 samples), W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_plan_dm3y(p, c):
    return -_dm27(_dep27(p, c, sel="plan"))


@alpha(f"{_N27}__cls_dm3y", FAMILY, "IN27", _DESC27 + "; stake also counts convertible class "
       "shares reported as derivatives; score -(DEP - its own mean over the trailing 3 years, "
       "sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions",
       horizon="3-12m")  # fmt: skip
def in27_cls_dm3y(p, c):
    return -_dm27(_dep27(p, c, cls=True))


# Round 3: the firm-relative form (__dm3y) under the doubt clauses, by tier and by size.
_DM27 = ("; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at "
         "lags 0 .. 693, at least 24 samples), W = 252 sessions")  # fmt: skip


@alpha(f"{_N27}__np_dm3y", FAMILY, "IN27", _DESC27 + "; numerator: sales without a 10b5-1 flag "
       "only" + _DM27, horizon="3-12m")  # fmt: skip
def in27_np_dm3y(p, c):
    return -_dm27(_dep27(p, c, sel="np"))


@alpha(f"{_N27}__skip63_dm3y", FAMILY, "IN27", _DESC27 + "; numerator: sales with K in (t - 252, "
       "t - 63] only (doubt clause)" + _DM27, horizon="3-12m")  # fmt: skip
def in27_skip63_dm3y(p, c):
    return -_dm27(_dep27(p, c, skip=SKIP27))


@alpha(f"{_N27}__top_dm3y", FAMILY, "IN27", _DESC27 + "; CEO, CFO, COO, president and chair "
       "only" + _DM27, horizon="3-12m")  # fmt: skip
def in27_top_dm3y(p, c):
    return -_dm27(_dep27(p, c, who="top"))


@alpha(
    f"{_N27}__dm3y_small",
    FAMILY,
    "IN27",
    _DESC27 + _DM27 + "; the less liquid half of the "
    "universe only (63-session dollar volume through t-1)",
    horizon="3-12m",
    gated=True,
)
def in27_dm3y_small(p, c):
    return ops.gate(-_dm27(_dep27(p, c)), _half(c, True))


@alpha(
    f"{_N27}__dm3y_large",
    FAMILY,
    "IN27",
    _DESC27 + _DM27 + "; the more liquid half of the "
    "universe only (63-session dollar volume through t-1)",
    horizon="3-12m",
    gated=True,
)
def in27_dm3y_large(p, c):
    return ops.gate(-_dm27(_dep27(p, c)), _half(c, False))


# Round 4: the chiefs' firm-relative depletion (__top_dm3y): plateau and non-plan sales.
@alpha(
    f"{_N27}__top_np_dm3y",
    FAMILY,
    "IN27",
    _DESC27 + "; CEO, CFO, COO, president and chair "
    "only; numerator: sales without a 10b5-1 flag only" + _DM27,
    horizon="3-12m",
)
def in27_top_np_dm3y(p, c):
    return -_dm27(_dep27(p, c, sel="np", who="top"))


@alpha(f"{_N27}__top_dm2y", FAMILY, "IN27", _DESC27 + "; CEO, CFO, COO, president and chair "
       "only; score -(DEP - its own mean over the trailing 2 years, sampled every 21 sessions at "
       "lags 0 .. 483, at least 16 samples), W = 252 sessions", horizon="3-12m")  # fmt: skip
def in27_top_dm2y(p, c):
    return -_dm27(_dep27(p, c, who="top"), DM2_LAGS27, 16)


@alpha(
    f"{_N27}__top_w126_dm3y",
    FAMILY,
    "IN27",
    _DESC27 + "; CEO, CFO, COO, president and "
    "chair only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 "
    "sessions at lags 0 .. 693, at least 24 samples), W = 126 sessions",
    horizon="3-12m",
)
def in27_top_w126_dm3y(p, c):
    return -_dm27(_dep27(p, c, 126, who="top"))


# =========================================================================== IN32 plan_stop
# IN32 ``plan_stop``: stopping or not renewing a 10b5-1 plan is the one legal way to act on good
# news: no trade is made, so nothing is reported. A monthly plan seller who goes quiet while the
# price is still above the plan's selling prices is choosing to keep the stock.
# - Sale lines: every code S non-derivative disposal of an officer or director who is a person
#   (IN25's ``_sale_lines25``: catalogue I1's filters, no amendments); PLAN = ``plan_fn`` or
#   ``aff10b5one`` (catalogue I5). An owner-month is owner x issuer x calendar month of
#   ``trans_date``; it is known from the earliest K of its lines.
# - Plan runner at month m: PLAN owner-months known by D in at least 4 of the 5 months before m.
#   Check date D = the 8th session of month m + 1.
# - Event at D if (i) no S line of the owner (plan or not) with a trade date in m is known by D;
#   (ii) the owner is on the ROSTER at D (IN27's intervals) and STAKE(D) >= 0.25 x STAKE at the
#   last session on or before D - 182 days, each as known on its own day (IN27's account
#   intervals; both valid, the earlier one > 0); (iii) logp(D - 1) >= the lowest logp at the
#   trade dates of the owner's PLAN lines with trade dates in the 6 months before m known by D.
# - x = 1 per owner, 2 for TOP (the roster filing names a CEO, CFO, COO, president or chair);
#   score DEC(x, 60) (catalogue I7; NaN on sessions with fewer than 20 live names).
# Report: docs/alpha_research/reports/insider_trades/IN32.md.
# Timing: every filing counts from its K (public by 15:30) and the event is traded at the close
# of D; trade dates only place lines in months and pick the closes of past sale dates (all
# before D); the price test reads logp through D - 1. Look-back: cadence and price months
# reach at most 15 months before D (quarterly variant), the earlier STAKE 182 days plus its
# reports' 400 days and 21 sessions of split basis (about 420 sessions), roster filings 400
# days; the score adds H - 1 <= 119 sessions (< 1,008).

DAY32 = 8  # check date D: the 8th session of the period after m
SPAN32 = 5  # cadence: the periods before m that are counted
NEED32 = 4  # ... a PLAN owner-month known by D in at least this many of them
FLOOR32 = 0.25  # (ii): STAKE(D) >= this share of STAKE 6 months earlier
BACK32 = 182  # calendar days: "6 months earlier"
PXM32 = 6  # (iii): PLAN sale dates in the 6 months before m
H32 = 60  # DEC horizon, sessions
TOPW32 = 2.0  # TOP owners count twice


@lru_cache(maxsize=1)
def _slines32() -> pl.DataFrame:
    """Every code S non-derivative disposal of an officer or director who is a person
    (``_sale_lines25``: catalogue I1's filters, no amendments, known by ``LAST_KNOWN``): one row
    per (``security_id``, ``owner_cik``, ``known``, ``trans_date``, ``plan``); ``plan``: the
    line has a 10b5-1 flag (``plan_fn`` or ``aff10b5one``; catalogue I5's PLAN)."""
    plan = pl.col("plan_fn").fill_null(False) | pl.col("aff10b5one").fill_null(False)
    s = (
        _sale_lines25(_sale_base25())
        .select("issuer_cik", "owner_cik", "known", "trans_date", plan.alias("plan"))
        .unique()
        .collect()
    )
    from veyra.research.alphas.dx import _ev_common as E

    k = ["security_id", "owner_cik", "known", "trans_date", "plan"]
    return E.with_security(s, "issuer_cik").select(k).unique().sort(k)


def _per32(d: np.ndarray, unit: str) -> np.ndarray:
    """Calendar period of datetime64[D] dates: months since 1970-01 (``unit`` "m") or
    quarters since 1970-Q1 ("q")."""
    m = d.astype("datetime64[M]").astype(np.int64)
    return m if unit == "m" else m // 3


def _check32(p, unit: str, day: int, gap: int = 1) -> pl.DataFrame:
    """(``P``, ``r``): the row of the ``day``-th session of period P + ``gap``, the check date
    of period P (periods without such a session on the panel are left out)."""
    rp = _per32(p.dates.astype("datetime64[D]"), unit)
    per = np.arange(rp[0] - gap, rp[-1] + 1, dtype=np.int64)
    d = np.searchsorted(rp, per + gap, "left") + day - 1
    ok = d < p.T
    ok[ok] = rp[d[ok]] == per[ok] + gap
    return pl.DataFrame({"P": per[ok], "r": d[ok].astype(np.int64)})


def _stake_acct32(p, c: Ctx, cls: bool = False) -> pl.DataFrame:
    """IN27's account intervals (``_stake_iv27``) with the account kept: (``c``,
    ``owner_cik``, ``acct``, ``sr``, ``se``, ``v``), sorted by ``sr``; per account they do not
    overlap."""
    f = _stake_lines27(cls)
    col, rk, rd = _cols_rows(p, f)
    ok = (col >= 0) & (rk < p.T)
    f, col, rk, rd = f.filter(pl.Series(ok)), col[ok], rk[ok], rd[ok]
    rd = np.clip(rd, np.maximum(rk - SPLIT_LAG27, 0), rk)
    v = f["sa"].to_numpy() / _scum27(p, c)[np.minimum(rd, p.T - 1), col]
    x = _stop27(p, f["known"], STAKE_DAYS27)
    g = (
        f.select("owner_cik", "acct", "known")
        .with_columns(
            pl.Series("c", col), pl.Series("r", rk), pl.Series("x", x), pl.Series("v", v)
        )  # fmt: skip
        .sort("c", "owner_cik", "acct", "r", "known", maintain_order=True)
        .group_by("c", "owner_cik", "acct", "r", maintain_order=True)
        .agg(pl.col("v").last(), pl.col("x").last())
    )
    nxt = pl.col("r").shift(-1).over("c", "owner_cik", "acct").fill_null(p.T)
    g = g.with_columns(pl.min_horizontal(pl.col("x"), nxt).alias("e"))
    g = g.filter(pl.col("e") > pl.col("r"))
    return g.select("c", "owner_cik", "acct", pl.col("r").alias("sr"), pl.col("e").alias("se"),
                    "v").sort("sr")  # fmt: skip


def _stake_at32(st: pl.DataFrame, q: pl.DataFrame, row: str) -> pl.DataFrame:
    """STAKE at row ``row`` of each (``c``, ``owner_cik``, ``row``) of ``q``: the sum over the
    owner's accounts whose interval covers the row (null where none does)."""
    k = ["c", "owner_cik", row]
    acc = st.select("c", "owner_cik", "acct").unique()
    qq = q.select(k).unique().join(acc, on=["c", "owner_cik"]).sort(row)
    j = qq.join_asof(st, left_on=row, right_on="sr", by=["c", "owner_cik", "acct"],
                     strategy="backward", check_sortedness=False)  # fmt: skip
    j = j.filter(pl.col("se") > pl.col(row))
    return j.group_by(k).agg(pl.col("v").sum().alias("stk"))


def _ev32(p, c: Ctx, unit: str = "m", span: int = SPAN32, need: int = NEED32,
          day: int = DAY32, cls: bool = False, gap: int = 1) -> pl.DataFrame:  # fmt: skip
    """Cached ``_ev_build32``."""
    key = f"r2in32_ev_{unit}_{span}_{need}_{day}_{int(cls)}_{gap}"
    return c.get(key, lambda: _ev_build32(p, c, unit, span, need, day, cls, gap))


def _ev_build32(p, c: Ctx, unit, span, need, day, cls, gap=1) -> pl.DataFrame:
    """Plan-runner checks: one row per (column ``c``, ``owner_cik``, period ``P``) where the
    owner has PLAN owner-periods known by the check date ``r`` (= D) in at least ``need`` of
    the ``span`` periods before P. Flags (all from filings with K <= D):
    ``stop`` (i): no S line with a trade date in P is known by D;
    ``late``: such a line exists but is known only after D (diagnostic; never in a score);
    ``res``: an S line with a trade date in P + 1 is already known by D.
    ``gap`` 2: D is in period P + 2 and the stop needs no S line in P and P + 1 (``res``:
    in P + 2).
    ``ros``, ``top``: on the ROSTER at D, and its roster filing names a TOP officer;
    ``st1``, ``st0``: STAKE at D and at the last session on or before D - 182 days (null where
    no account counts); ``pmin``: the lowest logp at the trade dates of the owner's PLAN lines
    with trade dates in the 6 months before P (2 quarters for ``unit`` "q") known by D;
    ``px``: logp at D - 1."""
    s = _slines32()
    col, rk, rtd = _cols_rows(p, s)
    tp = _per32(s["trans_date"].to_numpy().astype("datetime64[D]"), unit)
    ok = (col >= 0) & (rk < p.T) & (rtd >= 0)
    ln = (
        s.select("owner_cik", "plan")
        .with_columns(
            pl.Series("c", col), pl.Series("k", rk), pl.Series("td", rtd), pl.Series("tp", tp)
        )  # fmt: skip
        .filter(pl.Series(ok))
    )
    chk = _check32(p, unit, day, gap)
    oc = ["c", "owner_cik"]
    sm = ln.group_by(oc + ["tp"]).agg(pl.col("k").min())
    pm = ln.filter(pl.col("plan")).group_by(oc + ["tp"]).agg(pl.col("k").min())
    run = (
        pm.with_columns(pl.int_ranges(1, span + 1, dtype=pl.Int64).alias("s"))
        .explode("s")
        .with_columns((pl.col("tp") + pl.col("s")).alias("P"))
        .join(chk, on="P")
        .filter(pl.col("k") <= pl.col("r"))
        .group_by(oc + ["P", "r"])
        .agg(pl.len().alias("n"))
        .filter(pl.col("n") >= need)
    )
    cur = (
        sm.with_columns(pl.int_ranges(0, gap, dtype=pl.Int64).alias("g"))
        .explode("g")
        .group_by(oc + [(pl.col("tp") - pl.col("g")).alias("P")])
        .agg(pl.col("k").min().alias("kc"))
    )
    nx = sm.select(oc + [(pl.col("tp") - gap).alias("P"), pl.col("k").alias("kn")])
    run = run.join(cur, on=oc + ["P"], how="left").join(nx, on=oc + ["P"], how="left")
    run = run.with_columns(
        (pl.col("kc").is_null() | (pl.col("kc") > pl.col("r"))).alias("stop"),
        (pl.col("kc").is_not_null() & (pl.col("kc") > pl.col("r"))).alias("late"),
        (pl.col("kn").is_not_null() & (pl.col("kn") <= pl.col("r"))).alias("res"),
    ).drop("kc", "kn")
    # ROSTER at D (IN27's per-owner intervals do not overlap)
    ro = _roster_iv27(p, c).select(oc + [pl.col("r").alias("r0"), "e", "top"]).sort("r0")
    run = run.sort("r").join_asof(ro, left_on="r", right_on="r0", by=oc, strategy="backward",
                                  check_sortedness=False)  # fmt: skip
    run = run.with_columns(
        (pl.col("e").is_not_null() & (pl.col("e") > pl.col("r"))).alias("ros"),
        (pl.col("e").is_not_null() & (pl.col("e") > pl.col("r")) & pl.col("top").fill_null(False))
        .alias("top"),
    ).drop("r0", "e")  # fmt: skip
    # (ii) and (iii) on every check (the scores use them on the stops; __vsrun_px on all)
    dates = p.dates.astype("datetime64[D]")
    st = run
    r = st["r"].to_numpy()
    r6 = np.searchsorted(dates, dates[r] - np.timedelta64(BACK32, "D"), "right") - 1
    st = st.with_columns(pl.Series("r6", r6.astype(np.int64)))
    sk = _stake_acct32(p, c, cls)
    st = st.join(_stake_at32(sk, st.filter(pl.col("r6") >= 0), "r"), on=oc + ["r"], how="left")
    st = st.rename({"stk": "st1"})
    st = st.join(_stake_at32(sk, st.filter(pl.col("r6") >= 0), "r6"), on=oc + ["r6"],
                 how="left").rename({"stk": "st0"})  # fmt: skip
    lp = np.asarray(p.logp, dtype=np.float64)
    pk = (
        ln.with_columns(pl.Series("lp", lp[ln["td"].to_numpy(), ln["c"].to_numpy()]))
        .with_columns(pl.col("lp").fill_nan(None))
        .filter(pl.col("plan"))
        .group_by(oc + ["tp", "k"])
        .agg(pl.col("lp").min())
    )
    back = PXM32 if unit == "m" else PXM32 // 3
    pk = (
        pk.with_columns(pl.int_ranges(1, back + 1, dtype=pl.Int64).alias("s"))
        .explode("s")
        .with_columns((pl.col("tp") + pl.col("s")).alias("P"))
        .join(st.select(oc + ["P", "r"]), on=oc + ["P"])
        .filter(pl.col("k") <= pl.col("r"))
        .group_by(oc + ["P"])
        .agg(pl.col("lp").min().alias("pmin"))
    )
    st = st.join(pk, on=oc + ["P"], how="left")
    px = lp[np.maximum(st["r"].to_numpy() - 1, 0), st["c"].to_numpy()]
    st = st.with_columns(pl.Series("px", np.where(st["r"].to_numpy() >= 1, px, np.nan)))
    st = st.with_columns(pl.col("px").fill_nan(None), pl.col("pmin").fill_nan(None)).drop("r6")
    return st.sort("r", "c", "owner_cik", "P")


def _sel32(ev: pl.DataFrame, ii: str = "pass", iii: str = "pass", who: str = "all",
           nxt: bool = False) -> pl.DataFrame:  # fmt: skip
    """The stop events of ``_ev32``: on the ROSTER at D; ``ii`` / ``iii`` "pass" (the screen
    holds), "fail" (it fails) or "any"; ``who`` "top": TOP owners only; ``nxt``: no S line with
    a trade date in the next period known by D either."""
    ev = ev.filter(pl.col("stop") & pl.col("ros"))
    okii = (pl.col("st0") > 0) & (pl.col("st1") >= FLOOR32 * pl.col("st0"))
    okiii = pl.col("px") >= pl.col("pmin")
    if ii == "pass":
        ev = ev.filter(okii.fill_null(False))
    elif ii == "fail":
        ev = ev.filter(~okii.fill_null(True))
    if iii == "pass":
        ev = ev.filter(okiii.fill_null(False))
    elif iii == "fail":
        ev = ev.filter(~okiii.fill_null(True))
    if who == "top":
        ev = ev.filter(pl.col("top"))
    if nxt:
        ev = ev.filter(~pl.col("res"))
    return ev


def _ps32(p, c: Ctx, h: int = H32, topw: float = TOPW32, ii: str = "pass", iii: str = "pass",
          who: str = "all", nxt: bool = False, **kw) -> np.ndarray:  # fmt: skip
    """DEC(x, h) over the stop events (``_sel32``), x = ``topw`` for TOP owners, else 1
    (``kw``: ``_ev32``'s period, cadence, check day and stake options)."""
    ev = _sel32(_ev32(p, c, **kw), ii, iii, who, nxt)
    x = np.where(ev["top"].to_numpy(), topw, 1.0)
    return _dec(p, c, ev, x, h)


_N32 = "r2_in32_plan_stop"
_DESC32 = (
    "IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month "
    "m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED "
    "of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D "
    "if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on "
    "the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the "
    "close of D - 1 (log total return) is at or above the lowest close on the plan's sale "
    "dates of the 6 months before m"
)
_CAT32 = "; x = +1 per owner, 2 for CEO, CFO, COO, president or chair"


@alpha(_N32, FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months",
       horizon="1-3m")  # fmt: skip
def in32_main(p, c):
    return _ps32(p, c)


@alpha(f"{_N32}__c3of4", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 3 of 4 "
       "months (variant a)", horizon="1-3m")  # fmt: skip
def in32_c3of4(p, c):
    return _ps32(p, c, span=4, need=3)


@alpha(f"{_N32}__c6of6", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 6 of 6 "
       "months (variant a)", horizon="1-3m")  # fmt: skip
def in32_c6of6(p, c):
    return _ps32(p, c, span=6, need=6)


@alpha(f"{_N32}__noiii", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 "
       "months; without condition (iii) (variant b)", horizon="1-3m")  # fmt: skip
def in32_noiii(p, c):
    return _ps32(p, c, iii="any")


@alpha(f"{_N32}__failiii", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 "
       "months; doubt clause: only stops that FAIL condition (iii) (price below the plan's "
       "range: mechanical pauses)", horizon="1-3m")  # fmt: skip
def in32_failiii(p, c):
    return _ps32(p, c, iii="fail")


@alpha(f"{_N32}__qtr", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); quarterly "
       "cadence (variant c): calendar quarters in place of months, flagged sales in each of "
       "the 4 quarters before quarter m, none with a trade date in m known by the 8th session "
       "after it; the price test over the 2 quarters before m", horizon="1-3m")  # fmt: skip
def in32_qtr(p, c):
    return _ps32(p, c, unit="q", span=4, need=4)


@alpha(f"{_N32}__h30", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 30); 4 of 5 months "
       "(variant d)", horizon="1-3m")  # fmt: skip
def in32_h30(p, c):
    return _ps32(p, c, h=30)


@alpha(f"{_N32}__h120", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 120); 4 of 5 "
       "months (variant d)", horizon="1-3m")  # fmt: skip
def in32_h120(p, c):
    return _ps32(p, c, h=120)


@alpha(f"{_N32}__top", FAMILY, "IN32", _DESC32 + "; CEO, CFO, COO, president or chair only, "
       "x = 1; score DEC(x, 60); 4 of 5 months", horizon="1-3m")  # fmt: skip
def in32_top(p, c):
    return _ps32(p, c, topw=1.0, who="top")


@alpha(f"{_N32}__eq", FAMILY, "IN32", _DESC32 + "; x = +1 per owner (all owners alike); score "
       "DEC(x, 60); 4 of 5 months", horizon="1-3m")  # fmt: skip
def in32_eq(p, c):
    return _ps32(p, c, topw=1.0)


@alpha(f"{_N32}__noii", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months; "
       "without condition (ii) (roster still required)", horizon="1-3m")  # fmt: skip
def in32_noii(p, c):
    return _ps32(p, c, ii="any")


@alpha(f"{_N32}__vsrun", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 "
       "months; traded only in firms with a plan runner on the roster checked in the last 60 "
       "sessions (stops against runners who kept selling)", horizon="1-3m",
       gated=True)  # fmt: skip
def in32_vsrun(p, c):
    ev = _ev32(p, c).filter(pl.col("ros"))
    live = _live_owners(p, ev.select("r", "c", "owner_cik"), H32) > 0
    return ops.gate(_ps32(p, c), live)


@alpha(f"{_N32}__d15", FAMILY, "IN32", _DESC32.replace("8th session", "15th session") + _CAT32
       + "; score DEC(x, 60); 4 of 5 months; check date D = the 15th session (late filers "
       "have more time to show up)", horizon="1-3m")  # fmt: skip
def in32_d15(p, c):
    return _ps32(p, c, day=15)


@alpha(f"{_N32}__nxt", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months; "
       "also no sale with a trade date in month m + 1 known by D (not resumed)",
       horizon="1-3m")  # fmt: skip
def in32_nxt(p, c):
    return _ps32(p, c, nxt=True)


@alpha(f"{_N32}__cls", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months; "
       "the stake also counts convertible class shares reported as derivatives (IN27's __cls)",
       horizon="1-3m")  # fmt: skip
def in32_cls(p, c):
    return _ps32(p, c, cls=True)


@alpha(f"{_N32}__z", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months; z "
       "transform (owners and decay size the bet)", horizon="1-3m", transform="z")  # fmt: skip
def in32_z(p, c):
    return _ps32(p, c)


@alpha(f"{_N32}__small", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months; "
       "the less liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="1-3m", gated=True)  # fmt: skip
def in32_small(p, c):
    return ops.gate(_ps32(p, c), _half(c, True))


@alpha(f"{_N32}__large", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 months; "
       "the more liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="1-3m", gated=True)  # fmt: skip
def in32_large(p, c):
    return ops.gate(_ps32(p, c), _half(c, False))


# Round 2: the stops do no better than the plan runners who kept selling (__vsrun 0.01; event
# study: +51 against +35 bp over 63 sessions), so the main may be a bet on firms with plan
# sellers. A control holds those runners; a like-for-like contrast keeps only runners whose
# price is still above the plan's range; the lags of the check date; two pairings of the
# levers that helped (3 of 4 months, no price test, faster decay).
@alpha(f"{_N32}__ctrl_run", FAMILY, "IN32", "IN32 control: plan runners (officers and "
       "directors with 10b5-1 flagged sales in at least 4 of the 5 months before m, as known at "
       "D = the 8th session of month m + 1) on the roster who did NOT stop (a sale with a trade "
       "date in m known by D); x = +1 per owner, 2 for CEO, CFO, COO, president or chair; "
       "score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in32_ctrl_run(p, c):
    ev = _ev32(p, c).filter(~pl.col("stop") & pl.col("ros")).sort("r", "c", "owner_cik")
    return _dec(p, c, ev, np.where(ev["top"].to_numpy(), TOPW32, 1.0), H32)


@alpha(f"{_N32}__vsrun_px", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 4 of 5 "
       "months; traded only in firms with a plan runner on the roster passing (ii) and (iii) "
       "checked in the last 60 sessions (stops against runners with the same screens who kept "
       "selling)", horizon="1-3m", gated=True)  # fmt: skip
def in32_vsrun_px(p, c):
    ev = _sel32(_ev32(p, c).with_columns(pl.lit(True).alias("stop")))
    live = _live_owners(p, ev.select("r", "c", "owner_cik"), H32) > 0
    return ops.gate(_ps32(p, c), live)


@alpha(f"{_N32}__d3", FAMILY, "IN32", _DESC32.replace("8th session", "3rd session") + _CAT32
       + "; score DEC(x, 60); 4 of 5 months; check date D = the 3rd session (earlier, more "
       "late filings missed)", horizon="1-3m")  # fmt: skip
def in32_d3(p, c):
    return _ps32(p, c, day=3)


@alpha(f"{_N32}__noiii_h30", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 30); 4 of 5 "
       "months; without condition (iii)", horizon="1-3m")  # fmt: skip
def in32_noiii_h30(p, c):
    return _ps32(p, c, h=30, iii="any")


@alpha(f"{_N32}__c3of4_noiii", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 60); 3 of 4 "
       "months; without condition (iii)", horizon="1-3m")  # fmt: skip
def in32_c3of4_noiii(p, c):
    return _ps32(p, c, span=4, need=3, iii="any")


# Round 3: the control (runners who kept selling) does better than the stops (0.51 against
# 0.37), and the like-for-like contrast is flat (__vsrun_px 0.06). A third of a month's stops
# may be a skipped month rather than a stopped plan, so a stop over two silent months; and the
# control at the faster decay of the best expression so far (__noiii_h30).
@alpha(f"{_N32}__stop2", FAMILY, "IN32", _DESC32.replace("month m + 1", "month m + 2") + _CAT32
       + "; score DEC(x, 60); 4 of 5 months before m; (i) over two months: no sale with a trade "
       "date in m or m + 1 known by D (a stopped plan, not a skipped month)",
       horizon="1-3m")  # fmt: skip
def in32_stop2(p, c):
    return _ps32(p, c, gap=2)


@alpha(f"{_N32}__stop2_noiii", FAMILY, "IN32", _DESC32.replace("month m + 1", "month m + 2")
       + _CAT32 + "; score DEC(x, 60); 4 of 5 months before m; (i) over two months: no sale "
       "with a trade date in m or m + 1 known by D; without condition (iii)",
       horizon="1-3m")  # fmt: skip
def in32_stop2_noiii(p, c):
    return _ps32(p, c, gap=2, iii="any")


@alpha(f"{_N32}__ctrl_run_h30", FAMILY, "IN32", "IN32 control: plan runners (officers and "
       "directors with 10b5-1 flagged sales in at least 4 of the 5 months before m, as known at "
       "D = the 8th session of month m + 1) on the roster who did NOT stop (a sale with a trade "
       "date in m known by D); x = +1 per owner, 2 for CEO, CFO, COO, president or chair; "
       "score DEC(x, 30)", horizon="1-3m")  # fmt: skip
def in32_ctrl_run_h30(p, c):
    ev = _ev32(p, c).filter(~pl.col("stop") & pl.col("ros")).sort("r", "c", "owner_cik")
    return _dec(p, c, ev, np.where(ev["top"].to_numpy(), TOPW32, 1.0), 30)


# Round 4: __noiii_h30 keeps 0.44 after the runner control (P&L correlation 0.68). Is that the
# stop? The same contrast as __vsrun_px on its events: stops (no price test) against runners
# with the stake screen who kept selling, at the same 30-session decay.
@alpha(f"{_N32}__vsrun_noiii_h30", FAMILY, "IN32", _DESC32 + _CAT32 + "; score DEC(x, 30); 4 of "
       "5 months; without condition (iii); traded only in firms with a plan runner on the "
       "roster passing (ii) checked in the last 30 sessions (stops against runners who kept "
       "selling)", horizon="1-3m", gated=True)  # fmt: skip
def in32_vsrun_noiii_h30(p, c):
    ev = _sel32(_ev32(p, c).with_columns(pl.lit(True).alias("stop")), iii="any")
    live = _live_owners(p, ev.select("r", "c", "owner_cik"), 30) > 0
    return ops.gate(_ps32(p, c, h=30, iii="any"), live)


# =========================================================================== IN35 no_sell_into_strength
# IN35 ``no_sell_into_strength``: in a firm whose insiders reliably sell into strength, a strong
# run-up followed by an open trading window with no sales means they expect more.
# - Sale lines: every code S non-derivative disposal of an officer or director who is a person,
#   except VLINK sales (IN25's ``_sell_nv25``: 10b5-1 plan and exercise-linked sales included).
# - (i) habitual: at least 3 distinct owners with such a sale known in each of the windows
#   (t - 252, t], (t - 504, t - 252] and (t - 756, t - 504] (IN5's ``_live_owners``).
# - (ii) strength: Z(t - 63, t - 1) >= 1.5 (catalogue I2; IN10's ``_zpanel``).
# - (iii) opportunity: the issuer's WINSTART (catalogue I11) fell 10 to 40 sessions before t.
#   I11 is built at the first session of each calendar quarter, from the trade dates of the
#   non-PLAN P and S lines of officers and directors (people) whose earliest line was known
#   before that session, over the 12 previous quarters (at least 20 distinct trade days):
#   q_day = the session number within the quarter (capped at 63); dens(q) = the share of
#   trade days with q_day within +-3 of q (circular); OPEN = dens > 1.5 x 7/63; WINSTART = the
#   first q_day of the longest (circular) run of OPEN days (no window if every day is open).
#   The quarter's WINSTART session is its WINSTART-th session (its last if it has fewer); t is
#   measured from the latest WINSTART session on or before t (this quarter's, else the last).
#   Fallback (``__fb``): (ii) has held on each of the last 31 sessions (30 have passed).
# - (iv) silence: no such sale known in the last 40 sessions (K in (t - 40, t]).
# - Score +1 while (i)-(iv) hold, for at most 40 sessions of a run; 0 for other names; NaN on
#   sessions with fewer than 20 live universe names (catalogue I7).
# Report: docs/alpha_research/reports/insider_trades/IN35.md.
# Timing: filings count from K (public by 15:30); silence is judged only on filings known by t
# (a late Form 4 filed after t breaks silence from its own K on, never before); the window uses
# trade days whose lines were known before the quarter's first session; Z reads ar through
# t - 1. Look-back: (i) reaches 756 sessions; I11 12 quarters before the quarter of WINSTART,
# at most about 900 sessions before t; Z 63 + 63 sessions; holds add at most 59 (< 1,008).

HAB35 = 3  # (i): distinct selling owners needed in each of the 3 previous years
YEAR35 = 252  # sessions in a year
STR35 = 1.5  # (ii): Z(t - 63, t - 1) >= 1.5
LO35, HI35 = 10, 40  # (iii): WINSTART 10 to 40 sessions before t
FB35 = 30  # fallback (iii): (ii) has held for at least 30 sessions
SIL35 = 40  # (iv): no sale known in the last 40 sessions
CAP35 = 40  # +1 for at most 40 sessions of a run
QD35 = 63  # I11: q_day bins
WQ35 = 12  # I11: trade days of the 12 previous quarters
WMIN35 = 20  # I11: at least 20 distinct trade days
HI252_35 = float(np.log(0.97))  # variant (a): logp within 3% of its 252-session high


@lru_cache(maxsize=1)
def _wlines35() -> pl.DataFrame:
    """I11's trade lines: the non-PLAN P (IN1's ``_buy_lines``) and S (``_slines32``) lines of
    officers and directors who are people: (``security_id``, ``known``, ``trans_date``)."""
    k = ["security_id", "known", "trans_date"]
    b = _buy_lines().select(k)
    s = _slines32().filter(~pl.col("plan")).select(k)
    return pl.concat([b, s]).unique().sort(k)


def _dsw35(p, c: Ctx) -> np.ndarray:
    """(T, N) float32: sessions since the latest WINSTART session on or before t (catalogue
    I11, built at each quarter's first session; see the section comment); NaN without one."""

    def build():
        d = p.dates.astype("datetime64[D]")
        qi = _per32(d, "q")
        rows = np.arange(p.T)
        first = np.r_[True, qi[1:] != qi[:-1]]
        f_rows = np.flatnonzero(first)
        jrow = np.cumsum(first) - 1  # panel quarter of each row
        qd = rows - f_rows[jrow]  # q_day - 1
        e_rows = np.r_[f_rows[1:], p.T] - 1
        w = _wlines35()
        col, rk, rtd = _cols_rows(p, w)
        ok = (col >= 0) & (rtd >= 0) & (rk < p.T)
        g = (
            pl.DataFrame({"c": col[ok], "td": rtd[ok], "k": rk[ok]})
            .group_by("c", "td")
            .agg(pl.col("k").min())
            .sort("c", "td")
        )
        cc, td, kk = g["c"].to_numpy(), g["td"].to_numpy(), g["k"].to_numpy()
        tj, tb = jrow[td], np.minimum(qd[td], QD35 - 1)
        wsr = np.full((len(f_rows), p.N), -1, dtype=np.int32)
        for j, f0 in enumerate(f_rows):
            m = (kk < f0) & (tj >= j - WQ35) & (tj < j)
            if not m.any():
                continue
            h = np.zeros((p.N, QD35))
            np.add.at(h, (cc[m], tb[m]), 1.0)
            n = h.sum(axis=1)
            dens = sum(np.roll(h, -o, axis=1) for o in range(-3, 4))
            op = (dens > 1.5 * 7.0 / QD35 * n[:, None]) & (n >= WMIN35)[:, None]
            dbl = np.concatenate([op, op], axis=1)
            run = np.zeros(p.N, dtype=np.int64)
            best = np.zeros(p.N, dtype=np.int64)
            end = np.zeros(p.N, dtype=np.int64)
            for q in range(2 * QD35):
                run = (run + 1) * dbl[:, q]
                b = run > best
                best = np.where(b, run, best)
                end = np.where(b, q, end)
            valid = (best > 0) & (best < QD35)
            start = (end - best + 1) % QD35
            wsr[j] = np.where(valid, np.minimum(f0 + start, e_rows[j]), -1)
        cur = wsr[jrow]
        prv = wsr[np.maximum(jrow - 1, 0)]
        prv[jrow == 0] = -1
        use = np.where((cur >= 0) & (cur <= rows[:, None]), cur, prv)
        return np.where(use >= 0, rows[:, None] - use, np.nan).astype(np.float32)

    return c.get("r2in35_dsw", build)


def _sales35(p, c: Ctx) -> pl.DataFrame:
    """``_sell_nv25``'s sale lines on the panel: (``r`` = row of K, ``c``, ``owner_cik``,
    ``plan``: 10b5-1 flag), one row per distinct tuple."""

    def build():
        pk = _sell_plan27().with_columns(pl.lit(True).alias("plan"))
        lines = (
            _sell_nv25()
            .join(pk, on=_SKEY27, how="left")
            .with_columns(pl.col("plan").fill_null(False))
        )
        col, rk, _ = _cols_rows(p, lines)
        ok = (col >= 0) & (rk < p.T)
        return (
            lines.select("owner_cik", "plan")
            .with_columns(pl.Series("c", col), pl.Series("r", rk))
            .filter(pl.Series(ok))
            .unique()
            .sort("r", "c", "owner_cik", "plan")
        )

    return c.get("r2in35_sales", build)


def _scnt35(p, c: Ctx, src: str = "all") -> np.ndarray:
    """(T + 1, N) int32: row t + 1 holds the number of sale lines (``_sales35``; ``src`` "np":
    without a 10b5-1 flag) known by row t."""

    def build():
        s = _sales35(p, c)
        if src == "np":
            s = s.filter(~pl.col("plan"))
        f = np.zeros((p.T + 1, p.N), dtype=np.int32)
        np.add.at(f, (s["r"].to_numpy() + 1, s["c"].to_numpy()), 1)
        return np.cumsum(f, axis=0, dtype=np.int32)

    return c.get(f"r2in35_scnt_{src}", build)


def _quiet35(p, c: Ctx, src: str = "all", w: int = SIL35) -> np.ndarray:
    """(T, N) bool: no sale line (``_scnt35``) known in rows t - w + 1 .. t."""
    sc = _scnt35(p, c, src)
    idx = np.arange(1, p.T + 1)
    return (sc[1:] - sc[np.maximum(idx - w, 0)]) == 0


def _qwin35(p, c: Ctx) -> np.ndarray:
    """(T, N) bool: no sale line (``_scnt35``) known since the latest WINSTART session
    (``_dsw35``: rows t - dsw .. t); False without a window."""
    d = _dsw35(p, c)
    sc = _scnt35(p, c)
    rows = np.arange(p.T)
    lo = np.clip(rows[:, None] - np.nan_to_num(d, nan=0.0).astype(np.int64), 0, None)
    q = (sc[1:] - np.take_along_axis(sc, lo, axis=0)) == 0
    return q & np.isfinite(d)


def _hab35(p, c: Ctx, k: int = HAB35) -> np.ndarray:
    """(T, N) bool (i): at least ``k`` distinct sellers (``_sales35``) known in each of the
    windows (t - 252, t], (t - 504, t - 252] and (t - 756, t - 504]."""

    def build():
        lo = _live_owners(p, _sales35(p, c).select("r", "c", "owner_cik"), YEAR35) >= k
        h = lo.copy()
        for lag in (YEAR35, 2 * YEAR35):
            d = np.zeros_like(lo)
            d[lag:] = lo[:-lag]
            h &= d
        return h

    return c.get(f"r2in35_hab{k}", build)


def _strong35(p, c: Ctx, thr: float = STR35, strength: str = "z") -> np.ndarray:
    """(T, N) bool (ii): Z(t - 63, t - 1) >= ``thr`` (``strength`` "z"), or logp(t - 1) within
    3% of its high over t - 252 .. t - 1 ("hi")."""
    with np.errstate(invalid="ignore"):
        if strength == "z":
            return _zpanel(c, 63) >= np.float32(thr)
        lp = ops.delay(np.asarray(p.logp, dtype=np.float64), 1)
        return lp >= ops.ts_max(lp, YEAR35) + HI252_35


def _state35(p, c: Ctx, thr: float = STR35, win: str = "i11", sil: str = "all",
             hab: int = HAB35, strength: str = "z") -> np.ndarray:  # fmt: skip
    """(T, N) bool: universe names where (i)-(iv) hold at t. ``win`` (iii): "i11" (WINSTART 10
    to 40 sessions before t), "fb" (the fallback: (ii) held on each of the last 31 sessions),
    "none"; ``sil`` (iv): "all" (no sale known in the last 40 sessions), "np" (no sale without
    a 10b5-1 flag), "rel" (NS <= 0.25 SEAS(NS), IN25's EV_SELL count over 63 sessions), "none"
    (dropped), "sell" (fails: a sale known in the last 40 sessions), "qw" (no sale known since
    the latest WINSTART session, ``_qwin35``)."""
    st = np.asarray(c.univ, dtype=bool) & _hab35(p, c, hab)  # a new array (cached ones untouched)
    s2 = _strong35(p, c, thr, strength)
    st &= s2
    if win == "i11":
        d = _dsw35(p, c)
        with np.errstate(invalid="ignore"):
            st &= (d >= LO35) & (d <= HI35)
    elif win == "fb":
        cs = np.cumsum(s2, axis=0, dtype=np.int32)
        run = cs.copy()
        run[FB35 + 1 :] -= cs[: -(FB35 + 1)]
        st &= run >= FB35 + 1
    if sil in ("all", "np"):
        st &= _quiet35(p, c, sil)
    elif sil == "qw":
        st &= _qwin35(p, c)
    elif sil == "sell":
        st &= ~_quiet35(p, c)
    elif sil == "rel":
        ns = _ns25(p, c)
        b = _seas25(p, c, ns, W25)
        with np.errstate(invalid="ignore"):
            st &= (ns <= np.float32(0.25) * b) & (b > 0)
    return st


def _cap35(st: np.ndarray, cap: int = CAP35) -> np.ndarray:
    """``st`` on the first ``cap`` sessions of each run only."""
    out = np.zeros_like(st)
    rl = np.zeros(st.shape[1], dtype=np.int32)
    for t in range(st.shape[0]):
        rl = np.where(st[t], np.minimum(rl + 1, cap + 1), 0)
        out[t] = st[t] & (rl <= cap)
    return out


def _hold35(p, c: Ctx, st: np.ndarray, h: int, src: str = "all") -> np.ndarray:
    """Event form: held from the first session of a run of ``st`` (onset) for ``h`` sessions,
    ending at the first sale line (``_scnt35``) known after the onset."""
    rows = np.arange(p.T, dtype=np.int32)[:, None]
    prev = np.zeros_like(st)
    prev[1:] = st[:-1]
    lo = np.maximum.accumulate(np.where(st & ~prev, rows, -1), axis=0)
    sc = _scnt35(p, c, src)
    ls = np.maximum.accumulate(np.where(sc[1:] > sc[:-1], rows, -1), axis=0)
    return (lo >= 0) & (rows - lo < h) & (ls < lo)


def _out35(c: Ctx, on: np.ndarray, x=None) -> np.ndarray:
    """float32 score: 1 (or ``x``) where ``on``, else 0; NaN on sessions with fewer than 20
    live universe names."""
    out = (on if x is None else np.where(on, x, 0.0)).astype(np.float32)
    out[(on & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


def _sc35(p, c: Ctx, hold: int = 0, cap: int = CAP35, **kw) -> np.ndarray:
    """+1 while ``_state35`` holds (at most ``cap`` sessions of a run), or with ``hold`` the
    event form (``_hold35``)."""
    st = _state35(p, c, **kw)
    if hold:
        on = _hold35(p, c, st, hold, "np" if kw.get("sil") == "np" else "all")
    else:
        on = _cap35(st, cap)
    return _out35(c, on)


_N35 = "r2_in35_no_sell_into_strength"
_DESC35 = (
    "IN35: the price is up, the window is open, and the usual sellers are absent. (i) at "
    "least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) "
    "known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative "
    "log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: "
    "the densest run of its insiders' non-plan trade days by session of the quarter, over 12 "
    "previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last "
    "40 sessions"
)
_CAT35 = "; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere"


@alpha(_N35, FAMILY, "IN35", _DESC35 + _CAT35, horizon="1-3m")
def in35_main(p, c):
    return _sc35(p, c)


@alpha(f"{_N35}__fb", FAMILY, "IN35", _DESC35.replace("(iii) the firm's", "(iii) [replaced by "
       "the catalogue's fallback: (ii) has held for at least 30 sessions] the firm's") + _CAT35,
       horizon="1-3m")  # fmt: skip
def in35_fb(p, c):
    return _sc35(p, c, win="fb")


@alpha(f"{_N35}__z1", FAMILY, "IN35", _DESC35.replace(">= 1.5", ">= 1") + _CAT35
       + " (variant a: strength 1)", horizon="1-3m")  # fmt: skip
def in35_z1(p, c):
    return _sc35(p, c, thr=1.0)


@alpha(f"{_N35}__z0p5", FAMILY, "IN35", _DESC35.replace(">= 1.5", ">= 0.5") + _CAT35
       + " (strength 0.5: the catalogue's 2 leaves no session with 20 live names)",
       horizon="1-3m")  # fmt: skip
def in35_z0p5(p, c):
    return _sc35(p, c, thr=0.5)


@alpha(f"{_N35}__hi", FAMILY, "IN35", _DESC35 + _CAT35 + "; (ii) replaced by: the log total "
       "return index at t - 1 within 3% of its high over the 252 sessions before t (variant a)",
       horizon="1-3m")  # fmt: skip
def in35_hi(p, c):
    return _sc35(p, c, strength="hi")


@alpha(f"{_N35}__rel", FAMILY, "IN35", _DESC35 + _CAT35 + "; (iv) replaced by relative silence: "
       "NS <= 0.25 SEAS(NS), NS = distinct discretionary sellers (IN25's EV_SELL) known in the "
       "last 63 sessions, SEAS its mean over the windows a year, two and three years back "
       "(variant b)", horizon="1-3m")  # fmt: skip
def in35_rel(p, c):
    return _sc35(p, c, sil="rel")


@alpha(f"{_N35}__np", FAMILY, "IN35", _DESC35 + _CAT35 + "; (iv) on sales without a 10b5-1 flag "
       "only (plan sales do not break the silence; variant c)", horizon="1-3m")  # fmt: skip
def in35_np(p, c):
    return _sc35(p, c, sil="np")


@alpha(f"{_N35}__nowin", FAMILY, "IN35", _DESC35.replace("(iii) the firm's", "(iii) [dropped] "
       "the firm's") + _CAT35 + " (does the window matter?)", horizon="1-3m")  # fmt: skip
def in35_nowin(p, c):
    return _sc35(p, c, win="none")


_EV35 = ("; event form: +1 from the first session all hold for H sessions, ending at the first "
         "sale known after it; 0 elsewhere")  # fmt: skip


@alpha(f"{_N35}__h20", FAMILY, "IN35", _DESC35 + _EV35 + "; H = 20 (variant d)",
       horizon="1-3m")  # fmt: skip
def in35_h20(p, c):
    return _sc35(p, c, hold=20)


@alpha(f"{_N35}__h40", FAMILY, "IN35", _DESC35 + _EV35 + "; H = 40 (variant d)",
       horizon="1-3m")  # fmt: skip
def in35_h40(p, c):
    return _sc35(p, c, hold=40)


@alpha(f"{_N35}__h60", FAMILY, "IN35", _DESC35 + _EV35 + "; H = 60 (variant d)",
       horizon="1-3m")  # fmt: skip
def in35_h60(p, c):
    return _sc35(p, c, hold=60)


# controls and the doubt test: names meeting (i)-(iii) whatever their selling, those meeting
# (i)-(iii) that did sell (momentum-matched contrast), the silent against the selling among
# them, and plain 63-session momentum
@alpha(f"{_N35}__ctrl_all", FAMILY, "IN35", _DESC35.replace("; (iv) no such sale known in the "
       "last 40 sessions", "") + "; control: (i)-(iii) whatever the selling; score +1 while "
       "they hold, for at most 40 sessions of a run, 0 elsewhere", horizon="1-3m")  # fmt: skip
def in35_ctrl_all(p, c):
    return _sc35(p, c, sil="none")


@alpha(f"{_N35}__ctrl_sell", FAMILY, "IN35", _DESC35.replace("(iv) no such sale", "(iv) "
       "failed: such a sale") + "; control: the momentum-matched names whose insiders did sell; "
       "score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere",
       horizon="1-3m")  # fmt: skip
def in35_ctrl_sell(p, c):
    return _sc35(p, c, sil="sell")


@alpha(f"{_N35}__vs", FAMILY, "IN35", _DESC35.replace("; (iv) no such sale known in the last 40 "
       "sessions", "") + "; doubt test: traded only among names meeting (i)-(iii) (at most 40 "
       "sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is",
       horizon="1-3m", gated=True)  # fmt: skip
def in35_vs(p, c):
    base = _cap35(_state35(p, c, sil="none"))
    x = np.where(_quiet35(p, c), np.float32(1.0), np.float32(-1.0))
    g = ops.gate(x, base)
    g[(base & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return g


@alpha(f"{_N35}__ctrl_mom63", FAMILY, "IN35", "IN35 control: plain 63-session momentum, the log "
       "total return from t - 64 to t - 1, every name", horizon="1-3m")  # fmt: skip
def in35_ctrl_mom63(p, c):
    lp = np.asarray(p.logp, dtype=np.float64)
    out = np.full(lp.shape, np.nan, dtype=np.float32)
    out[64:] = (lp[63:-1] - lp[:-64]).astype(np.float32)
    return out


# Batch 1, after counting live names (no returns seen): the catalogue form has a median of 1-6
# live names a session on ex (2,434 of 2,519 sessions below 20, so no position), so readings
# that keep the idea with a usable book: silence since the window opened (``qw``) in place of
# the last 40 sessions, a lower strength bar, the event form at strength 1, two habitual
# sellers, strength graded among the silent, and the silent-vs-selling contrast at strength 1.
_QW35 = ("; (iv) replaced by: no such sale known since the window opened (the WINSTART "
         "session)")  # fmt: skip


@alpha(f"{_N35}__qw", FAMILY, "IN35", _DESC35 + _CAT35 + _QW35, horizon="1-3m")
def in35_qw(p, c):
    return _sc35(p, c, sil="qw")


@alpha(f"{_N35}__z1_qw", FAMILY, "IN35", _DESC35.replace(">= 1.5", ">= 1") + _CAT35 + _QW35,
       horizon="1-3m")  # fmt: skip
def in35_z1_qw(p, c):
    return _sc35(p, c, thr=1.0, sil="qw")


@alpha(f"{_N35}__z1_h60", FAMILY, "IN35", _DESC35.replace(">= 1.5", ">= 1") + _EV35 + "; H = 60",
       horizon="1-3m")  # fmt: skip
def in35_z1_h60(p, c):
    return _sc35(p, c, thr=1.0, hold=60)


@alpha(f"{_N35}__hab2_z1", FAMILY, "IN35", _DESC35.replace("least 3 distinct", "least 2 "
       "distinct").replace(">= 1.5", ">= 1") + _CAT35, horizon="1-3m")  # fmt: skip
def in35_hab2_z1(p, c):
    return _sc35(p, c, thr=1.0, hab=2)


@alpha(f"{_N35}__zg_qw", FAMILY, "IN35", _DESC35.replace(">= 1.5", "> 0") + _QW35 + "; score "
       "min(Z, 4) while all hold, for at most 40 sessions of a run, 0 elsewhere; z transform "
       "(strength sizes the bet)", horizon="1-3m", transform="z")  # fmt: skip
def in35_zg_qw(p, c):
    on = _cap35(_state35(p, c, thr=0.0, sil="qw") & (_zpanel(c, 63) > 0))
    return _out35(c, on, np.minimum(_zpanel(c, 63), np.float32(4.0)))


@alpha(f"{_N35}__vs_z1", FAMILY, "IN35", _DESC35.replace(">= 1.5", ">= 1").replace(
       "; (iv) no such sale known in the last 40 sessions", "") + "; doubt test: traded only "
       "among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is "
       "known in the last 40 sessions, -1 if one is", horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_z1(p, c):
    base = _cap35(_state35(p, c, thr=1.0, sil="none"))
    x = np.where(_quiet35(p, c), np.float32(1.0), np.float32(-1.0))
    g = ops.gate(x, base)
    g[(base & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return g


# Round 2 (after batch 1 and the event study, diag1): every thesis-sign state is flat or
# negative at h0, but the silent-vs-selling contrast among names meeting (i)-(iii) makes 0.59
# at strength 1.5 and -0.03 at strength 1. Is the contrast a plateau? The same contrast with a
# lower bar, without the window, with silence measured since the window opened, on non-plan
# sales only, and with strength as a 252-session high.
def _vs35(p, c: Ctx, thr: float = STR35, win: str = "i11", sil: str = "all",
          strength: str = "z") -> np.ndarray:  # fmt: skip
    """Gated contrast among names meeting (i)-(iii) (at most 40 sessions of a run): +1 where
    the silence test ``sil`` ("all" / "np": ``_quiet35``; "qw": ``_qwin35``) holds, -1 where
    it fails; NaN outside and on sessions with fewer than 20 such names."""
    base = _cap35(_state35(p, c, thr=thr, win=win, sil="none", strength=strength))
    q = _qwin35(p, c) if sil == "qw" else _quiet35(p, c, sil)
    g = ops.gate(np.where(q, np.float32(1.0), np.float32(-1.0)), base)
    g[(base & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return g


_VS35 = ("; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no "
         "such sale is known in the last 40 sessions, -1 if one is")  # fmt: skip
_DESC35_3 = _DESC35.replace("; (iv) no such sale known in the last 40 sessions", "")


@alpha(f"{_N35}__vs_z0p5", FAMILY, "IN35", _DESC35_3.replace(">= 1.5", ">= 0.5") + _VS35,
       horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_z0p5(p, c):
    return _vs35(p, c, thr=0.5)


@alpha(f"{_N35}__vs_nowin", FAMILY, "IN35", _DESC35_3.replace("(iii) the firm's", "(iii) "
       "[dropped] the firm's") + _VS35, horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_nowin(p, c):
    return _vs35(p, c, win="none")


@alpha(f"{_N35}__vs_qw", FAMILY, "IN35", _DESC35_3 + _VS35.replace("in the last 40 sessions",
       "since the window opened (the WINSTART session)"), horizon="1-3m",
       gated=True)  # fmt: skip
def in35_vs_qw(p, c):
    return _vs35(p, c, sil="qw")


@alpha(f"{_N35}__vs_np", FAMILY, "IN35", _DESC35_3 + _VS35.replace("no such sale", "no such "
       "sale without a 10b5-1 flag"), horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_np(p, c):
    return _vs35(p, c, sil="np")


@alpha(f"{_N35}__vs_hi", FAMILY, "IN35", _DESC35_3 + _VS35 + "; (ii) replaced by: the log total "
       "return index at t - 1 within 3% of its high over the 252 sessions before t",
       horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_hi(p, c):
    return _vs35(p, c, strength="hi")


# Round 3: the contrast pays at strength 1.5 (0.59; silence since the window 0.55) but not at
# 1 or 0.5, nor without the window. A plateau check on the strength bar around 1.5.
@alpha(f"{_N35}__vs_z1p25", FAMILY, "IN35", _DESC35_3.replace(">= 1.5", ">= 1.25") + _VS35,
       horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_z1p25(p, c):
    return _vs35(p, c, thr=1.25)


@alpha(f"{_N35}__vs_z1p75", FAMILY, "IN35", _DESC35_3.replace(">= 1.5", ">= 1.75") + _VS35,
       horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_z1p75(p, c):
    return _vs35(p, c, thr=1.75)


@alpha(f"{_N35}__vs_qw_z1p25", FAMILY, "IN35", _DESC35_3.replace(">= 1.5", ">= 1.25")
       + _VS35.replace("in the last 40 sessions", "since the window opened (the WINSTART "
       "session)"), horizon="1-3m", gated=True)  # fmt: skip
def in35_vs_qw_z1p25(p, c):
    return _vs35(p, c, thr=1.25, sil="qw")


# =========================================================================== IN50 vest_retention
# IN50 ``vest_retention``: each vesting date puts freely saleable shares in an insider's hands;
# keeping more of them than the insider usually does is a decision to hold at this price.
# - Lines: non-derivative lines of officers and directors who are people (catalogue I1, I4):
#   F (disposed: shares withheld for tax), M or A (acquired) and S (disposed), each counting from
#   its K; ``top`` from the filing's title (IN1's rule).
# - Vest event (catalogue I9): owner x security x trade date d with F lines. fshares = F shares;
#   vested = the owner's M / A acquisition shares dated d or d - 1 if at least fshares and the
#   implied withholding fshares / vested is at least 20% (an A line on d is often a new grant:
#   a third of the A-matched events imply less than 20% withheld), else fshares / 0.4;
#   net = vested - fshares; val = net x close(d) as traded; events with val >= $25,000.
# - Usable row U = 3 sessions after the last session on or before d + W calendar days (a sale
#   on that session is due 2 business days later and known after 15:30 at worst the day
#   after), or the K of the event's first F line if later (events whose vest filing comes more
#   than 42 sessions after the window's last session are dropped). Every input counts only if its K
#   <= U: F and M / A lines, and the S lines. kept = 1 - (S shares with trade dates d .. d + W,
#   split-adjusted to d, K <= U) / net, clipped to [0, 1]; frozen at U (a sale filed after U
#   never changes it).
# - base = the owner's mean kept over previous vests (d' in [d - 1,095 days, d), U' <= U), at
#   least 3; dev = kept - base.
# - Score: the val-weighted mean of dev over events with U in (t - H, t] (carried H = 126
#   sessions after the last event); NaN for names without one, and on sessions with fewer than
#   20 live universe names.
# Report: docs/alpha_research/reports/insider_trades/IN50.md.
# Timing: every line counts from its K (public by 15:30); close(d) is read at U > d.
# Look-back: events usable in the last 125 sessions; an event reads lines from d - 1 (about 25
# sessions before U, at most about 42 + 42 with W = 60 and a late vest filing) and base reads
# vests from d - 1,095 days (about 755 sessions): at most about 965 sessions (< 1,008).

W50 = 30  # calendar days after the vest in which the owner's sales count
LAG50 = 3  # sessions from the window's last session to U
MINV50 = 25_000.0  # net x close(d) >= $25,000
BASE_DAYS50 = 1095  # base: previous vests within 3 years
BASE_N50 = 3  # ... at least this many
H50 = 126  # sessions a vest event is carried
WH50 = 0.4  # assumed withholding rate without usable acquisition lines
WMIN50 = 0.2  # acquisition lines implying less withholding than this are not the vest
STALE50 = 42  # sessions: a vest filed later than this after the window's last session is dropped


@lru_cache(maxsize=1)
def _vlines50() -> pl.DataFrame:
    """Non-derivative F (``kind`` "F", disposed), M / A ("V", acquired) and S ("S", disposed)
    lines of officers and directors who are people (catalogue I1 filters via
    ``_sale_base25``): ``security_id``, ``owner_cik``, ``known``, ``trans_date``, ``kind``,
    ``shares``, ``plan`` (10b5-1 flag) and ``top`` (CEO, CFO, COO, president or chair on the
    filing)."""
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(_ENTITY)
    officer = pl.col("is_officer").fill_null(False)
    inside = person & (officer | pl.col("is_director").fill_null(False))
    title = (
        pl.when(
            pl.col("officer_title").is_null()
            | pl.col("officer_title").str.to_lowercase().str.contains("see remarks")
        )
        .then(pl.col("other_text"))
        .otherwise(pl.col("officer_title"))
        .fill_null("")
        .str.to_lowercase()
        .str.replace_all(_VP, " ")
    )
    code, ad = pl.col("code"), pl.col("acq_disp")
    kind = (
        pl.when((code == "F") & (ad == "D")).then(pl.lit("F"))
        .when(code.is_in(["M", "A"]) & (ad == "A")).then(pl.lit("V"))
        .when((code == "S") & (ad == "D")).then(pl.lit("S"))
    )  # fmt: skip
    plan = pl.col("plan_fn").fill_null(False) | pl.col("aff10b5one").fill_null(False)
    t = (
        _sale_base25()
        .filter(~pl.col("derivative"), pl.col("shares") > 0, inside)
        .select(
            "issuer_cik",
            "owner_cik",
            "known",
            "trans_date",
            kind.alias("kind"),
            "shares",
            plan.alias("plan"),
            (officer & title.str.contains(_TOP)).alias("top"),
        )  # fmt: skip
        .filter(pl.col("kind").is_not_null())
        .collect()
    )
    from veyra.research.alphas.dx import _ev_common as E

    k = ["security_id", "owner_cik", "known", "trans_date", "kind", "shares", "plan", "top"]
    return E.with_security(t, "issuer_cik").select(k).sort(k)


def _vest50(p, c: Ctx, w: int = W50, src: str = "all", wh: str = "guard") -> pl.DataFrame:
    """Cached ``_vest_build50``."""
    return c.get(f"r2in50_vest_{w}_{src}_{wh}", lambda: _vest_build50(p, c, w, src, wh))


def _vest_build50(p, c: Ctx, w: int, src: str, wh: str) -> pl.DataFrame:
    """Vest events: one row per (column ``c``, ``owner_cik``, trade date ``d``) with ``val`` >=
    $25,000 and U on the panel: ``u`` (usable row), ``net``, ``val``, ``kept``, ``top``,
    ``late`` (S shares in the window filed after U; diagnostic only), ``base`` and ``nb`` (the
    number of previous vests in it; null base where fewer than 3). ``src`` "np": non-PLAN S
    lines only in the numerator; ``wh`` "cat": the catalogue's rule without the 20% check,
    "fixed": vested = fshares / 0.4 always."""
    L = _vlines50()
    col, rk, rtd = _cols_rows(p, L)
    ok = (col >= 0) & (rk < p.T) & (rtd >= 0)
    oc = ["c", "owner_cik"]
    key = oc + ["trans_date"]
    L = (
        L.select("owner_cik", "trans_date", "kind", "shares", "plan", "top")
        .with_columns(pl.Series("c", col), pl.Series("k", rk), pl.Series("td", rtd))
        .filter(pl.Series(ok))
    )
    dates = p.dates.astype("datetime64[D]")
    F = L.filter(pl.col("kind") == "F")
    ev = F.group_by(key).agg(pl.col("k").min().alias("k0"), pl.col("td").first())
    d = ev["trans_date"].to_numpy().astype("datetime64[D]")
    rs = np.searchsorted(dates, d + np.timedelta64(w, "D"), "right") - 1
    u = np.maximum(rs + LAG50, ev["k0"].to_numpy())
    ev = ev.with_columns(pl.Series("u", u.astype(np.int64)), pl.Series("rs", rs.astype(np.int64)))
    ev = ev.filter((pl.col("u") < p.T) & (pl.col("u") - pl.col("rs") <= STALE50))
    eu = ev.select(key + ["u"])
    fs = (
        F.join(eu, on=key)
        .filter(pl.col("k") <= pl.col("u"))
        .group_by(key)
        .agg(pl.col("shares").sum().alias("fs"), pl.col("top").any())
    )
    V = L.filter(pl.col("kind") == "V").select(oc + ["trans_date", "shares", "k"])
    V = pl.concat([V, V.with_columns(pl.col("trans_date") + pl.duration(days=1))])
    vs = (
        V.join(eu, on=key)
        .filter(pl.col("k") <= pl.col("u"))
        .group_by(key)
        .agg(pl.col("shares").sum().alias("vs"))
    )
    ev = ev.join(fs, on=key).join(vs, on=key, how="left")
    vsc = pl.col("vs").fill_null(0.0)
    use = vsc >= pl.col("fs")
    if wh == "guard":
        use = use & (pl.col("fs") >= WMIN50 * vsc)
    if wh == "fixed":
        use = pl.lit(False)
    vested = pl.when(use).then(vsc).otherwise(pl.col("fs") / WH50)
    ev = ev.with_columns((vested - pl.col("fs")).alias("net")).filter(pl.col("net") > 0)
    r, cc = ev["td"].to_numpy(), ev["c"].to_numpy()
    px = np.asarray(p.close[r, cc], dtype=np.float64)
    ev = ev.with_columns(pl.Series("val", ev["net"].to_numpy() * px)).filter(
        pl.col("val").is_finite() & (pl.col("val") >= MINV50)
    )
    # S shares in the window, split-adjusted: cumulative sums per owner on the panel's first
    # share basis, differenced at d + w and d - 1, minus the lines filed after U
    sc = _scum27(p, c)
    S = L.filter(pl.col("kind") == "S")
    if src == "np":
        S = S.filter(~pl.col("plan"))
    S = S.with_columns(
        pl.Series("sa", S["shares"].to_numpy() / sc[S["td"].to_numpy(), S["c"].to_numpy()])
    )
    Sd = (
        S.group_by(key)
        .agg(pl.col("sa").sum())
        .sort(key)
        .with_columns(pl.col("sa").cum_sum().over(oc).alias("cs"))
        .select(oc + [pl.col("trans_date").alias("sd"), "cs"])
        .sort("sd")
    )
    ev = ev.with_columns(
        (pl.col("trans_date") + pl.duration(days=w)).alias("hi"),
        (pl.col("trans_date") - pl.duration(days=1)).alias("lo"),
    )
    for b in ("hi", "lo"):
        ev = ev.sort(b).join_asof(Sd, left_on=b, right_on="sd", by=oc, strategy="backward",
                                  check_sortedness=False)  # fmt: skip
        ev = ev.rename({"cs": f"cs_{b}"}).drop("sd")
    lt = S.filter(pl.col("k") > pl.col("td") + LAG50).select(
        oc + [pl.col("trans_date").alias("sd"), "k", "sa"]
    )
    late = (
        ev.select(key + ["u", "hi"])
        .join(lt, on=oc)
        .filter(
            (pl.col("sd") >= pl.col("trans_date"))
            & (pl.col("sd") <= pl.col("hi"))
            & (pl.col("k") > pl.col("u"))
        )  # fmt: skip
        .group_by(key)
        .agg(pl.col("sa").sum().alias("late"))
    )
    ev = ev.join(late, on=key, how="left").with_columns(pl.col("late").fill_null(0.0))
    f0 = sc[ev["td"].to_numpy(), ev["c"].to_numpy()]
    win = (ev["cs_hi"].fill_null(0.0) - ev["cs_lo"].fill_null(0.0)).to_numpy()
    sold = (win - ev["late"].to_numpy()) * f0
    kept = np.clip(1.0 - sold / ev["net"].to_numpy(), 0.0, 1.0)
    ev = ev.with_columns(pl.Series("kept", kept), pl.Series("late", ev["late"].to_numpy() * f0))
    ev = ev.select(key + ["td", "rs", "u", "net", "val", "kept", "late", "top"])
    # base: previous vests within 3 years, by cumulative sums per owner (all previous vests
    # with d' < d have U' <= U unless their F filing was late: those are corrected below)
    ev = ev.sort(key).with_columns(
        pl.col("kept").cum_sum().over(oc).alias("ck"), pl.int_range(1, pl.len() + 1)
        .over(oc).alias("cn"),
    )  # fmt: skip
    cum = ev.select(oc + [pl.col("trans_date").alias("bd"), "ck", "cn"]).sort("bd")
    for b, lag in (("b1", 1), ("b0", BASE_DAYS50 + 1)):
        ev = ev.with_columns((pl.col("trans_date") - pl.duration(days=lag)).alias(b)).sort(b)
        ev = ev.join_asof(cum, left_on=b, right_on="bd", by=oc, strategy="backward",
                          check_sortedness=False, suffix=f"_{b}")  # fmt: skip
        ev = ev.drop("bd", b)
    lv = ev.filter(pl.col("u") > pl.col("rs") + LAG50).select(
        oc + [pl.col("trans_date").alias("dl"), pl.col("u").alias("ul"), "kept"]
    )
    corr = (
        ev.select(key + ["u"])
        .join(lv.rename({"kept": "kl"}), on=oc)
        .filter(
            (pl.col("dl") < pl.col("trans_date"))
            & (pl.col("dl") >= pl.col("trans_date") - pl.duration(days=BASE_DAYS50))
            & (pl.col("ul") > pl.col("u"))
        )  # fmt: skip
        .group_by(key)
        .agg(pl.col("kl").sum(), pl.len().alias("nl"))
    )
    ev = ev.join(corr, on=key, how="left")
    sk = (pl.col("ck_b1").fill_null(0.0) - pl.col("ck_b0").fill_null(0.0)
          - pl.col("kl").fill_null(0.0))  # fmt: skip
    nb = (pl.col("cn_b1").fill_null(0) - pl.col("cn_b0").fill_null(0)
          - pl.col("nl").fill_null(0))  # fmt: skip
    ev = ev.with_columns(nb.alias("nb"), sk.alias("sk"))
    ev = ev.with_columns(
        pl.when(pl.col("nb") >= BASE_N50).then(pl.col("sk") / pl.col("nb")).alias("base")
    )
    return ev.select(
        key + ["td", "rs", "u", "net", "val", "kept", "late", "top", "base", "nb"]
    ).sort("u", "c", "owner_cik", "trans_date")


def _wmean50(p, c: Ctx, ev: pl.DataFrame, x: np.ndarray, wt: np.ndarray, h: int = H50,
             live: bool = True) -> np.ndarray:  # fmt: skip
    """At row t the ``wt``-weighted mean of ``x`` over the events with U in (t - h, t]; NaN
    where there is none, and (``live``) on sessions with fewer than ``MIN_LIVE`` universe names
    with one. float32."""
    u, cc = ev["u"].to_numpy(), ev["c"].to_numpy()
    ok = np.isfinite(x) & np.isfinite(wt) & (wt > 0)
    u, cc, x, wt = u[ok], cc[ok], x[ok].astype(np.float64), wt[ok].astype(np.float64)
    e = np.minimum(u + h, p.T)
    num = np.zeros((p.T + 1, p.N), dtype=np.float64)
    np.add.at(num, (u, cc), wt * x)
    np.add.at(num, (e, cc), -wt * x)
    den = np.zeros((p.T + 1, p.N), dtype=np.float64)
    np.add.at(den, (u, cc), wt)
    np.add.at(den, (e, cc), -wt)
    cnt = np.zeros((p.T + 1, p.N), dtype=np.int32)
    np.add.at(cnt, (u, cc), 1)
    np.add.at(cnt, (e, cc), -1)
    on = np.cumsum(cnt, axis=0)[:-1] > 0
    del cnt
    num = np.cumsum(num, axis=0)[:-1]
    den = np.cumsum(den, axis=0)[:-1]
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(on, num / den, np.nan).astype(np.float32)
    if live:
        out[(on & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


def _sc50(p, c: Ctx, x: str = "dev", w: int = W50, h: int = H50, src: str = "all",
          wh: str = "guard", who: str = "all", wt: str = "val") -> np.ndarray:  # fmt: skip
    """The issuer score over vest events: ``x`` "dev" (kept - base), "lvl" (kept, every
    event), "lvlb" (kept, events with a base), "base" (base alone: the firm-trait control);
    ``who`` "top": TOP owners' vests only; ``wt`` "val" (net x close(d)) or "eq"."""
    ev = _vest50(p, c, w, src, wh)
    if who == "top":
        ev = ev.filter(pl.col("top"))
    if x != "lvl":
        ev = ev.filter(pl.col("base").is_not_null())
    v = {
        "dev": ev["kept"] - ev["base"], "lvl": ev["kept"], "lvlb": ev["kept"],
        "base": ev["base"],
    }[x].to_numpy().astype(np.float64)  # fmt: skip
    wv = ev["val"].to_numpy() if wt == "val" else np.ones(ev.height)
    return _wmean50(p, c, ev, v, wv, h)


def _yoy50(p, c: Ctx, h: int = 63) -> np.ndarray:
    """Variant (e): the val-weighted mean kept of the vests usable in the last ``h`` sessions
    minus the same 252 sessions earlier (NaN unless both exist)."""
    ev = _vest50(p, c)
    q = _wmean50(p, c, ev, ev["kept"].to_numpy(), ev["val"].to_numpy(), h, live=False)
    out = (q - ops.delay(q, 252)).astype(np.float32)
    out[(np.isfinite(out) & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


_N50 = "r2_in50_vest_retention"
_DESC50 = (
    "IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or "
    "director (person) with non-derivative F (tax withholding) lines on trade date d; vested = "
    "the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying "
    "at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= "
    "$25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + "
    "W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions "
    "after the window's last session (or the vest filing's K if later); base = the owner's "
    "mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - "
    "base"
)
_CAT50 = "; score = the net-value-weighted mean of dev over the vests usable in the last H sessions"


@alpha(_N50, FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 30, H = 126", horizon="1-3m")
def in50_main(p, c):
    return _sc50(p, c)


@alpha(f"{_N50}__lvl", FAMILY, "IN50", _DESC50 + "; score = the net-value-weighted mean of kept "
       "(no baseline) over every vest usable in the last 126 sessions; W = 30 (variant a)",
       horizon="1-3m")  # fmt: skip
def in50_lvl(p, c):
    return _sc50(p, c, x="lvl")


@alpha(f"{_N50}__lvlb", FAMILY, "IN50", _DESC50 + "; doubt test: the net-value-weighted mean of "
       "kept (no baseline) over the main's vests (those with a base) usable in the last 126 "
       "sessions; W = 30", horizon="1-3m")  # fmt: skip
def in50_lvlb(p, c):
    return _sc50(p, c, x="lvlb")


@alpha(f"{_N50}__ctrl_base", FAMILY, "IN50", _DESC50 + "; firm-trait control: the "
       "net-value-weighted mean of base alone (the owners' usual kept) over the main's vests "
       "usable in the last 126 sessions; W = 30", horizon="1-3m")  # fmt: skip
def in50_ctrl_base(p, c):
    return _sc50(p, c, x="base")


@alpha(f"{_N50}__w10", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 10 (variant b), H = "
       "126", horizon="1-3m")  # fmt: skip
def in50_w10(p, c):
    return _sc50(p, c, w=10)


@alpha(f"{_N50}__w60", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 60 (variant b), H = "
       "126", horizon="1-3m")  # fmt: skip
def in50_w60(p, c):
    return _sc50(p, c, w=60)


@alpha(f"{_N50}__top", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried), vests of CEO, CFO, COO, "
       "president or chair only (variant c); W = 30, H = 126", horizon="1-3m")  # fmt: skip
def in50_top(p, c):
    return _sc50(p, c, who="top")


@alpha(f"{_N50}__np", FAMILY, "IN50", _DESC50.replace("any plan status", "without a 10b5-1 flag "
       "(variant d)") + _CAT50 + " (carried); W = 30, H = 126", horizon="1-3m")  # fmt: skip
def in50_np(p, c):
    return _sc50(p, c, src="np")


@alpha(f"{_N50}__yoy", FAMILY, "IN50", _DESC50 + "; variant (e): the net-value-weighted mean kept "
       "of the vests usable in the last 63 sessions minus the same measure 252 sessions earlier "
       "(the firm's change against the same quarter a year before); W = 30", horizon="1-3m")  # fmt: skip
def in50_yoy(p, c):
    return _yoy50(p, c)


@alpha(f"{_N50}__h63", FAMILY, "IN50", _DESC50 + _CAT50 + "; W = 30, H = 63 (shorter hold)",
       horizon="1-3m")  # fmt: skip
def in50_h63(p, c):
    return _sc50(p, c, h=63)


@alpha(f"{_N50}__h21", FAMILY, "IN50", _DESC50 + _CAT50 + "; W = 30, H = 21 (short hold)",
       horizon="1-3m")  # fmt: skip
def in50_h21(p, c):
    return _sc50(p, c, h=21)


@alpha(f"{_N50}__eq", FAMILY, "IN50", _DESC50 + "; score = the equal-weighted mean of dev over the "
       "vests usable in the last 126 sessions (carried); W = 30", horizon="1-3m")  # fmt: skip
def in50_eq(p, c):
    return _sc50(p, c, wt="eq")


@alpha(f"{_N50}__cat", FAMILY, "IN50", _DESC50.replace(" and implying at least 20% withheld", "")
       + _CAT50 + " (carried); W = 30, H = 126; the catalogue's vested rule without the 20% "
       "withholding check", horizon="1-3m")  # fmt: skip
def in50_cat(p, c):
    return _sc50(p, c, wh="cat")


@alpha(f"{_N50}__f40", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 30, H = 126; vested = "
       "F shares / 0.4 always (acquisition lines ignored)", horizon="1-3m")  # fmt: skip
def in50_f40(p, c):
    return _sc50(p, c, wh="fixed")


@alpha(f"{_N50}__z", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 30, H = 126; z-scored",
       horizon="1-3m", transform="z")  # fmt: skip
def in50_z(p, c):
    return _sc50(p, c)


@alpha(f"{_N50}__small", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 30, H = 126; traded "
       "in the less liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="1-3m", gated=True)  # fmt: skip
def in50_small(p, c):
    return ops.gate(_sc50(p, c), _half(c, True))


@alpha(f"{_N50}__large", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 30, H = 126; traded "
       "in the more liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="1-3m", gated=True)  # fmt: skip
def in50_large(p, c):
    return ops.gate(_sc50(p, c), _half(c, False))


@alpha(f"{_N50}__mkt", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried); W = 30, H = 126; "
       "neutralised to market and style instead of industry", horizon="1-3m",
       neutral="market+style")  # fmt: skip
def in50_mkt(p, c):
    return _sc50(p, c)


# IN50 batch 2 (after the first results): the firm-level change form (variant e) generalised,
# and the momentum residual (kept falls after run-ups: Spearman -0.11 with the 126-session
# excess return before the vest).


def _yoy50g(p, c: Ctx, h: int = 63, lags=(252,), need: int = 1, w: int = W50,
            src: str = "all", wt: str = "val") -> np.ndarray:  # fmt: skip
    """The weighted mean kept of the vests usable in the last ``h`` sessions minus its mean at
    the ``lags`` (at least ``need`` of them with a value); NaN otherwise."""
    ev = _vest50(p, c, w, src)
    wv = ev["val"].to_numpy() if wt == "val" else np.ones(ev.height)
    q = _wmean50(p, c, ev, ev["kept"].to_numpy(), wv, h, live=False)
    acc = np.zeros(q.shape, dtype=np.float32)
    n = np.zeros(q.shape, dtype=np.float32)
    for lag in lags:
        x = ops.delay(q, lag)
        ok = np.isfinite(x)
        acc += np.where(ok, x, np.float32(0.0))
        n += ok
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(n >= need, q - acc / n, np.float32(np.nan)).astype(np.float32)
    out[(np.isfinite(out) & c.univ).sum(axis=1) < MIN_LIVE] = np.nan
    return out


_YOY50 = (
    "; variant (e): the net-value-weighted mean kept of the vests usable in the last H "
    "sessions minus the same measure"
)


@alpha(f"{_N50}__yoy_h126", FAMILY, "IN50", _DESC50 + _YOY50 + " 252 sessions earlier; W = 30, "
       "H = 126", horizon="1-3m")  # fmt: skip
def in50_yoy_h126(p, c):
    return _yoy50g(p, c, h=126)


@alpha(f"{_N50}__yoy3", FAMILY, "IN50", _DESC50 + _YOY50 + " averaged over 252, 504 and 756 "
       "sessions earlier (at least two; the firm's seasonal norm); W = 30, H = 63",
       horizon="1-3m")  # fmt: skip
def in50_yoy3(p, c):
    return _yoy50g(p, c, lags=(252, 504, 756), need=2)


@alpha(f"{_N50}__yoy_np", FAMILY, "IN50", _DESC50.replace("any plan status", "without a 10b5-1 "
       "flag") + _YOY50 + " 252 sessions earlier; W = 30, H = 63", horizon="1-3m")  # fmt: skip
def in50_yoy_np(p, c):
    return _yoy50g(p, c, src="np")


@alpha(f"{_N50}__yoy_eq", FAMILY, "IN50", _DESC50 + _YOY50.replace("net-value-weighted",
       "equal-weighted") + " 252 sessions earlier; W = 30, H = 63", horizon="1-3m")  # fmt: skip
def in50_yoy_eq(p, c):
    return _yoy50g(p, c, wt="eq")


@alpha(f"{_N50}__yoy_w60", FAMILY, "IN50", _DESC50 + _YOY50 + " 252 sessions earlier; W = 60, "
       "H = 63", horizon="1-3m")  # fmt: skip
def in50_yoy_w60(p, c):
    return _yoy50g(p, c, w=60)


@alpha(f"{_N50}__xmr", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried), W = 30, H = 126; its "
       "residual each session on the ranks of 12-1 momentum and 1-month reversal (insiders "
       "keep less after run-ups)", horizon="1-3m")  # fmt: skip
def in50_xmr(p, c):
    return _xmr27(p, c, _sc50(p, c))


@alpha(f"{_N50}__yoy_xmr", FAMILY, "IN50", _DESC50 + _YOY50 + " 252 sessions earlier, W = 30, H "
       "= 63; its residual each session on the ranks of 12-1 momentum and 1-month reversal",
       horizon="1-3m")  # fmt: skip
def in50_yoy_xmr(p, c):
    return _xmr27(p, c, _yoy50g(p, c))


@alpha(f"{_N50}__sell", FAMILY, "IN50", _DESC50 + _CAT50 + " (carried), W = 30, H = 126, over the "
       "vests of owners who sold at earlier vests only (base < 0.9)", horizon="1-3m")  # fmt: skip
def in50_sell(p, c):
    ev = _vest50(p, c).filter(pl.col("base") < 0.9)
    return _wmean50(p, c, ev, (ev["kept"] - ev["base"]).to_numpy(), ev["val"].to_numpy())


# IN50 batch 3: the owner-level counterpart of the seasonal change (each owner against their
# own vest about a year earlier, the same tranche in an annual schedule) and the change form's
# window H.


def _sdev50(p, c: Ctx, h: int = 63, tol: int = 30) -> np.ndarray:
    """The val-weighted mean, over the vests usable in the last ``h`` sessions, of kept minus
    the kept of the same owner's vest nearest to d - 365 days (within ``tol`` days). Vests
    whose own filing came after their window's planned U are never used as the earlier vest,
    so every match is known by U."""
    ev = _vest50(p, c)
    oc = ["c", "owner_cik"]
    prev = (
        ev.filter(pl.col("u") <= pl.col("rs") + LAG50)
        .select(oc + [pl.col("trans_date").alias("dp"), pl.col("kept").alias("kp")])
        .sort("dp")
    )
    q = ev.with_columns((pl.col("trans_date") - pl.duration(days=365)).alias("d1")).sort("d1")
    j = q.join_asof(prev, left_on="d1", right_on="dp", by=oc, strategy="nearest",
                    tolerance=f"{tol}d", check_sortedness=False)  # fmt: skip
    j = j.filter(pl.col("kp").is_not_null())
    return _wmean50(p, c, j, (j["kept"] - j["kp"]).to_numpy(), j["val"].to_numpy(), h)


_SDEV50 = (
    "; score = the net-value-weighted mean, over the vests usable in the last H sessions, of "
    "kept minus the kept of the same owner's vest nearest to d - 365 days (within 30 days)"
)


@alpha(f"{_N50}__sdev", FAMILY, "IN50", _DESC50 + _SDEV50 + "; W = 30, H = 63", horizon="1-3m")
def in50_sdev(p, c):
    return _sdev50(p, c)


@alpha(f"{_N50}__sdev_h126", FAMILY, "IN50", _DESC50 + _SDEV50 + "; W = 30, H = 126",
       horizon="1-3m")  # fmt: skip
def in50_sdev_h126(p, c):
    return _sdev50(p, c, h=126)


@alpha(f"{_N50}__yoy_h21", FAMILY, "IN50", _DESC50 + _YOY50 + " 252 sessions earlier; W = 30, "
       "H = 21", horizon="1-3m")  # fmt: skip
def in50_yoy_h21(p, c):
    return _yoy50g(p, c, h=21)


@alpha(f"{_N50}__yoy_h42", FAMILY, "IN50", _DESC50 + _YOY50 + " 252 sessions earlier; W = 30, "
       "H = 42", horizon="1-3m")  # fmt: skip
def in50_yoy_h42(p, c):
    return _yoy50g(p, c, h=42)


# =========================================================================== IN61 gift_family_transfer
# IN61 ``gift_family_transfer``: estate planning rewards moving stock to the family just before
# it rises (gift tax is set on today's value; a grantor trust pays off only if the stock rises
# afterwards), so an insider who moves a large block to family trusts is acting on a view that
# the price is low. The old library treated every large gift as bearish and lost.
# - Lines: code G non-derivative lines (Form 4/5, no amendments, catalogue I1's filters via
#   ``_sale_base25``) of officers and directors who are people (PERSON INSIDE), shares > 0.
#   Related owners (I3): a disposal line reported with the same issuer, trade date and shares
#   by two owners counts once (the copy filed first).
# - Family transfer: a G disposal (``acq_disp`` D) whose own ``nature`` names a GRAT or an
#   annuity, or for which the same owner has a G acquisition (``acq_disp`` A, ``ownership`` I)
#   dated within 3 calendar days whose ``nature`` names a trust, GRAT, annuity, family member,
#   LLC, partnership or LP (``FAM61``; word boundaries on son, grat, llc, lp so that "jackson"
#   or "help" do not match). Point in time: the event's row E is the K of the disposal, or the
#   K of the earliest matching acquisition line if that is later (the match is known only
#   then).
# - Other gift (the doubt-test control, IN62's gift set): a G disposal with no own GRAT nature
#   and no matching family acquisition known by its K; event row E = its K. ``char``: a G
#   acquisition of the same owner within 3 days naming a foundation or charity, known by K.
#   ``all``: every G disposal at its K (the old all-gifts reading). ``fami`` (wider family):
#   the match may be an indirect G acquisition of any nature but a charity's (many name none);
#   ``out``: no such match known by K (the stock left the insider's reported holdings).
# - Per (kind, column, owner, E): val = sum of shares x px(trade date) (the close of the
#   trade's session, or of E - 1 if that is earlier: bars through E - 1 only); shares on the
#   column's split basis; frac = shares / STAKE(E - 1) (catalogue I6 via IN27's account
#   intervals; STAKE(E) + shares when no stake is valid at E - 1); kept if val >= $500,000 or
#   frac >= 5%. ``found``: STAKEV(E - 1) >= 1% of mcap(E - 1); ``lag``: sessions from the
#   earliest trade date to E; ``f5``: a Form 5 line; ``ys``: a trade date from 15 November to
#   31 December; ``ret``: log return over the 126 sessions to E - 1; ``lb``: LB(val).
# - Score: DEC(x, H) over the events (catalogue I7), x = 1 per owner, H = 120 (NaN on sessions
#   with fewer than 20 live universe names).
# Report: docs/alpha_research/reports/insider_trades/IN61.md.
# Timing: every line counts from its K (public by 15:30); the event is traded at the close of
# E; trade dates only describe a known gift and pick its price (through E - 1). Look-back: the
# score reads events H - 1 <= 249 sessions back; an event reads lines (and the close of their
# trade date) at most STALE61 = 504 sessions before E (later reports are dropped), stake
# reports 400 days plus 21 sessions, and the 126-session return: at most 249 + 504 = 753
# sessions (< 1,008).

FAM61 = (
    r"trust|\bgrats?\b|annuity|family|spouse|wife|husband|child|\bsons?\b|daughter|\bllc\b|"
    r"partnership|\bl\.?p\.?(\b|$)"
)
GRAT61 = r"\bgrats?\b|annuity"
CHAR61 = r"foundation|found'n|charit|donor|endow"
MATCH61 = 3  # calendar days between the disposal and the family acquisition
VMIN61 = 500_000.0  # val >= $500,000 ...
FMIN61 = 0.05  # ... or >= 5% of STAKE
H61 = 120  # DEC horizon, sessions
PROMPT61 = 5  # variant (d): reported within 5 sessions of the trade
FOUND61 = 0.01  # variant (b): STAKEV >= 1% of mcap
RET61 = 126  # sessions of the return before E (variant __fall)
STALE61 = 504  # sessions: a gift reported more than this after its trade date is dropped


@lru_cache(maxsize=1)
def _glines61() -> pl.DataFrame:
    """Code G non-derivative lines of officers and directors who are people (catalogue I1's
    filters via ``_sale_base25``; shares > 0): ``security_id``, ``owner_cik``, ``known``,
    ``trans_date``, ``ad`` (``acq_disp``), ``own`` (``ownership``), ``nat`` (lower-case
    ``nature``), ``shares``, ``f5`` (Form 5) and ``top`` (CEO, CFO, COO, president or chair on
    the filing). Disposals reported identically by two owners count once (filed first)."""
    person = ~pl.col("owner_name").fill_null("").str.to_lowercase().str.contains(_ENTITY)
    officer = pl.col("is_officer").fill_null(False)
    inside = person & (officer | pl.col("is_director").fill_null(False))
    title = (
        pl.when(
            pl.col("officer_title").is_null()
            | pl.col("officer_title").str.to_lowercase().str.contains("see remarks")
        )
        .then(pl.col("other_text"))
        .otherwise(pl.col("officer_title"))
        .fill_null("")
        .str.to_lowercase()
        .str.replace_all(_VP, " ")
    )
    t = (
        _sale_base25()
        .filter(
            pl.col("code") == "G",
            ~pl.col("derivative"),
            pl.col("shares") > 0,
            pl.col("acq_disp").is_in(["A", "D"]),
            inside,
        )  # fmt: skip
        .select(
            "issuer_cik",
            "owner_cik",
            "known",
            "trans_date",
            pl.col("acq_disp").alias("ad"),
            pl.col("ownership").fill_null("D").alias("own"),
            pl.col("nature").fill_null("").str.to_lowercase().alias("nat"),
            "shares",
            (pl.col("form") == "5").alias("f5"),
            (officer & title.str.contains(_TOP)).alias("top"),
        )  # fmt: skip
        .collect()
    )
    key = ["issuer_cik", "trans_date", "shares", "ad"]
    t = t.filter(
        (pl.col("ad") == "A") | (_first_owner(key))
    )
    from veyra.research.alphas.dx import _ev_common as E

    k = ["security_id", "owner_cik", "known", "trans_date", "ad", "own", "nat", "shares", "f5",
         "top"]  # fmt: skip
    return E.with_security(t, "issuer_cik").select(k).sort(k)


def _gev61(p, c: Ctx) -> pl.DataFrame:
    """Cached ``_gev_build61``."""
    return c.get("r2in61_gev", lambda: _gev_build61(p, c))


def _gmatch61(d: pl.DataFrame, a: pl.DataFrame, name: str) -> pl.DataFrame:
    """For each disposal ``i`` of ``d``, the earliest K row (``name``) of the acquisitions of
    ``a`` by the same owner at the same column dated within ``MATCH61`` calendar days."""
    j = d.select("i", "c", "owner_cik", "trans_date").join(
        a.select("c", "owner_cik", pl.col("trans_date").alias("ta"), pl.col("k").alias(name)),
        on=["c", "owner_cik"],
    )  # fmt: skip
    j = j.filter((pl.col("trans_date") - pl.col("ta")).dt.total_days().abs() <= MATCH61)
    return j.group_by("i").agg(pl.col(name).min())


def _gev_build61(p, c: Ctx) -> pl.DataFrame:
    """Gift events: one row per (``kind``, column ``c``, ``owner_cik``, row ``r`` = E) with
    ``val``, ``sh`` (shares, split basis), ``frac``, ``found``, ``lag`` (sessions from the
    earliest trade date to E), ``f5``, ``top``, ``grat`` (a GRAT or annuity line), ``char``,
    ``ys`` (a trade date 15 Nov - 31 Dec), ``bps``, ``lb`` and ``ret``. ``kind``: "fam"
    (family transfers), "fami" (the same with a matching indirect acquisition of any nature
    but a charity's), "oth" (other gifts: no family match known by K), "out" (no indirect
    acquisition match known by K: the stock left the insider's reported holdings) and "all"
    (every disposal at its K)."""
    g = _glines61()
    col, rk, rtd = _cols_rows(p, g)
    ok = (col >= 0) & (rk >= 1) & (rk < p.T) & (rtd >= 0)
    ln = g.with_columns(pl.Series("c", col), pl.Series("k", rk), pl.Series("td", rtd))
    ln = ln.filter(pl.Series(ok))
    acq = ln.filter((pl.col("ad") == "A") & (pl.col("own") == "I"))
    d = ln.filter(pl.col("ad") == "D").with_row_index("i")
    d = (
        d.join(_gmatch61(d, acq.filter(pl.col("nat").str.contains(FAM61)), "ka"), on="i",
               how="left")
        .join(_gmatch61(d, acq.filter(pl.col("nat").str.contains(GRAT61)), "kg"), on="i",
              how="left")
        .join(_gmatch61(d, ln.filter((pl.col("ad") == "A")
                                     & pl.col("nat").str.contains(CHAR61)), "kc"), on="i",
              how="left")
        .join(_gmatch61(d, acq.filter(~pl.col("nat").str.contains(CHAR61)), "ki"), on="i",
              how="left")
    )  # fmt: skip
    own_g = pl.col("nat").str.contains(GRAT61)
    k = pl.col("k")
    ka, ki = pl.col("ka"), pl.col("ki")
    e_fam = pl.when(own_g).then(k).when(ka.is_not_null()).then(pl.max_horizontal(k, ka))
    e_fami = pl.when(own_g).then(k).when(ki.is_not_null()).then(pl.max_horizontal(k, ki))
    oth = ~own_g & (ka.is_null() | (ka > k))
    out = ~own_g & (ki.is_null() | (ki > k))
    char = pl.col("kc").is_not_null() & (pl.col("kc") <= k)
    base = d.with_columns(char.alias("char"))
    # grat: the disposal names a GRAT, or a GRAT acquisition matches it known by the event row
    grat = own_g | (pl.col("kg").is_not_null() & (pl.col("kg") <= pl.col("r")))
    parts = [
        base.filter(e_fam.is_not_null()).with_columns(e_fam.alias("r"), pl.lit("fam").alias("kind")),
        base.filter(e_fami.is_not_null()).with_columns(e_fami.alias("r"), pl.lit("fami").alias("kind")),
        base.filter(oth).with_columns(k.alias("r"), pl.lit("oth").alias("kind")),
        base.filter(out).with_columns(k.alias("r"), pl.lit("out").alias("kind")),
        base.with_columns(k.alias("r"), pl.lit("all").alias("kind")),
    ]  # fmt: skip
    f = pl.concat([x.with_columns(grat.alias("grat")).select(
        "kind", "c", "owner_cik", "r", "td", "trans_date", "shares", "f5", "top", "grat", "char"
    ) for x in parts]).filter(
        (pl.col("r") < p.T) & (pl.col("r") - pl.col("td") <= STALE61))  # fmt: skip
    r, cc, td = f["r"].to_numpy(), f["c"].to_numpy(), f["td"].to_numpy()
    rpx = np.minimum(td, r - 1)
    px = np.asarray(p.close[rpx, cc], dtype=np.float64)
    sc = _scum27(p, c)
    sh = f["shares"].to_numpy()
    md = f["trans_date"].dt.month().cast(pl.Int32) * 100 + f["trans_date"].dt.day().cast(pl.Int32)
    md = md.to_numpy()
    f = f.with_columns(
        pl.Series("v", sh * px).fill_nan(None), pl.Series("sh", sh / sc[td, cc]),
        pl.Series("ys1", md >= 1115),
    )  # fmt: skip
    ev = (
        f.group_by("kind", "c", "owner_cik", "r")
        .agg(
            pl.col("v").fill_null(0.0).sum().alias("val"),
            pl.col("sh").sum(),
            pl.col("td").min(),
            pl.col("f5").any(),
            pl.col("top").any(),
            pl.col("grat").any(),
            pl.col("char").any(),
            pl.col("ys1").any().alias("ys"),
        )  # fmt: skip
        .sort("kind", "r", "c", "owner_cik")
    )
    # STAKE before the gift (catalogue I6): at E - 1, or at E plus the gift when none is valid
    sk = _stake_acct32(p, c)
    oc = ["c", "owner_cik"]
    q = ev.select(oc + ["r"]).unique().with_columns((pl.col("r") - 1).alias("r1"))
    s0 = _stake_at32(sk, q, "r1").rename({"stk": "s0"})
    s1 = _stake_at32(sk, q, "r").rename({"stk": "s1"})
    ev = (
        ev.with_columns((pl.col("r") - 1).alias("r1"))
        .join(s0, on=oc + ["r1"], how="left")
        .join(s1, on=oc + ["r"], how="left")
    )
    pre = pl.when(pl.col("s0") > 0).then(pl.col("s0")).otherwise(pl.col("s1") + pl.col("sh"))
    ev = ev.with_columns(pre.alias("stk")).drop("s0", "s1", "r1")
    r, cc = ev["r"].to_numpy(), ev["c"].to_numpy()
    mcap = np.asarray(c.fund("mcap")[r - 1, cc], dtype=np.float64)
    cl = np.asarray(p.close[r - 1, cc], dtype=np.float64)
    lp = np.asarray(p.logp, dtype=np.float64)
    stk = ev["stk"].fill_null(np.nan).to_numpy()
    val = ev["val"].fill_null(np.nan).to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        mc = np.where(mcap > 0, mcap, np.nan)
        stakev = stk * sc[r - 1, cc] * cl
        bps = 1e4 * val / mc
        ret = np.where(r > RET61, lp[r - 1, cc] - lp[np.maximum(r - 1 - RET61, 0), cc], np.nan)
        frac = ev["sh"].to_numpy() / np.where(stk > 0, stk, np.nan)
    return ev.with_columns(
        pl.Series("frac", frac).fill_nan(None), pl.Series("found", stakev >= FOUND61 * mc),
        (pl.col("r") - pl.col("td")).alias("lag"), pl.Series("bps", bps).fill_nan(None),
        pl.Series("lb", np.minimum(np.log1p(bps), LB_CAP)).fill_nan(None),
        pl.Series("ret", ret).fill_nan(None),
    ).drop("td")  # fmt: skip


def _sel61(p, c: Ctx, kind: str = "fam", vmin: float = VMIN61, fmin: float = FMIN61,
           where=None) -> pl.DataFrame:  # fmt: skip
    """The events of ``kind`` with val >= ``vmin`` or frac >= ``fmin`` (``where``: a polars
    filter on them)."""
    ev = _gev61(p, c).filter(pl.col("kind") == kind)
    ev = ev.filter(((pl.col("val") >= vmin) | (pl.col("frac") >= fmin)).fill_null(False))
    return ev if where is None else ev.filter(where)


def _sc61(p, c: Ctx, kind: str = "fam", h: int = H61, x: str = "one", **kw) -> np.ndarray:
    """DEC(x, h) over ``_sel61``'s events; x = 1 per owner ("one") or LB(val) ("lb")."""
    ev = _sel61(p, c, kind, **kw)
    xx = np.ones(ev.height) if x == "one" else ev[x].fill_null(np.nan).to_numpy()
    return _dec(p, c, ev, xx, h)


_N61 = "r2_in61_gift_family_transfer"
_DESC61 = (
    "IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an "
    "officer or director (person) whose own nature names a GRAT or annuity, or with a G "
    "acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, "
    "family member, LLC or partnership dated within 3 calendar days (counted from the later "
    "K of the pair); per owner and known session, worth >= $500,000 at the trade's close or "
    ">= 5% of the owner's stake"
)
_DEC61 = "; x = 1 per owner, score DEC(x, H) from the event's K"
_OTH61 = (
    "IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors "
    "(people) with no GRAT nature and no matching family acquisition known by their K; per "
    "owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's "
    "stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H)"
)


@alpha(_N61, FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120", horizon="3-12m")
def in61_main(p, c):
    return _sc61(p, c)


@alpha(f"{_N61}__h60", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 60 (variant a)",
       horizon="1-3m")  # fmt: skip
def in61_h60(p, c):
    return _sc61(p, c, h=60)


@alpha(f"{_N61}__h250", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 250 (variant a)",
       horizon="3-12m")  # fmt: skip
def in61_h250(p, c):
    return _sc61(p, c, h=250)


@alpha(f"{_N61}__z", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; winsorised z transform "
       "(the sparse book sized by the decayed sum)", horizon="3-12m", transform="z")  # fmt: skip
def in61_z(p, c):
    return _sc61(p, c)


@alpha(f"{_N61}__mkt", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; neutralised to market and "
       "style instead of industry", horizon="3-12m", neutral="market+style")  # fmt: skip
def in61_mkt(p, c):
    return _sc61(p, c)


@alpha(f"{_N61}__ctrl_oth", FAMILY, "IN61", _OTH61 + ", H = 120", horizon="3-12m")
def in61_ctrl_oth(p, c):
    return _sc61(p, c, kind="oth")


@alpha(f"{_N61}__ctrl_all", FAMILY, "IN61", _OTH61.replace(
    "with no GRAT nature and no matching family acquisition known by their K", "of any "
    "recipient (the old all-gifts reading)") + ", H = 120", horizon="3-12m")  # fmt: skip
def in61_ctrl_all(p, c):
    return _sc61(p, c, kind="all")


@alpha(f"{_N61}__found", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; owners whose stake is "
       "worth >= 1% of the market cap at E - 1 only (founders, variant b)", horizon="3-12m")  # fmt: skip
def in61_found(p, c):
    return _sc61(p, c, where=pl.col("found"))


@alpha(f"{_N61}__nofound", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; owners whose stake is "
       "worth < 1% of the market cap at E - 1 (not founders; the contrast to variant b)",
       horizon="3-12m")  # fmt: skip
def in61_nofound(p, c):
    return _sc61(p, c, where=~pl.col("found"))


@alpha(f"{_N61}__v250k", FAMILY, "IN61", _DESC61.replace("$500,000", "$250,000") + _DEC61
       + ", H = 120 (variant c)", horizon="3-12m")  # fmt: skip
def in61_v250k(p, c):
    return _sc61(p, c, vmin=250_000.0)


@alpha(f"{_N61}__v2m", FAMILY, "IN61", _DESC61.replace("$500,000", "$2,000,000") + _DEC61
       + ", H = 120 (variant c)", horizon="3-12m")  # fmt: skip
def in61_v2m(p, c):
    return _sc61(p, c, vmin=2_000_000.0)


@alpha(f"{_N61}__prompt", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; only events whose "
       "earliest trade date is at most 5 sessions before E (prompt reports, variant d)",
       horizon="3-12m")  # fmt: skip
def in61_prompt(p, c):
    return _sc61(p, c, where=pl.col("lag") <= PROMPT61)


@alpha(f"{_N61}__late", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; only events whose "
       "earliest trade date is more than 5 sessions before E (late reports, the contrast to "
       "variant d)", horizon="3-12m")  # fmt: skip
def in61_late(p, c):
    return _sc61(p, c, where=pl.col("lag") > PROMPT61)


@alpha(f"{_N61}__grat", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; only transfers with a "
       "GRAT or annuity named (on the disposal or the matching acquisition)", horizon="3-12m")  # fmt: skip
def in61_grat(p, c):
    return _sc61(p, c, where=pl.col("grat"))


@alpha(f"{_N61}__offseas", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; only transfers with no "
       "trade date from 15 November to 31 December (a chosen date, not the tax calendar)",
       horizon="3-12m")  # fmt: skip
def in61_offseas(p, c):
    return _sc61(p, c, where=~pl.col("ys"))


@alpha(f"{_N61}__fall", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; only transfers after a "
       "fall (log return over the 126 sessions to E - 1 below 0: the stock is cheap)",
       horizon="3-12m")  # fmt: skip
def in61_fall(p, c):
    return _sc61(p, c, where=pl.col("ret") < 0)


@alpha(f"{_N61}__lb_z", FAMILY, "IN61", _DESC61 + "; x = LB(val) (ln(1 + bps of the market cap "
       "at E - 1), capped at ln 51) per owner, score DEC(x, 120); winsorised z transform",
       horizon="3-12m", transform="z")  # fmt: skip
def in61_lb_z(p, c):
    return _sc61(p, c, x="lb")


@alpha(f"{_N61}__small", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; traded in the less "
       "liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="3-12m", gated=True)  # fmt: skip
def in61_small(p, c):
    return ops.gate(_sc61(p, c), _half(c, True))


@alpha(f"{_N61}__large", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; traded in the more "
       "liquid half of the universe only (63-session dollar volume through t-1)",
       horizon="3-12m", gated=True)  # fmt: skip
def in61_large(p, c):
    return ops.gate(_sc61(p, c), _half(c, False))


@alpha(f"{_N61}__wide", FAMILY, "IN61", _DESC61.replace("in an indirect account named as a trust, "
       "GRAT, annuity, family member, LLC or partnership", "in an indirect account of any "
       "nature but a charity's (the stock stays in the insider's reported holdings)") + _DEC61
       + ", H = 120", horizon="3-12m")  # fmt: skip
def in61_wide(p, c):
    return _sc61(p, c, kind="fami")


@alpha(f"{_N61}__ctrl_out", FAMILY, "IN61", _OTH61.replace("no matching family acquisition",
       "no matching indirect acquisition of any nature (the stock left the insider's reported "
       "holdings)") + ", H = 120", horizon="3-12m")  # fmt: skip
def in61_ctrl_out(p, c):
    return _sc61(p, c, kind="out")


@alpha(f"{_N61}__ctrl_char", FAMILY, "IN61", _OTH61 + ", H = 120; only gifts with a matching G "
       "acquisition of the same owner naming a foundation or charity (IN62 variant b)",
       horizon="3-12m")  # fmt: skip
def in61_ctrl_char(p, c):
    return _sc61(p, c, kind="oth", where=pl.col("char"))


# IN61 batch 3, written after batches 1-2 and the event study: the wider family set (any
# indirect account but a charity's), its horizon, promptness and owners; and the doubt-test
# control at the same horizon.
_WIDE61 = _DESC61.replace(
    "in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership",
    "in an indirect account of any nature but a charity's (the stock stays in the insider's "
    "reported holdings)",
)


@alpha(f"{_N61}__wide_h250", FAMILY, "IN61", _WIDE61 + _DEC61 + ", H = 250", horizon="3-12m")
def in61_wide_h250(p, c):
    return _sc61(p, c, kind="fami", h=250)


@alpha(f"{_N61}__wide_prompt", FAMILY, "IN61", _WIDE61 + _DEC61 + ", H = 120; only events whose "
       "earliest trade date is at most 5 sessions before E (prompt reports)", horizon="3-12m")  # fmt: skip
def in61_wide_prompt(p, c):
    return _sc61(p, c, kind="fami", where=pl.col("lag") <= PROMPT61)


@alpha(f"{_N61}__wide_nofound", FAMILY, "IN61", _WIDE61 + _DEC61 + ", H = 120; owners whose "
       "stake is worth < 1% of the market cap at E - 1 (not founders)", horizon="3-12m")  # fmt: skip
def in61_wide_nofound(p, c):
    return _sc61(p, c, kind="fami", where=~pl.col("found"))


@alpha(f"{_N61}__wide_mkt", FAMILY, "IN61", _WIDE61 + _DEC61 + ", H = 120; neutralised to market "
       "and style instead of industry", horizon="3-12m", neutral="market+style")  # fmt: skip
def in61_wide_mkt(p, c):
    return _sc61(p, c, kind="fami")


@alpha(f"{_N61}__nofound_prompt", FAMILY, "IN61", _DESC61 + _DEC61 + ", H = 120; owners whose "
       "stake is worth < 1% of the market cap at E - 1 (not founders), events whose earliest "
       "trade date is at most 5 sessions before E (prompt reports)", horizon="3-12m")  # fmt: skip
def in61_nofound_prompt(p, c):
    return _sc61(p, c, where=~pl.col("found") & (pl.col("lag") <= PROMPT61))


@alpha(f"{_N61}__ctrl_all_h250", FAMILY, "IN61", _OTH61.replace(
    "with no GRAT nature and no matching family acquisition known by their K", "of any "
    "recipient (the old all-gifts reading)") + ", H = 250", horizon="3-12m")  # fmt: skip
def in61_ctrl_all_h250(p, c):
    return _sc61(p, c, kind="all", h=250)


@alpha(f"{_N61}__wide_h60", FAMILY, "IN61", _WIDE61 + _DEC61 + ", H = 60 (shorter hold)",
       horizon="1-3m")  # fmt: skip
def in61_wide_h60(p, c):
    return _sc61(p, c, kind="fami", h=60)


# =========================================================================== IN76 owner_skill
# IN76 ``owner_skill``: some insiders trade on what they know and some for liquidity, and the
# habit persists. An insider whose past purchases and sales were followed by returns in the
# right direction deserves more weight today.
# Owner-days: IN5's EV_BUY (``_ev5``) and XS21's EV_SELL lines (``_evs76``: the same price
# band, $10,000 floor), both with the first trade at most 63 sessions before K. Sales carry
# ``frac_sold`` = DS shares / (DS shares + ``after``), ``after`` = shares_after of the owner's
# latest direct-ownership code S line known at K (catalogue I3, I6).
# Record (catalogue I12): the owner-days on the company's primary line, collapsed to owner x
# company x calendar month of the first trade. Point in time, every owner-day of a month makes
# a new version of the month's event: sign = sign of the net value (purchases - sales) of the
# month's owner-days known by then, K = its own K. out = sign x CAR(K+1, K+h) / (sigma63[K]
# sqrt(h)) (``ar``: IN10's industry-relative log return; sigma63 over K-63 .. K-1). A version
# is usable from row K+h+1 until the month's next owner-day is known (the newer version then
# takes over, usable h+1 sessions after its own K) or t - K > REC76.
# SKILL_h(o, t) = sum out / (n + 5) over the owner's usable versions, at any company; SZ = its
# cross-sectional z-score over the owners with n >= 3 on that session (at least 30 owners).
# Catalogue score: for each owner-day at K, x = sign x max(SZ(K), 0) x size (LB(dpV) for
# purchases, 0.5 + frac_sold for sales); owners with n < 3 get 0; DEC(x, 60) summed over
# owners (IN1's ``_dec``: no live event 0, fewer than 20 live names NaN).
# Timing table (row t traded at the close of t):
#   an owner-day counts from K (known by 15:30); LB uses the market cap of K-1, the price band
#     the close of the trade session (or K-1); frac_sold reads lines known at K;
#   the SKILL attached at K reads versions with K' + h + 1 <= K (CAR through K'+h <= K-1,
#     sigma63 through K'-1) whose month had no newer owner-day known by K; the z-score uses
#     the same set for every owner at K;
#   trans_date only assigns the month and the staleness rule, never a row.
# Look-back: a score reads owner-days up to 59 sessions back (DEC 60; 119 for the 120 form);
# their SKILL reads versions with K - K' <= 780, each reading sigma63 (63 sessions) and its
# month's earlier owner-days (first trade >= K' - 84): 119 + 780 + 84 + 1 < 1,008.
# Report: docs/alpha_research/reports/insider_trades/IN76.md.

H76 = 63  # record horizon h, sessions
REC76 = 780  # a record version counts while t - K' <= 780 sessions
NMIN76 = 3  # usable versions needed for SZ
SHR76 = 5.0  # SKILL = sum out / (n + 5)
D76 = 60  # DEC horizon of the score
STALE76 = 63  # sessions from the first trade to K at most
MINOWN76 = 30  # owners needed for the cross-sectional z of SKILL
AVG76 = 0.4  # variant (c): E[max(Z, 0)] of a standard normal, the average weight


@lru_cache(maxsize=1)
def _after76() -> pl.DataFrame:
    """``shares_after`` (``sa``) of the direct-ownership code S non-derivative lines of
    officers and directors (people): ``security_id``, ``owner_cik``, ``known``,
    ``trans_date``, ``line_sk``, ``sa``."""
    t = (
        _sale_lines25(_sale_base25())
        .filter(
            pl.col("ownership") == "D",
            pl.col("shares_after").is_not_null(),
            pl.col("shares_after") >= 0,
        )  # fmt: skip
        .select(
            "issuer_cik",
            "owner_cik",
            "known",
            "trans_date",
            "line_sk",
            pl.col("shares_after").alias("sa"),
        )  # fmt: skip
        .collect()
    )
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(t, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "line_sk", "sa"
    )


def _evs76(p, c: Ctx) -> pl.DataFrame:
    """EV_SELL owner-days (XS21's discretionary sale lines, the +-20% band on the close of the
    trade session or of K-1, >= $10,000, first trade at most 63 sessions before K): (``r``,
    ``c``, ``owner_cik``) with ``dsv``, ``dss`` (shares), ``td0``, ``sa`` (``after``, NaN
    without a direct line known at K) and ``frac`` (frac_sold)."""
    from veyra.research.alphas.r2 import cross_source as CS

    lines = CS._sell_lines21()
    col, rk, rtd = _cols_rows(p, lines)
    ok = (col >= 0) & (rk >= 1) & (rk < p.T)
    col, rk, rtd = col[ok], rk[ok], rtd[ok]
    lines = lines.filter(pl.Series(ok))
    rpx = np.minimum(rtd, rk - 1)
    good = rpx >= 0
    px = np.full(len(rk), np.nan)
    px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        band = np.abs(lines["price"].to_numpy() / px - 1.0) <= 0.2
    lines = lines.with_columns(
        pl.Series("r", rk), pl.Series("c", col), pl.Series("td", rtd),
        (pl.col("shares") * pl.col("price")).alias("v"),
    ).filter(pl.Series(band))  # fmt: skip
    k = ["r", "c", "owner_cik"]
    ev = lines.group_by(k).agg(
        pl.col("v").sum().alias("dsv"), pl.col("shares").sum().alias("dss"),
        pl.col("td").min().alias("td0"),
    )  # fmt: skip
    ev = ev.filter((pl.col("dsv") >= MIN_VALUE) & (pl.col("r") - pl.col("td0") <= STALE76))
    a = _after76()
    acol, ark, _ = _cols_rows(p, a)
    aok = (acol >= 0) & (ark < p.T)
    a = (
        a.with_columns(pl.Series("r", ark), pl.Series("c", acol))
        .filter(pl.Series(aok))
        .group_by(k)
        .agg(pl.col("sa").sort_by("trans_date", "line_sk").last())
    )
    ev = ev.join(a, on=k, how="left").sort(k)
    with np.errstate(invalid="ignore", divide="ignore"):
        dss, sa = ev["dss"].to_numpy(), ev["sa"].fill_null(np.nan).to_numpy()
        frac = dss / (dss + sa)
    return ev.with_columns(pl.Series("sa", sa), pl.Series("frac", frac))


def _od76(p, c: Ctx) -> pl.DataFrame:
    """EV_BUY and EV_SELL owner-days: (``r``, ``c``, ``owner_cik``, ``s`` = +1 / -1) with ``v``
    (dpV or dsV), ``size`` (LB(dpV) on the market cap of K-1; 0.5 + frac_sold for sales, 1
    where frac_sold is missing), ``td0`` and ``frac``."""

    def build():
        b = _ev5(p, c).filter(pl.col("r") - pl.col("td0") <= STALE76)
        lb = np.minimum(np.log1p(b["bps"].fill_null(np.nan).to_numpy()), LB_CAP)
        b = b.select(
            "r", "c", "owner_cik", pl.lit(1, pl.Int8).alias("s"), pl.col("dpv").alias("v"),
            pl.Series("size", lb), "td0", pl.lit(None, pl.Float64).alias("frac"),
        )  # fmt: skip
        s = _evs76(p, c)
        fr = s["frac"].to_numpy()
        s = s.select(
            "r", "c", "owner_cik", pl.lit(-1, pl.Int8).alias("s"), pl.col("dsv").alias("v"),
            pl.Series("size", 0.5 + np.where(np.isfinite(fr), fr, 0.5)), "td0", "frac",
        )  # fmt: skip
        k = ["r", "c", "owner_cik", "s"]
        return pl.concat([b, s.with_columns(pl.col("td0").cast(b["td0"].dtype))]).sort(k)

    return c.get("r2in76_od", build)


def _vers76(p, c: Ctx, h: int = H76) -> pl.DataFrame:
    """Record versions (see the section comment): ``owner_cik``, ``K``, ``sg`` (sign of the
    month's net value known at K), ``out``, ``t0`` = K + h + 1 and ``t1`` (first row it no
    longer counts), for versions with t1 > t0 and a finite ``out``."""

    def build():
        od = _od76(p, c).filter(pl.col("td0") >= 0)
        r, cc = od["r"].to_numpy(), od["c"].to_numpy()
        prim = np.asarray(p.primary, dtype=bool)[r, cc]
        od = od.filter(pl.Series(prim))
        dates = p.dates.astype("datetime64[D]")
        m = dates[od["td0"].to_numpy()].astype("datetime64[M]").astype(np.int64)
        g = ["owner_cik", "c", "m"]
        v = (
            od.with_columns(
                pl.Series("m", m), (pl.col("s").cast(pl.Float64) * pl.col("v")).alias("net")
            )  # fmt: skip
            .group_by(g + ["r"])
            .agg(pl.col("net").sum())
            .sort(g + ["r"])
            .with_columns(
                pl.col("net").cum_sum().over(g).alias("cum"),
                pl.col("r").shift(-1).over(g).alias("nxt"),
            )
        )
        K, cc = v["r"].to_numpy(), v["c"].to_numpy()
        sg = np.sign(v["cum"].to_numpy())
        ok = (K + h < p.T) & (sg != 0)
        cs, sig = _ar_cs(c), _sig63(c)
        out = np.full(len(K), np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            s = np.asarray(sig[K[ok], cc[ok]], dtype=np.float64)
            car = cs[K[ok] + h, cc[ok]] - cs[K[ok], cc[ok]]
            out[ok] = sg[ok] * car / (np.where(s > 0, s, np.nan) * np.sqrt(h))
        nxt = v["nxt"].fill_null(p.T + REC76 + 1).to_numpy()
        t1 = np.minimum(nxt, K + REC76 + 1)
        v = v.select("owner_cik", "c", "m", pl.col("r").alias("K")).with_columns(
            pl.Series("sg", sg), pl.Series("out", out), pl.Series("t0", K + h + 1),
            pl.Series("t1", t1),
        )  # fmt: skip
        return v.filter(pl.col("out").is_finite() & (pl.col("t1") > pl.col("t0")))

    return c.get(f"r2in76_vers{h}", build)


def _skill76(p, c: Ctx, h: int = H76, side: str = "all") -> tuple:
    """Owner skill as step functions: a frame (``owner_cik``, ``t``, ``S`` = sum out, ``n``)
    whose row holds from t to the owner's next row, and the daily cross-sectional ``mu``,
    ``sd`` and count of SKILL = S / (n + 5) over owners with n >= 3. ``side``: "all", or
    "buy" / "sell" (versions whose sign is a purchase / sale; catalogue variant b)."""

    def build():
        v = _vers76(p, c, h)
        if side != "all":
            v = v.filter(pl.col("sg") == (1.0 if side == "buy" else -1.0))
        tie = ["K", "c", "m"]
        d = pl.concat([
            v.select("owner_cik", pl.col("t0").alias("t"), pl.col("out").alias("do"),
                     pl.lit(1).alias("dn"), *tie),
            v.select("owner_cik", pl.col("t1").alias("t"), (-pl.col("out")).alias("do"),
                     pl.lit(-1).alias("dn"), *tie),
        ]).filter(pl.col("t") < p.T)  # fmt: skip
        d = d.sort("owner_cik", "t", "dn", *tie).with_columns(
            pl.col("do").cum_sum().over("owner_cik").alias("S"),
            pl.col("dn").cum_sum().over("owner_cik").alias("n"),
        )
        st = d.group_by("owner_cik", "t", maintain_order=True).agg(
            pl.col("S").last(), pl.col("n").last()
        )
        st = st.with_columns(pl.col("t").shift(-1).over("owner_cik").fill_null(p.T).alias("t1"))
        st = st.with_columns(pl.when(pl.col("n") == 0).then(0.0).otherwise(pl.col("S")).alias("S"))
        q = st.filter(pl.col("n") >= NMIN76)
        t0, t1 = q["t"].to_numpy(), q["t1"].to_numpy()
        sk = q["S"].to_numpy() / (q["n"].to_numpy() + SHR76)
        acc = np.zeros((3, p.T + 1))
        for i, w in enumerate((np.ones_like(sk), sk, sk * sk)):
            np.add.at(acc[i], t0, w)
            np.add.at(acc[i], t1, -w)
        n, s1, s2 = np.cumsum(acc, axis=1)[:, : p.T]
        with np.errstate(invalid="ignore", divide="ignore"):
            mu = np.where(n >= MINOWN76, s1 / n, np.nan)
            sd = np.sqrt(np.maximum(s2 / n - mu * mu, 0.0))
            sd = np.where(sd > 0, sd, np.nan)
        return st.select("owner_cik", "t", "S", "n").sort("t"), mu, sd, n

    return c.get(f"r2in76_skill{h}_{side}", build)


def _ev76(p, c: Ctx, h: int = H76, bs: bool = False) -> pl.DataFrame:
    """``_od76``'s owner-days with the owner's record at K: ``n`` (usable versions), ``sk``
    (SKILL) and ``sz`` (its z-score among owners with n >= 3; NaN when n < 3). ``bs``: purchases
    scored on the purchase record and sales on the sale record (catalogue variant b)."""

    def look(ev, side):
        st, mu, sd, _ = _skill76(p, c, h, side)
        j = (
            ev.with_row_index("i")
            .sort("r")
            .join_asof(st, left_on="r", right_on="t", by="owner_cik", strategy="backward")
            .sort("i")
        )
        n = j["n"].fill_null(0).to_numpy()
        sk = j["S"].fill_null(0.0).to_numpy() / (n + SHR76)
        r = j["r"].to_numpy()
        with np.errstate(invalid="ignore"):
            sz = np.where(n >= NMIN76, (sk - mu[r]) / sd[r], np.nan)
        return n, sk, sz

    def build():
        ev = _od76(p, c)
        if not bs:
            n, sk, sz = look(ev, "all")
        else:
            n, sk, sz = (np.empty(ev.height) for _ in range(3))
            for side, sv in (("buy", 1), ("sell", -1)):
                m = (ev["s"] == sv).to_numpy()
                n[m], sk[m], sz[m] = look(ev.filter(pl.Series(m)), side)
        return ev.with_columns(pl.Series("n", n), pl.Series("sk", sk), pl.Series("sz", sz))

    return c.get(f"r2in76_ev{h}_{int(bs)}", build)


def _x76(ev: pl.DataFrame, form: str = "cat", sized: bool = True) -> np.ndarray:
    """x per owner-day. ``form`` "cat": sign max(SZ, 0) (owners with n < 3: 0); "neg": sign
    max(-SZ, 0) (the negative-skill sleeve); "lin": sign clip(SZ, -3, 3); "unk": "cat" with
    unknown owners at the average weight 0.4; "rec": sign where n >= 3 (a record, any skill);
    "unw": sign for every owner-day; "hi": sign where SZ > 1. Times ``size`` when ``sized``."""
    s = ev["s"].to_numpy().astype(np.float64)
    sz = ev["sz"].to_numpy()
    known = np.isfinite(sz)
    z = np.where(known, sz, 0.0)
    w = {
        "cat": np.maximum(z, 0.0),
        "neg": np.maximum(-z, 0.0),
        "lin": np.clip(z, -3.0, 3.0),
        "unk": np.where(known, np.maximum(z, 0.0), AVG76),
        "rec": known.astype(np.float64),
        "unw": np.ones(len(s)),
        "hi": (z > 1.0).astype(np.float64),
    }[form]
    x = s * w
    return x * ev["size"].to_numpy() if sized else x


def _sc76(p, c: Ctx, form: str = "cat", h: int = H76, d: int = D76, side: int = 0,
          bs: bool = False, sized: bool = True) -> np.ndarray:  # fmt: skip
    """DEC(x, d) over the owner-days (``side`` +1 purchases only, -1 sales only, 0 both)."""
    ev = _ev76(p, c, h, bs)
    if side:
        ev = ev.filter(pl.col("s") == side)
    return _dec(p, c, ev, _x76(ev, form, sized), d)


_N76 = "r2_in76_owner_skill"
_DESC76 = (
    "IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases "
    "and sales of at least $10,000 by officers and directors (people), first trade at most 63 "
    "sessions before K; the owner's record: owner x company x month events (sign of the net "
    "value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable "
    "from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its "
    "z-score over owners with n >= 3 usable events"
)
_CAT76 = "; x = sign x max(SZ, 0) x size (LB(dpV) for purchases, 0.5 + frac_sold for sales)"


@alpha(_N76, FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_main(p, c):
    return _sc76(p, c)


@alpha(f"{_N76}__h21", FAMILY, "IN76", _DESC76 + ", h = 21 (variant a)" + _CAT76
       + "; score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_h21(p, c):
    return _sc76(p, c, h=21)


@alpha(f"{_N76}__h126", FAMILY, "IN76", _DESC76 + ", h = 126 (variant a)" + _CAT76
       + "; score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_h126(p, c):
    return _sc76(p, c, h=126)


@alpha(f"{_N76}__bs", FAMILY, "IN76", _DESC76 + ", h = 63; purchases scored on the purchase "
       "record, sales on the sale record (variant b)" + _CAT76 + "; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_bs(p, c):
    return _sc76(p, c, bs=True)


@alpha(f"{_N76}__unk", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; owners with fewer "
       "than 3 usable events at the average weight 0.4 instead of 0 (variant c); score "
       "DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_unk(p, c):
    return _sc76(p, c, form="unk")


@alpha(f"{_N76}__ctrl_neg", FAMILY, "IN76", _DESC76 + ", h = 63; doubt-test control, the "
       "negative-skill sleeve (variant d): x = sign x max(-SZ, 0) x size; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_ctrl_neg(p, c):
    return _sc76(p, c, form="neg")


@alpha(f"{_N76}__ctrl_unw", FAMILY, "IN76", _DESC76 + ", h = 63; doubt-test control, the same "
       "owner-days unweighted: x = sign x size for every owner-day; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_ctrl_unw(p, c):
    return _sc76(p, c, form="unw")


@alpha(f"{_N76}__ctrl_rec", FAMILY, "IN76", _DESC76 + ", h = 63; control: x = sign x size "
       "for owners with a record (n >= 3), whatever its skill; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_ctrl_rec(p, c):
    return _sc76(p, c, form="rec")


@alpha(
    f"{_N76}__lin",
    FAMILY,
    "IN76",
    _DESC76 + ", h = 63; x = sign x clip(SZ, -3, 3) x size "
    "(owners with a bad record traded against); score DEC(x, 60)",
    horizon="1-3m",
)
def in76_lin(p, c):
    return _sc76(p, c, form="lin")


@alpha(f"{_N76}__z", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; score DEC(x, 60), "
       "winsorised z transform (the skill weights size the bet)", horizon="1-3m",
       transform="z")  # fmt: skip
def in76_z(p, c):
    return _sc76(p, c)


@alpha(f"{_N76}__hi", FAMILY, "IN76", _DESC76 + ", h = 63; x = sign x size where SZ > 1 (the "
       "best records only); score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_hi(p, c):
    return _sc76(p, c, form="hi")


@alpha(f"{_N76}__buy", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; purchases only; "
       "score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_buy(p, c):
    return _sc76(p, c, side=1)


@alpha(f"{_N76}__sell", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; sales only; score "
       "DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_sell(p, c):
    return _sc76(p, c, side=-1)


@alpha(f"{_N76}__d30", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; score DEC(x, 30) "
       "(short hold)", horizon="1-3m")  # fmt: skip
def in76_d30(p, c):
    return _sc76(p, c, d=30)


@alpha(f"{_N76}__d120", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; score DEC(x, 120) "
       "(long hold)", horizon="3-12m")  # fmt: skip
def in76_d120(p, c):
    return _sc76(p, c, d=120)


@alpha(f"{_N76}__mkt", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + "; score DEC(x, 60); "
       "market + style neutral (insiders' records are not an industry story)",
       horizon="1-3m", neutral="market+style")  # fmt: skip
def in76_mkt(p, c):
    return _sc76(p, c)


# IN76 batch 3, added after batches 1-2: the skill is in the sales (purchases' records do not
# persist), so the sale sleeve gets its own forms and its own unweighted control.
_SELL76 = "; sales only"


@alpha(f"{_N76}__h252", FAMILY, "IN76", _DESC76 + ", h = 252 (variant a, one step past 126)"
       + _CAT76 + "; score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_h252(p, c):
    return _sc76(p, c, h=252)


@alpha(f"{_N76}__lin_h126", FAMILY, "IN76", _DESC76 + ", h = 126; x = sign x clip(SZ, -3, 3) x "
       "size; score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_lin_h126(p, c):
    return _sc76(p, c, form="lin", h=126)


@alpha(f"{_N76}__sell_h126", FAMILY, "IN76", _DESC76 + ", h = 126" + _CAT76 + _SELL76
       + "; score DEC(x, 60)", horizon="1-3m")  # fmt: skip
def in76_sell_h126(p, c):
    return _sc76(p, c, h=126, side=-1)


@alpha(f"{_N76}__sell_lin", FAMILY, "IN76", _DESC76 + ", h = 63; x = sign x clip(SZ, -3, 3) x "
       "size" + _SELL76 + " (a sale by an owner with a bad record is a buy); score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_sell_lin(p, c):
    return _sc76(p, c, form="lin", side=-1)


@alpha(f"{_N76}__sell_unk", FAMILY, "IN76", _DESC76 + ", h = 63" + _CAT76 + _SELL76 + "; "
       "owners with fewer than 3 usable events at the average weight 0.4; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_sell_unk(p, c):
    return _sc76(p, c, form="unk", side=-1)


@alpha(f"{_N76}__ctrl_unw_sell", FAMILY, "IN76", _DESC76 + ", h = 63; doubt-test control for "
       "the sale sleeve: x = -(0.5 + frac_sold) for every sale, unweighted; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_ctrl_unw_sell(p, c):
    return _sc76(p, c, form="unw", side=-1)


@alpha(f"{_N76}__ctrl_neg_sell", FAMILY, "IN76", _DESC76 + ", h = 63; doubt-test control for "
       "the sale sleeve: x = sign x max(-SZ, 0) x size" + _SELL76 + "; score DEC(x, 60)",
       horizon="1-3m")  # fmt: skip
def in76_ctrl_neg_sell(p, c):
    return _sc76(p, c, form="neg", side=-1)


# =========================================================================== IN80 dual_insider_relative
# IN80 ``dual_insider_relative``: a person who is an insider at two companies knows both. If they
# sell one and hold or buy the other, the difference is a ranking by someone with inside
# knowledge of each; what they do not sell is information too.
# - Owners: officers and directors who are people (catalogue I4's ROSTER, IN27's interval rule:
#   a Form 3/4/5 counts from its K for 400 calendar days or until the owner's next filing at the
#   issuer; none after a "no longer subject to Section 16" filing). ``off`` = the latest filing
#   says officer (else an outside director). The same reporting-owner CIK at several issuers is
#   one person. Issuers are the universe's lines (``c.univ``: one line per company) at t.
# - Owner-days (catalogue I3, I5): IN1's discretionary purchase lines (``_buy_lines``) and XS21's
#   discretionary sale lines (``cross_source._sell_lines21``), priced within +-20% of the close
#   of the trade session (or of K-1), trade date at most 63 sessions before K; no value floor.
#   ``net`` = dpV - dsV per (column, owner, K).
# - a(o, i, t) = (sum of net over K in (t - W, t]) / max(STAKEV(o, i, t), $50,000), clipped to
#   +-1; 0 where the owner has no owner-day at i in the window. STAKEV = STAKE (IN27/IN32's
#   accounts: the latest shares_after per account known at t, 400-day staleness, split basis)
#   x the close of t-1; $50,000 where STAKE is missing.
# - For owners with >= 2 universe issuers on their roster at t and at least one issuer with an
#   owner-day in the window: rel(o, i) = a(o, i) - the mean of a(o, j) over their other
#   issuers. Score = sum over owners of rel; names without such an owner score 0; a session with
#   fewer than 20 names with a score is NaN for every name (catalogue I7).
# Timing table (row t traded at the close of t):
#   roster filings, trade lines and stake reports count from their own K (known by 15:30; a late
#   Form 4/5 counts from its K, never from its trade date); the owner's issuer set at t is the
#   roster as known at t; prices: the band uses the close of the trade session or K-1, STAKEV
#   the close of t-1; c.univ and c.sic at t (rebalance and SIC as known).
# Look-back: owner-days W - 1 <= 125 sessions back, each reading a trade date at most 63
# sessions earlier; roster filings and stake reports 400 calendar days (about 276 sessions)
# back, a stake report's split basis 21 sessions more: at most 297 sessions.
# Report: docs/alpha_research/reports/insider_trades/IN80.md.

W80 = 63  # window of owner-days, sessions
FLOOR80 = 50_000.0  # a = net / max(STAKEV, $50,000)
STALE80 = 63  # sessions from a line's trade date to its K at most
SGN80 = 10_000.0  # variant (b): |net| of at least $10,000 counts as a trade
CHUNK80 = 2_000_000  # daily rows expanded per block of owners (memory)


def _roster_lines80(owners: list) -> pl.DataFrame:
    """IN2's ``_roster_lines`` restricted to ``owners`` (owner CIKs), read lazily so that only
    their filings are loaded (memory): ``security_id``, ``owner_cik``, ``known``, ``off``,
    ``nsub``."""
    from veyra.sec import insider as INS

    o = (
        pl.scan_parquet(INS.OWNERS_PATH)
        .filter(
            pl.col("in_universe"),
            pl.col("known") <= LAST_KNOWN,
            pl.col("owner_cik").is_in(owners),
        )  # fmt: skip
        .filter(_person_inside(pl.col("is_officer"), pl.col("is_director")))
        .select(
            "accn",
            "issuer_cik",
            "owner_cik",
            "known",
            pl.col("is_officer").fill_null(False).alias("off"),
        )  # fmt: skip
        .collect(engine="streaming")
    )
    ns = [
        pl.scan_parquet(path)
        .filter(
            pl.col("in_universe"),
            pl.col("known") <= LAST_KNOWN,
            pl.col("not_subject_sec16"),
        )  # fmt: skip
        .select("accn")
        .unique()
        .collect(engine="streaming")
        for path in (INS.TRADES_PATH, INS.HOLDINGS_PATH)
    ]
    nsub = pl.concat(ns).unique().with_columns(pl.lit(True).alias("nsub"))
    o = o.join(nsub, on="accn", how="left").with_columns(pl.col("nsub").fill_null(False))
    o = o.select("issuer_cik", "owner_cik", "known", "off", "nsub")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(o, "issuer_cik").select(
        "security_id", "owner_cik", "known", "off", "nsub"
    )


def _stake_lines80(owners: list) -> pl.DataFrame:
    """IN27's ``_stake_lines27`` (catalogue I6's stake reports, non-derivative common stock)
    restricted to ``owners``, read lazily so that only their lines are loaded (memory)."""
    from veyra.sec import insider as INS

    title = pl.col("security_title").fill_null("").str.to_lowercase()
    common = title.str.contains(_COMMON27) & ~title.str.contains(_NOTCOMMON27)
    keep = [
        pl.col("owner_cik").is_in(owners), pl.col("in_universe"), ~pl.col("amendment"),
        pl.col("known") <= LAST_KNOWN, common, ~pl.col("derivative"),
        pl.col("shares_after").is_not_null(), pl.col("shares_after") >= 0,
        _person_inside(pl.col("is_officer"), pl.col("is_director")),
    ]  # fmt: skip
    nat = pl.col("nature").fill_null("").str.to_lowercase().str.replace_all(r"[^a-z0-9]", "")
    acct = pl.when(pl.col("ownership") == "I").then(pl.lit("I") + nat).otherwise(pl.lit("D"))
    cols = ["issuer_cik", "owner_cik", "known", "accepted", "accn", "line_sk", "d", "acct",
            "shares_after"]  # fmt: skip
    t = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(
            *keep,
            pl.col("form").is_in(["4", "5"]),
            pl.col("trans_date").is_not_null(),
            pl.col("trans_date") <= pl.col("filed"),
            pl.col("trans_date") >= pl.col("filed") - pl.duration(days=1100),
        )  # fmt: skip
        .with_columns(pl.col("trans_date").alias("d"), acct.alias("acct"))
        .select(cols)
    )
    h = (
        pl.scan_parquet(INS.HOLDINGS_PATH)
        .filter(*keep, pl.col("form").is_in(["3", "4", "5"]))
        .with_columns(
            pl.min_horizontal(pl.col("period").fill_null(pl.col("known")), pl.col("known")).alias(
                "d"
            ),
            acct.alias("acct"),
        )  # fmt: skip
        .select(cols)
    )
    k = ["issuer_cik", "owner_cik", "acct", "known"]
    f = (
        pl.concat([t, h])
        .collect(engine="streaming")
        .sort(k + ["accepted", "accn", "d", "line_sk"])
        .group_by(k, maintain_order=True)
        .agg(pl.col("d").last(), pl.col("shares_after").last().alias("sa"))
    )
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(f.rename({"d": "trans_date"}), "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "acct", "sa"
    )


def _stake_acct80(p, c: Ctx, owners: list) -> pl.DataFrame:
    """IN32's ``_stake_acct32`` on ``_stake_lines80(owners)``: account intervals (``c``,
    ``owner_cik``, ``acct``, ``sr``, ``se``, ``v``) sorted by ``sr``."""
    f = _stake_lines80(owners)
    col, rk, rd = _cols_rows(p, f)
    ok = (col >= 0) & (rk < p.T)
    f, col, rk, rd = f.filter(pl.Series(ok)), col[ok], rk[ok], rd[ok]
    rd = np.clip(rd, np.maximum(rk - SPLIT_LAG27, 0), rk)
    v = f["sa"].to_numpy() / _scum27(p, c)[np.minimum(rd, p.T - 1), col]
    x = _stop27(p, f["known"], STAKE_DAYS27)
    g = (
        f.select("owner_cik", "acct", "known")
        .with_columns(
            pl.Series("c", col), pl.Series("r", rk), pl.Series("x", x), pl.Series("v", v)
        )  # fmt: skip
        .sort("c", "owner_cik", "acct", "r", "known", maintain_order=True)
        .group_by("c", "owner_cik", "acct", "r", maintain_order=True)
        .agg(pl.col("v").last(), pl.col("x").last())
    )
    nxt = pl.col("r").shift(-1).over("c", "owner_cik", "acct").fill_null(p.T)
    g = g.with_columns(pl.min_horizontal(pl.col("x"), nxt).alias("e"))
    g = g.filter(pl.col("e") > pl.col("r"))
    return g.select("c", "owner_cik", "acct", pl.col("r").alias("sr"), pl.col("e").alias("se"),
                    "v").sort("sr")  # fmt: skip


def _roster80(p, c: Ctx) -> pl.DataFrame:
    """ROSTER intervals of officers and directors who are people with an owner-day on the panel
    (``_omap80``): (``c``, ``owner_cik``, ``r``,
    ``e``, ``off``): from the K of a filing (row ``r``) to 400 days after or the owner's next
    filing at the column (``e``, exclusive), none after a "no longer subject" filing; ``off``:
    that filing says officer. Contiguous intervals with the same ``off`` are merged."""

    def build():
        ro = _roster_lines80(_omap80(p, c)["owner_cik"].to_list())
        col, rk, _ = _cols_rows(p, ro)
        stop = _stop27(p, ro["known"], ROSTER_DAYS)
        f = (
            ro.select("owner_cik", "nsub", "off")
            .with_columns(pl.Series("c", col), pl.Series("r", rk), pl.Series("x", stop))
            .filter((pl.col("c") >= 0) & (pl.col("r") < p.T))
            .group_by("c", "owner_cik", "r")
            .agg(pl.col("nsub").any(), pl.col("off").any(), pl.col("x").max())
            .sort("c", "owner_cik", "r")
        )
        nxt = pl.col("r").shift(-1).over("c", "owner_cik").fill_null(p.T)
        f = f.with_columns(pl.min_horizontal(pl.col("x"), nxt).alias("e"))
        f = f.filter(~pl.col("nsub") & (pl.col("e") > pl.col("r"))).sort("c", "owner_cik", "r")
        new = (
            (pl.col("c") != pl.col("c").shift(1))
            | (pl.col("owner_cik") != pl.col("owner_cik").shift(1))
            | (pl.col("r") != pl.col("e").shift(1))
            | (pl.col("off") != pl.col("off").shift(1))
        ).fill_null(True)
        f = f.with_columns(new.cum_sum().alias("b"))
        f = f.group_by("b", maintain_order=True).agg(
            pl.col("c").first(), pl.col("owner_cik").first(), pl.col("r").min(),
            pl.col("e").max(), pl.col("off").first(),
        )  # fmt: skip
        return f.select("c", pl.col("owner_cik").cast(pl.String), "r", "e", "off")

    return c.get("r2in80_roster", build)


def _od80(p, c: Ctx) -> pl.DataFrame:
    """Owner-days (``r`` = row of K, ``c``, ``owner_cik``) with ``dpv``, ``dsv`` and ``net`` =
    dpv - dsv: IN1's discretionary purchase lines and XS21's discretionary sale lines priced
    within +-20% of the close of the trade session (or of K-1), trade date at most 63 sessions
    before K, no value floor."""

    def build():
        from veyra.research.alphas.r2 import cross_source as CS

        parts = []
        for lines, side in ((_buy_lines(), "b"), (CS._sell_lines21(), "s")):
            col, rk, rtd = _cols_rows(p, lines)
            ok = (col >= 0) & (rk >= 1) & (rk < p.T) & (rk - rtd <= STALE80)
            col, rk, rtd = col[ok], rk[ok], rtd[ok]
            lines = lines.filter(pl.Series(ok))
            rpx = np.minimum(rtd, rk - 1)
            good = rpx >= 0
            px = np.full(len(rk), np.nan)
            px[good] = np.asarray(p.close[rpx[good], col[good]], dtype=np.float64)
            with np.errstate(invalid="ignore", divide="ignore"):
                band = np.abs(lines["price"].to_numpy() / px - 1.0) <= 0.2
            v = lines["shares"].to_numpy() * lines["price"].to_numpy()
            parts.append(
                pl.DataFrame(
                    {"r": rk, "c": col, "owner_cik": lines["owner_cik"], "v": v, "side": side}
                ).filter(pl.Series(band))  # fmt: skip
            )
        k = ["r", "c", "owner_cik"]
        od = pl.concat(parts).group_by(k).agg(
            pl.col("v").filter(pl.col("side") == "b").sum().alias("dpv"),
            pl.col("v").filter(pl.col("side") == "s").sum().alias("dsv"),
        )  # fmt: skip
        od = od.with_columns((pl.col("dpv") - pl.col("dsv")).alias("net"))
        return od.with_columns(pl.col("owner_cik").cast(pl.String)).sort(k)

    return c.get("r2in80_od", build)


def _multi80(p, c: Ctx) -> pl.DataFrame:
    """(``owner_cik``, ``o``): ``_omap80``'s owners with two or more columns among their roster
    intervals on the panel (the only owners who can have two universe companies at some t; the
    rest are dropped before the daily rows are built, for memory: an exact filter)."""

    def build():
        m = _roster80(p, c).group_by("owner_cik").agg(pl.col("c").n_unique().alias("nc"))
        m = m.filter(pl.col("nc") >= 2).select("owner_cik")
        return _omap80(p, c).join(m, on="owner_cik").sort("o")

    return c.get("r2in80_multi", build)


def _odi80(p, c: Ctx) -> pl.DataFrame:
    """``_od80`` with ``owner_cik`` replaced by an integer code (UInt32, in the order of the
    CIK strings; ``_omap80``)."""

    def build():
        return (
            _od80(p, c)
            .join(_omap80(p, c), on="owner_cik")
            .drop("owner_cik")
            .rename({"o": "owner_cik"})
        )

    return c.get("r2in80_odi", build)


def _omap80(p, c: Ctx) -> pl.DataFrame:
    """(``owner_cik``, ``o``): an integer code per owner with an owner-day on the panel."""
    return c.get(
        "r2in80_omap",
        lambda: _od80(p, c).select("owner_cik").unique().sort("owner_cik").with_row_index("o"),
    )


def _ad80(p, c: Ctx, w: int = W80) -> pl.DataFrame:
    """Daily rows (``t``, ``c``, ``owner_cik``: ``_omap80``'s integer code) for every universe
    issuer on the roster of an owner who, at t, has >= 2 universe issuers on the roster and an
    owner-day at one of them with K in (t - w, t]: ``off``, ``net`` (sum over the owner-days at
    this issuer in the window), ``k`` (their number), ``stk`` (STAKEV at t, NaN where STAKE is
    missing) and ``a`` = clip(net / max(STAKEV, $50,000), -1, 1), 0 where k == 0. Owners with
    fewer issuers or no owner-day there are dropped here (every score needs both)."""

    def build():
        od = _odi80(p, c)
        if od.height == 0:  # no owner-day on this panel (the gate's synthetic ids)
            sch = {"t": pl.Int64, "c": pl.Int64, "owner_cik": pl.UInt32, "off": pl.Boolean}
            sch |= {"net": pl.Float64, "k": pl.Int64, "stk": pl.Float64, "a": pl.Float64}
            return pl.DataFrame(schema=sch)
        om = _multi80(p, c)
        od = od.filter(pl.col("owner_cik").is_in(om["o"].implode()))
        ro = _roster80(p, c).join(om, on="owner_cik").drop("owner_cik").rename({"o": "owner_cik"})
        f = od.select("owner_cik", "r").unique().sort("owner_cik", "r")
        gap = pl.col("r").diff().over("owner_cik")
        f = f.with_columns((gap.is_null() | (gap >= w)).cum_sum().alias("b"))
        sp = f.group_by("b").agg(
            pl.col("owner_cik").first(), pl.col("r").min().alias("s"),
            (pl.col("r").max() + w).alias("x"),
        )  # fmt: skip
        j = ro.join(sp.drop("b"), on="owner_cik").with_columns(
            pl.max_horizontal("r", "s").alias("a0"),
            pl.min_horizontal("e", "x", pl.lit(p.T)).alias("a1"),
        )  # fmt: skip
        j = j.filter(pl.col("a1") > pl.col("a0")).sort("owner_cik", "c", "a0")
        del f, sp, ro
        # expand to daily rows in blocks of whole owners (memory)
        g2 = ["owner_cik", "t"]
        a0, a1 = j["a0"].to_numpy(), j["a1"].to_numpy()
        n = a1 - a0
        own = j["owner_cik"].to_numpy()
        first = np.flatnonzero(np.r_[True, own[1:] != own[:-1]])
        cum = np.cumsum(n)[first - 1].astype(np.int64)
        cum[0] = 0
        cuts = first[np.r_[0, np.flatnonzero(np.diff(cum // CHUNK80)) + 1]].tolist() + [len(n)]
        univ = np.asarray(c.univ, dtype=bool)
        jc, joff = j["c"].to_numpy().astype(np.int32), j["off"].to_numpy()
        parts = []
        for lo, hi in zip(cuts[:-1], cuts[1:], strict=True):
            nn = n[lo:hi]
            idx = np.repeat(np.arange(lo, hi, dtype=np.int32), nn)
            t = (np.arange(nn.sum()) - np.repeat(np.cumsum(nn) - nn, nn)).astype(np.int32)
            t += a0[idx].astype(np.int32)
            cc = jc[idx]
            keep = univ[t, cc]
            idx, t, cc = idx[keep], t[keep], cc[keep]
            parts.append(
                pl.DataFrame({"t": t, "c": cc, "owner_cik": own[idx], "off": joff[idx]}).filter(
                    pl.len().over(g2) >= 2
                )
            )
        del j
        d = (
            pl.concat(parts)
            .with_columns(pl.col("t").cast(pl.Int64), pl.col("c").cast(pl.Int64))
            .sort("t")
        )
        del parts
        # window sums of net and counts by running sums at t and t - w
        k = ["c", "owner_cik"]
        g = (
            od.sort(k + ["r"])
            .with_columns(
                pl.col("net").cum_sum().over(k).alias("cn"),
                pl.int_range(1, pl.len() + 1).over(k).alias("ck"),
            )
            .select(k + ["r", "cn", "ck"])
            .sort("r")
        )  # fmt: skip
        d = d.with_columns((pl.col("t") - w).alias("tw"))
        d = d.join_asof(g, left_on="t", right_on="r", by=k, strategy="backward").drop("r")
        d = d.sort("tw").join_asof(
            g.rename({"cn": "cn0", "ck": "ck0"}), left_on="tw", right_on="r", by=k,
            strategy="backward",
        ).drop("r")  # fmt: skip
        d = (
            d.with_columns(
                (pl.col("cn").fill_null(0.0) - pl.col("cn0").fill_null(0.0)).alias("net"),
                (pl.col("ck").fill_null(0) - pl.col("ck0").fill_null(0)).alias("k"),
            )
            .with_columns(pl.when(pl.col("k") > 0).then(pl.col("net")).otherwise(0.0).alias("net"))
            .select("t", "c", "owner_cik", "off", "net", "k")
            .filter((pl.col("k") > 0).any().over(g2))
        )  # fmt: skip
        # STAKEV at t (traded issuers only: a is 0 elsewhere)
        q = d.filter(pl.col("k") > 0).select("c", "owner_cik", "t")
        st = _stake_acct80(p, c, om["owner_cik"].to_list()).join(om, on="owner_cik")
        st = st.drop("owner_cik")
        st = st.rename({"o": "owner_cik"}).sort("sr")
        sk = _stake_at32(st, q, "t")
        del st, q
        tt, sc = sk["t"].to_numpy(), sk["c"].to_numpy()
        r1 = np.maximum(tt - 1, 0)
        pv = _scum27(p, c)[r1, sc] * np.asarray(p.close[r1, sc], dtype=np.float64)
        sk = sk.with_columns(pl.Series("stk", sk["stk"].to_numpy() * np.where(tt >= 1, pv, np.nan)))
        d = d.join(sk, on=["c", "owner_cik", "t"], how="left")
        stk = d["stk"].fill_null(np.nan).to_numpy()
        with np.errstate(invalid="ignore"):
            den = np.where(np.isfinite(stk) & (stk > FLOOR80), stk, FLOOR80)
        a = np.clip(d["net"].to_numpy() / den, -1.0, 1.0)
        a = np.where(d["k"].to_numpy() > 0, a, 0.0)
        return d.with_columns(pl.Series("stk", stk), pl.Series("a", a)).sort("t", "owner_cik", "c")

    return c.get(f"r2in80_ad{w}", build)


def _rel80(p, c: Ctx, w: int = W80, pair: str = "all", who: str = "all",
           sgn: bool = False) -> pl.DataFrame:  # fmt: skip
    """``_ad80``'s rows of owners with >= 2 universe issuers and a traded issuer at t, with
    ``rel`` = a - the mean of a over the owner's other issuers and ``tr`` (an owner-day at this
    issuer in the window). ``pair``: "all"; "same" (other issuers in the same 2-digit SIC
    only); "diff" (other issuers in another SIC only). ``who``: "all", or "offdir" (owners who
    are an officer at one issuer and an outside director at another at t). ``sgn``: a = the
    sign of net, where |net| >= $10,000 (smaller nets count as no trade)."""
    d = _ad80(p, c, w)
    if sgn:
        tr = (d["k"] > 0) & (d["net"].abs() >= SGN80)
        d = d.with_columns(
            pl.Series("tr", tr), pl.when(tr).then(pl.col("net").sign()).otherwise(0.0).alias("a")
        )  # fmt: skip
    else:
        d = d.with_columns((pl.col("k") > 0).alias("tr"))
    g = ["owner_cik", "t"]
    d = d.with_columns(
        pl.len().over(g).alias("n"), pl.col("a").sum().over(g).alias("A"),
        pl.col("tr").sum().over(g).alias("ntr"), pl.col("off").sum().over(g).alias("noff"),
    ).filter((pl.col("n") >= 2) & (pl.col("ntr") >= 1))  # fmt: skip
    if who == "offdir":
        d = d.filter((pl.col("noff") >= 1) & (pl.col("noff") < pl.col("n")))
    if pair == "all":
        return d.with_columns(
            (pl.col("a") - (pl.col("A") - pl.col("a")) / (pl.col("n") - 1)).alias("rel")
        )
    sic = np.asarray(c.sic)[d["t"].to_numpy(), d["c"].to_numpy()]
    gs = g + ["sic"]
    d = d.with_columns(pl.Series("sic", sic)).with_columns(
        pl.len().over(gs).alias("ns"), pl.col("a").sum().over(gs).alias("As"),
        pl.col("tr").sum().over(gs).alias("ntrs"),
    )  # fmt: skip
    if pair == "same":
        d = d.filter((pl.col("sic") >= 0) & (pl.col("ns") >= 2) & (pl.col("ntrs") >= 1))
        rel = pl.col("a") - (pl.col("As") - pl.col("a")) / (pl.col("ns") - 1)
    else:
        nd = pl.col("n") - pl.col("ns")
        d = d.filter((pl.col("sic") >= 0) & (nd >= 1)
                     & (pl.col("tr") | (pl.col("ntr") - pl.col("ntrs") >= 1)))  # fmt: skip
        rel = pl.col("a") - (pl.col("A") - pl.col("As")) / nd
    return d.with_columns(rel.alias("rel"))


def _sc80(p, c: Ctx, w: int = W80, form: str = "rel", pair: str = "all", who: str = "all",
          sgn: bool = False, live: bool = False) -> np.ndarray:  # fmt: skip
    """Score: the sum over owners of ``form`` per (t, issuer): "rel" (catalogue); "traded"
    (rel on the issuers the owner traded only); "notsold" (rel on the issuers they did not trade:
    minus the mean of their other issuers' a); "own" (the owner's own a, traded issuers only,
    no comparison). 0 for names without a term; NaN on sessions with fewer than 20 names with
    one, and for every name without one when ``live``."""
    d = _rel80(p, c, w, pair, who, sgn)
    if form == "traded":
        d = d.filter(pl.col("tr"))
    elif form == "notsold":
        d = d.filter(~pl.col("tr"))
    x = (d["a"] if form == "own" else d["rel"]).to_numpy().astype(np.float64)
    if form == "own":
        m = d["tr"].to_numpy()
        d, x = d.filter(pl.Series(m)), x[m]
    t, cc = d["t"].to_numpy(), d["c"].to_numpy()
    out = np.zeros((p.T, p.N), dtype=np.float64)
    np.add.at(out, (t, cc), x)
    on = np.zeros((p.T, p.N), dtype=bool)
    on[t, cc] = True
    out = _thin(c, out.astype(np.float32), on)
    if live:
        out[~on] = np.nan
    return out


_N80 = "r2_in80_dual_insider_relative"
_DESC80 = (
    "IN80: one person, several companies: which one do they favour? Officers and directors "
    "(people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, "
    "i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W "
    "sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade "
    "there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for "
    "owners with a trade at one of them in the window"
)
_CAT80 = "; score = sum of rel over owners (0 for names without one)"


@alpha(_N80, FAMILY, "IN80", _DESC80 + ", W = 63" + _CAT80, horizon="1-3m")
def in80_main(p, c):
    return _sc80(p, c)


@alpha(_N80 + "__w126", FAMILY, "IN80", _DESC80 + ", W = 126" + _CAT80, horizon="1-3m")
def in80_w126(p, c):
    return _sc80(p, c, w=126)


@alpha(_N80 + "__w21", FAMILY, "IN80", _DESC80 + ", W = 21 (short hold)" + _CAT80,
       horizon="1-3m")  # fmt: skip
def in80_w21(p, c):
    return _sc80(p, c, w=21)


@alpha(_N80 + "__sgn", FAMILY, "IN80", _DESC80 + ", W = 63; a = sign of the net value where "
       "it is at least $10,000 (variant b)" + _CAT80, horizon="1-3m")  # fmt: skip
def in80_sgn(p, c):
    return _sc80(p, c, sgn=True)


@alpha(_N80 + "__same", FAMILY, "IN80", _DESC80 + ", W = 63; the other companies in the same "
       "2-digit SIC only (variant c)" + _CAT80, horizon="1-3m")  # fmt: skip
def in80_same(p, c):
    return _sc80(p, c, pair="same")


@alpha(_N80 + "__diff", FAMILY, "IN80", _DESC80 + ", W = 63; the other companies in another "
       "2-digit SIC only (variant c)" + _CAT80, horizon="1-3m")  # fmt: skip
def in80_diff(p, c):
    return _sc80(p, c, pair="diff")


@alpha(_N80 + "__offdir", FAMILY, "IN80", _DESC80 + ", W = 63; only owners who are an officer "
       "at one company and an outside director at another (variant d)" + _CAT80,
       horizon="1-3m")  # fmt: skip
def in80_offdir(p, c):
    return _sc80(p, c, who="offdir")


@alpha(_N80 + "__z", FAMILY, "IN80", _DESC80 + ", W = 63" + _CAT80 + "; z transform",
       horizon="1-3m", transform="z")  # fmt: skip
def in80_z(p, c):
    return _sc80(p, c)


@alpha(_N80 + "__live", FAMILY, "IN80", _DESC80 + ", W = 63" + _CAT80.replace(
       "0 for names without one", "no position for names without one"), horizon="1-3m")  # fmt: skip
def in80_live(p, c):
    return _sc80(p, c, live=True)


@alpha(_N80 + "__mkt", FAMILY, "IN80", _DESC80 + ", W = 63" + _CAT80 + "; market + style "
       "neutral (the comparison runs across industries)", neutral="market+style",
       horizon="1-3m")  # fmt: skip
def in80_mkt(p, c):
    return _sc80(p, c)


@alpha(_N80 + "__notsold", FAMILY, "IN80", _DESC80 + ", W = 63; the not-traded leg only: on "
       "companies where the owner did not trade, rel = -(the mean a of their other companies); "
       "score = its sum over owners (doubt test)", horizon="1-3m")  # fmt: skip
def in80_notsold(p, c):
    return _sc80(p, c, form="notsold")


@alpha(_N80 + "__traded", FAMILY, "IN80", _DESC80 + ", W = 63; the traded leg only: rel on the "
       "companies where the owner traded; score = its sum over owners (doubt test)",
       horizon="1-3m")  # fmt: skip
def in80_traded(p, c):
    return _sc80(p, c, form="traded")


@alpha(_N80 + "__ctrl_own", FAMILY, "IN80", _DESC80 + ", W = 63; control: the owner's own a on "
       "the companies they traded, no comparison; score = its sum over owners",
       horizon="1-3m")  # fmt: skip
def in80_ctrl_own(p, c):
    return _sc80(p, c, form="own")


# IN80 batch 3 (after batches 1-2): the not-traded leg carries the result and the traded leg
# loses, so the not-traded leg gets its own forms, its sides and characteristic controls (does
# any company of a trading multi-company insider do as well, whatever the trade?).


def _ns80(p, c: Ctx, w: int = W80, sel: str = "all", x: str = "rel", sgn: bool = False,
          rows: str = "ns") -> np.ndarray:  # fmt: skip
    """Score over the rows of ``_rel80`` (``rows`` "ns": the companies the owner did not trade;
    "all": every company of an active owner). ``sel``: "all"; "sell" (rel > 0 there: the owner
    is a net seller elsewhere); "buy" (rel < 0: a net buyer elsewhere). ``x``: "rel", or "one"
    (+1 per owner: a characteristic control). Summed over owners; 0 for names without a term;
    NaN on sessions with fewer than 20 names with one."""
    d = _rel80(p, c, w, sgn=sgn)
    if rows == "ns":
        d = d.filter(~pl.col("tr"))
    if sel == "sell":
        d = d.filter(pl.col("rel") > 0)
    elif sel == "buy":
        d = d.filter(pl.col("rel") < 0)
    v = np.ones(d.height) if x == "one" else d["rel"].to_numpy().astype(np.float64)
    t, cc = d["t"].to_numpy(), d["c"].to_numpy()
    out = np.zeros((p.T, p.N), dtype=np.float64)
    np.add.at(out, (t, cc), v)
    on = np.zeros((p.T, p.N), dtype=bool)
    on[t, cc] = True
    return _thin(c, out.astype(np.float32), on)


_NS80 = (
    ", W = {w}; the not-traded leg: on companies where the owner did not trade, rel = -(the "
    "mean a of their other companies)"
)


@alpha(_N80 + "__ns_sell", FAMILY, "IN80", _DESC80 + _NS80.format(w=63) + ", where the owner is a "
       "net seller elsewhere (rel > 0); score = its sum over owners", horizon="1-3m")  # fmt: skip
def in80_ns_sell(p, c):
    return _ns80(p, c, sel="sell")


@alpha(_N80 + "__ns_buy", FAMILY, "IN80", _DESC80 + _NS80.format(w=63) + ", where the owner is a "
       "net buyer elsewhere (rel < 0); score = its sum over owners", horizon="1-3m")  # fmt: skip
def in80_ns_buy(p, c):
    return _ns80(p, c, sel="buy")


@alpha(_N80 + "__ctrl_nsany", FAMILY, "IN80", _DESC80 + ", W = 63; control: +1 per owner on "
       "every company where an active owner did not trade, whatever they did elsewhere",
       horizon="1-3m")  # fmt: skip
def in80_ctrl_nsany(p, c):
    return _ns80(p, c, x="one")


@alpha(_N80 + "__ctrl_any", FAMILY, "IN80", _DESC80 + ", W = 63; control: +1 per owner on every "
       "company of an active owner, traded or not", horizon="1-3m")  # fmt: skip
def in80_ctrl_any(p, c):
    return _ns80(p, c, x="one", rows="all")


@alpha(_N80 + "__ns_w21", FAMILY, "IN80", _DESC80 + _NS80.format(w=21) + "; score = its sum over "
       "owners", horizon="1-3m")  # fmt: skip
def in80_ns_w21(p, c):
    return _ns80(p, c, w=21)


@alpha(_N80 + "__ns_w126", FAMILY, "IN80", _DESC80 + _NS80.format(w=126) + "; score = its sum "
       "over owners", horizon="1-3m")  # fmt: skip
def in80_ns_w126(p, c):
    return _ns80(p, c, w=126)


@alpha(_N80 + "__ns_sgn", FAMILY, "IN80", _DESC80 + _NS80.format(w=63) + ", a = the sign of the "
       "net value where it is at least $10,000; score = its sum over owners", horizon="1-3m")  # fmt: skip
def in80_ns_sgn(p, c):
    return _ns80(p, c, sgn=True)


@alpha(_N80 + "__ns_mkt", FAMILY, "IN80", _DESC80 + _NS80.format(w=63) + "; score = its sum over "
       "owners; market + style neutral", neutral="market+style", horizon="1-3m")  # fmt: skip
def in80_ns_mkt(p, c):
    return _ns80(p, c)


# IN80 batch 4 (after batch 3): split the comparison by side (the thesis's own case is "sells
# one, holds the other"), a pure within-person book (names with a term only), a longer window
# for the not-traded leg, and its characteristic control at W = 126.


def _side80(p, c: Ctx, w: int = W80) -> pl.DataFrame:
    """``_ad80``'s rows with the window's purchases and sales apart: ``ab`` = clip(dpV / max(
    STAKEV, $50,000), 0, 1) and ``as`` = clip(-dsV / max(STAKEV, $50,000), -1, 0), each 0 where
    the owner has no owner-day of that side at the issuer in the window; ``tb``, ``ts``: such an
    owner-day exists."""

    def build():
        d = _ad80(p, c, w)
        if d.height == 0:  # no owner-day on this panel (the gate's synthetic ids)
            e = [pl.lit(False).alias("tb"), pl.lit(False).alias("ts")]
            e += [pl.lit(0.0).alias("ab"), pl.lit(0.0).alias("as")]
            return d.select("t", "c", "owner_cik").with_columns(e)
        od = _odi80(p, c)
        k = ["c", "owner_cik"]
        g = (
            od.sort(k + ["r"])
            .with_columns(
                pl.col("dpv").cum_sum().over(k).alias("cb"),
                pl.col("dsv").cum_sum().over(k).alias("cs"),
                (pl.col("dpv") > 0).cast(pl.Int64).cum_sum().over(k).alias("kb"),
                (pl.col("dsv") > 0).cast(pl.Int64).cum_sum().over(k).alias("ks"),
            )
            .select(k + ["r", "cb", "cs", "kb", "ks"])
            .sort("r")
        )  # fmt: skip
        g0 = g.rename({"cb": "cb0", "cs": "cs0", "kb": "kb0", "ks": "ks0"})
        q = (
            d.filter(pl.col("k") > 0)
            .select("t", "c", "owner_cik", (pl.col("t") - w).alias("tw"))
            .sort("t")
            .join_asof(g, left_on="t", right_on="r", by=k, strategy="backward")
            .drop("r")
            .sort("tw")
            .join_asof(g0, left_on="tw", right_on="r", by=k, strategy="backward")
            .drop("r")
        )  # fmt: skip
        z = [pl.col(x).fill_null(0) for x in ("cb", "cs", "kb", "ks", "cb0", "cs0", "kb0", "ks0")]
        q = q.with_columns(z).select(
            "t", "c", "owner_cik", (pl.col("cb") - pl.col("cb0")).alias("dpw"),
            (pl.col("cs") - pl.col("cs0")).alias("dsw"), (pl.col("kb") - pl.col("kb0")).alias("nb"),
            (pl.col("ks") - pl.col("ks0")).alias("nsl"),
        )  # fmt: skip
        d = d.join(q, on=["t", "c", "owner_cik"], how="left").with_columns(
            pl.col("dpw").fill_null(0.0), pl.col("dsw").fill_null(0.0),
            (pl.col("nb").fill_null(0) > 0).alias("tb"), (pl.col("nsl").fill_null(0) > 0).alias("ts"),
        )  # fmt: skip
        stk = d["stk"].to_numpy()
        with np.errstate(invalid="ignore"):
            den = np.where(np.isfinite(stk) & (stk > FLOOR80), stk, FLOOR80)
        ab = np.where(d["tb"].to_numpy(), np.clip(d["dpw"].to_numpy() / den, 0.0, 1.0), 0.0)
        a_s = np.where(d["ts"].to_numpy(), np.clip(-d["dsw"].to_numpy() / den, -1.0, 0.0), 0.0)
        return d.select("t", "c", "owner_cik", "tb", "ts").with_columns(
            pl.Series("ab", ab), pl.Series("as", a_s)
        )

    return c.get(f"r2in80_side{w}", build)


def _ss80(p, c: Ctx, w: int = W80, side: str = "sell", live: bool = False) -> np.ndarray:
    """The catalogue score with a from one side only (``side`` "sell": a = clip(-dsV / max(
    STAKEV, $50,000), -1, 0); "buy": a = clip(dpV / max(STAKEV, $50,000), 0, 1)): owners with >= 2
    universe issuers and an owner-day of that side at one of them in the window; rel = a - the
    mean of a over their other issuers, summed over owners. ``live``: no position for names
    without a term (a within-person book)."""
    d = _side80(p, c, w)
    a, tr = ("as", "ts") if side == "sell" else ("ab", "tb")
    d = d.select("t", "c", "owner_cik", pl.col(a).alias("a"), pl.col(tr).alias("tr"))
    g = ["owner_cik", "t"]
    d = d.with_columns(
        pl.len().over(g).alias("n"), pl.col("a").sum().over(g).alias("A"),
        pl.col("tr").sum().over(g).alias("ntr"),
    ).filter((pl.col("n") >= 2) & (pl.col("ntr") >= 1))  # fmt: skip
    rel = (d["a"] - (d["A"] - d["a"]) / (d["n"] - 1)).to_numpy().astype(np.float64)
    t, cc = d["t"].to_numpy(), d["c"].to_numpy()
    out = np.zeros((p.T, p.N), dtype=np.float64)
    np.add.at(out, (t, cc), rel)
    on = np.zeros((p.T, p.N), dtype=bool)
    on[t, cc] = True
    out = _thin(c, out.astype(np.float32), on)
    if live:
        out[~on] = np.nan
    return out


_SIDE80 = ", W = 63; a from {s} only: a = clip({f} / max(STAKEV, $50,000)), 0 without one"


@alpha(_N80 + "__sellside", FAMILY, "IN80", _DESC80 + _SIDE80.format(s="sales", f="-dsV")
       + _CAT80, horizon="1-3m")  # fmt: skip
def in80_sellside(p, c):
    return _ss80(p, c, side="sell")


@alpha(_N80 + "__sellside_live", FAMILY, "IN80", _DESC80 + _SIDE80.format(s="sales", f="-dsV")
       + "; score = sum of rel over owners, no position for names without one (long the "
       "companies not sold against the ones sold, within the same people)", horizon="1-3m")  # fmt: skip
def in80_sellside_live(p, c):
    return _ss80(p, c, side="sell", live=True)


@alpha(_N80 + "__buyside", FAMILY, "IN80", _DESC80 + _SIDE80.format(s="purchases", f="dpV")
       + _CAT80, horizon="1-3m")  # fmt: skip
def in80_buyside(p, c):
    return _ss80(p, c, side="buy")


@alpha(_N80 + "__ns_w252", FAMILY, "IN80", _DESC80 + _NS80.format(w=252) + "; score = its sum "
       "over owners (plateau check)", horizon="3-12m")  # fmt: skip
def in80_ns_w252(p, c):
    return _ns80(p, c, w=252)


@alpha(_N80 + "__ctrl_nsany_w126", FAMILY, "IN80", _DESC80 + ", W = 126; control: +1 per owner "
       "on every company where an active owner did not trade, whatever they did elsewhere",
       horizon="1-3m")  # fmt: skip
def in80_ctrl_nsany_w126(p, c):
    return _ns80(p, c, w=126, x="one")


@alpha(_N80 + "__ns_w126_mkt", FAMILY, "IN80", _DESC80 + _NS80.format(w=126) + "; score = its "
       "sum over owners; market + style neutral", neutral="market+style", horizon="1-3m")  # fmt: skip
def in80_ns_w126_mkt(p, c):
    return _ns80(p, c, w=126)
