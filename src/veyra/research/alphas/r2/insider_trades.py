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
Only Form 4/5 lines known by 2023-12-31 are read.
"""

from __future__ import annotations

from datetime import date
from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "IN"
LAST_KNOWN = date(2023, 12, 31)  # never read filings known from 2024 on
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
    # related owners (I3): the same line reported by two owners counts once (lowest CIK)
    key = ["issuer_cik", "trans_date", "shares", "price"]
    t = t.filter(pl.col("owner_cik") == pl.col("owner_cik").min().over(key))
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
    t = t.filter(pl.col("owner_cik") == pl.col("owner_cik").min().over(key))
    t = t.select("issuer_cik", "owner_cik", "known", "trans_date", "shares", "price", "off")
    from veyra.research.alphas.dx import _ev_common as E

    return E.with_security(t, "issuer_cik").select(
        "security_id", "owner_cik", "known", "trans_date", "shares", "price", "off"
    )


@lru_cache(maxsize=1)
def _grant_lines() -> pl.DataFrame:
    """Catalogue I8's grant lines (code A, acquired, Form 4/5, no amendments, known by
    2023-12-31): ``kind`` 0 = stock award (non-derivative; counted only if its price is null or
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
    officer or director who is a person, known by 2023-12-31: ``owner_cik``, ``known``,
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
    s = s.filter(pl.col("owner_cik") == pl.col("owner_cik").min().over(key))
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
