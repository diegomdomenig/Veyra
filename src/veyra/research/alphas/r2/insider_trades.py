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
