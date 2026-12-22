"""F200 (round 4; PF31, PF6, FT34, FT26, PF17, PF35, PF28, PF34): when, and in which names, the 13:00
reversal score should be traded. Every variant is the main book of ``f200_reversal_score`` on some of its
days or names; "usual" is measured on the 60 sessions before."""

from functools import lru_cache

import numpy as np
import polars as pl

from . import MAD, Variant, demean, extremes, partial, ratio, sides
from . import _calx as C
from . import _cross as X
from . import _events as E
from . import _flow_more as F
from . import _r4night as N
from . import _r4score as S
from ._macro import vix_rank
from .f35_residual_reversion import own
from .f200_reversal_score import MOC

T = 210


def chosen(D, t=T, q=0.05, ok=None):
    """(D, N) the main book's positions at ``t``."""
    s = S.score(D, t)
    use = S.cheap(D) & ~N.news(D, t) & ~D.early[:, None]
    return -extremes(np.where(use if ok is None else use & ok, s, np.nan), q)


def paid(D, x, t, t1=390):
    """(D,) what positions ``x`` taken at ``t`` made to ``t1``, sectors out, no costs."""
    return X.spread(x, D.resid(D.ret(t, t1)))


def spy_var(D, t=T, w=60):
    """(D,) variance of SPY's 5-minute returns since the open over its mean at this clock time."""
    p = X.fwd(D.back("close", w)[:, : t // 5, [D.etf["SPY"]]])[:, :, 0]
    r = p[:, 1:] / p[:, :-1] - 1
    v = np.nanmean(r * r, axis=1)[:, None]
    from veyra.research.intraday import r3_data as RD

    return (v / RD._roll(v, w, 20))[w:, 0]


def states(D):
    """name -> (D,) sessions on which the state holds at 13:00."""
    if "_r4_states" in D.__dict__:
        return D.__dict__["_r4_states"]
    vix, var = vix_rank(D) > 0.5, spy_var(D) > 1
    r = ratio(D.resid(D.ret(0, 30)), D.vol(0, 30, resid=True))
    ten = -extremes(np.where(S.cheap(D) & ~N.news(D, 30), r, np.nan), 0.05)
    morning = X.zpast(paid(D, ten, 30, T))
    book = paid(D, chosen(D), T)
    yest = np.append(np.nan, X.zpast(book)[:-1])
    five = np.array([np.nanmean(book[max(d - 5, 0) : d]) if d >= 5 else np.nan for d in range(D.D)])
    five = X.zpast(five)
    spy = D.etf["SPY"]
    mkt = np.abs(ratio(D.ret(30, T), D.vol(30, T))[:, spy])
    z = ratio(D.resid(D.ret(0, T)), D.vol(0, T, resid=True))
    with np.errstate(invalid="ignore"):
        big = D.top(1000) & (np.abs(z) > 2)
        why = X.zpast(ratio((big & N.news(D, T)).sum(axis=1), big.sum(axis=1)))
        rep = (E.mask(D, E.releases(D)) & D.top(1000)).sum(axis=1)
        out = {"both": vix & var, "one": vix ^ var, "none": ~vix & ~var, "morning": morning < -1.5,
               "yesterday": yest < -1.5, "market": mkt > 1.5, "good": five > 0.84, "bad": five < -0.84,
               "few": why < -0.84, "many": why > 0.84, "busy": rep >= 40, "quiet": rep < 10}  # fmt: skip
    D.__dict__["_r4_states"] = out
    return out


def when(D, state, t=T, away=False):
    """The main book on the sessions of ``state``. ``away``: only names that did not report this morning,
    in industries where nobody did."""
    ok = None
    if away:
        rep = E.mask(D, E.releases(D))
        share = rep - demean(np.where(D.top(2000), rep.astype(float), np.nan), D.pre["sic2"])
        ok = ~rep & ~(np.nan_to_num(share, nan=1.0) > 0)
    return sides(D, chosen(D, t, ok=ok) * states(D)[state][:, None], t)


def styled(D, t):
    """(D, N) today's residual move over its normal size, split into the part that the day's returns to
    seven style characteristics explain, and the rest."""
    y = np.clip(ratio(D.resid(D.ret(0, t)), D.vol(0, t, resid=True)), -4, 4)
    st = X.styles(D)
    q = np.stack([np.nan_to_num(np.clip(_std(v), -3, 3)) for v in st.values()], axis=2)
    fit = np.full(y.shape, np.nan)
    for d in range(D.D):
        j = np.flatnonzero(D.top(1000)[d] & np.isfinite(y[d]))
        if j.size > 200:
            b = np.linalg.lstsq(q[d, j], y[d, j], rcond=None)[0]
            fit[d, j] = q[d, j] @ b
    return fit, y - fit


def _std(v):
    return ratio(v - np.nanmean(v, axis=1, keepdims=True), np.nanstd(v, axis=1, keepdims=True))


def style(D, what="rest", t=T, side=-1):
    """The top and bottom 5% of the unexplained part (``rest``), the style part (``style``) or their sum
    (``all``): ``side`` -1 fades it."""
    f, e = styled(D, t)
    s = {"rest": e, "style": f, "all": f + e}[what]
    ok = S.cheap(D) & ~N.news(D, t) & ~D.early[:, None]
    x = side * extremes(np.where(ok, s, np.nan), 0.05)
    return N.put(D, x, t, True) if t == N.T else sides(D, x, t)


def makers(D, part="high", t=T, z=1.5):
    """Moves over ``z`` units since the open without news, ranks 1-1000, by who made them: a fixed score
    from the round-3 table (exchange, sweep and retail volume came back, off-exchange and block volume
    stayed), each share against its own 60 sessions. The top (bottom) third of the score, faded."""
    v = F.bars(D, "volume", 0, t, 60)
    sh = {k: F.zscore(ratio(sum(F.window(D, f, 0, t, 60) for f in fs), v), 60)
          for k, fs in {"dark": ("trf",), "retail": ("rbuy", "rsell"), "sweep": ("iso_b", "iso_s"),
                        "block": ("blk_b", "blk_s")}.items()}  # fmt: skip
    q = sum(np.clip(np.nan_to_num(x), -3, 3) * w for x, w in
            ((sh["dark"], -1), (sh["retail"], 1), (sh["sweep"], 1), (sh["block"], -1)))  # fmt: skip
    s = ratio(D.resid(D.ret(0, t)), D.vol(0, t, resid=True))
    with np.errstate(invalid="ignore"):
        ok = D.top(1000) & (np.abs(s) > z * MAD) & ~N.news(D, t) & ~D.early[:, None]
    e = extremes(np.where(ok, q, np.nan), 1 / 3)
    return sides(D, np.where(e == (1 if part == "high" else -1), -np.sign(s), 0), t)


@lru_cache(maxsize=1)
def _hedge_funds() -> pl.DataFrame:
    """Per quarter end and security, the share of the dollars held by 13F filers that belongs to the big
    index managers less that of hedge fund advisers; filings public within 60 days."""
    big = pl.col("filer_name").str.contains("(?i)^(vanguard|blackrock|state street)")
    hf = pl.scan_parquet(C.SEC / "adv" / "filer_class_13f.parquet").select(
        "accession", hf=pl.col("adviser_type") == "hedge_fund").unique("accession")  # fmt: skip
    return (
        pl.scan_parquet(C.SEC / "holdings_13f.parquet")
        .filter(pl.col("period").is_between(pl.date(2011, 9, 30), pl.date(2021, 9, 30)),
                pl.col("known") <= pl.col("period").dt.offset_by("60d"),
                pl.col("put_call").is_null(), pl.col("sh_prn") == "SH", ~pl.col("suspect"),
                pl.col("security_id").is_not_null(), pl.col("amendment_type").is_null())
        .join(hf, on="accession", how="left")
        .group_by("period", "security_id")
        .agg(x=(pl.col("value").filter(big).sum() - pl.col("value").filter(pl.col("hf").fill_null(False)).sum())
             / pl.col("value").sum())
        .collect(engine="streaming").sort("period")
    )  # fmt: skip


def owners(D, third=1):
    """The main book within the third of the cheap list where index managers hold most and hedge funds
    least (``third`` 1), or the opposite third (-1), as of the last quarter end 61 days ago."""
    h, pos = _hedge_funds(), C.ids(D)
    v, last = np.full((D.D, D.N), np.nan), None
    for d in range(D.D):
        p = h.filter(pl.col("period") < (D.dates[d] - 60).astype(object))["period"].max()
        if d and p == last:
            v[d] = v[d - 1]
            continue
        last = p
        y = h.filter((pl.col("period") == p) & pl.col("security_id").is_in(list(pos)))
        v[d, [pos[i] for i in y["security_id"]]] = y["x"].to_numpy()
    k = extremes(np.where(S.cheap(D), v, np.nan), 1 / 3) == third
    return sides(D, chosen(D, q=0.05, ok=k), T)


def V(fn, **kw):
    return partial(own, fn=partial(fn, **kw))


VARIANTS = [
    Variant("PF31", "VIX and today's variance both high", V(when, state="both"), MOC),
    Variant("PF31", "one of the two", V(when, state="one"), MOC),
    Variant("PF31", "neither", V(when, state="none"), MOC),
    Variant("PF6", "the morning's fades lost: entered at 13:00", V(when, state="morning"), MOC),
    Variant("PF6", "the morning's fades lost: entered at 14:00", V(when, state="morning", t=270), MOC),
    Variant("PF6", "yesterday's book lost", V(when, state="yesterday"), MOC),
    Variant("PF6", "the market moved instead (control)", V(when, state="market"), MOC),
    Variant("FT34", "best fifth of the last five sessions' books", V(when, state="good"), MOC),
    Variant("FT34", "worst fifth (control)", V(when, state="bad"), MOC),
    Variant("FT26", "few big movers have news", V(when, state="few"), MOC),
    Variant("FT26", "many big movers have news (control)", V(when, state="many"), MOC),
    Variant("PF17", "40 or more reports this morning, uninvolved names", V(when, state="busy", away=True), MOC),
    Variant("PF17", "under 10 reports (control)", V(when, state="quiet", away=True), MOC),
    Variant("PF35", "the move without its style part, faded", V(style), MOC),
    Variant("PF35", "the style part, faded", V(style, what="style"), MOC),
    Variant("PF35", "both together, faded (control)", V(style, what="all"), MOC),
    Variant("PF35", "the style part followed, close to open", partial(style, what="style", t=N.T, side=1), N.NO),
    Variant("PF28", "moves made on exchanges, sweeps and retail, faded", V(makers), MOC),
    Variant("PF28", "moves made off exchange and in blocks, faded (control)", V(makers, part="low"), MOC),
    Variant("PF34", "mostly index funds, few hedge funds", V(owners), MOC),
    Variant("PF34", "the opposite third (control)", V(owners, third=-1), MOC),
]  # fmt: skip
