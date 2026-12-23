"""Round 6, family "falls": the first touch of a level below the previous close, and what was known of it
when it could be bought (one table of touches with labels, from which the rules of f401-f404 cut).

Two small tables of our own, in ``r6/tables`` (``python -m veyra.research.intraday.rules._falls6`` builds
them, 2012-2023):

- ``falls_news``: every article of ``r3/news.parquet`` with its class, no text: ``hard`` (the title names a
  reason, or a headline without a body that is no price note), ``price`` (lists of over three names, price
  notes, targets, option alerts) or ``body`` (an article whose title names no reason). The reason is asked for
  first: a price note that names one is hard. They enter ``D.news_keys`` as further kinds, so the look-ahead
  test cuts and scrambles them; ``D.news_count`` without ``kinds`` doesn't see them;
- ``falls_spread``: the quoted midday spread in cents of each name on the monthly sample sessions. The test
  can't see this one: :func:`cents` takes sessions strictly before the trade's.
"""

import sys
from functools import lru_cache, partial

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _events as E
from . import _flow_more, _more  # noqa: F401 - sweeps in D.flow, "+sale" in D.ev
from .f35_residual_reversion import own

OUT = R.ROOT.parent / "r6" / "tables"
CLASSES = ("hard", "price", "body")
LAST = pl.lit(config.RESEARCH_END)
REASON = (
    r"(?i)upgrad|downgrad|earnings|\bEPS\b|\brevenue|\bQ[1-4]\b|guid|\bsees\b|outlook|results|prelim|warn"
    r"|acqui|merger|takeover|\bdeal\b|offering|\bpric(es|ed|ing) \$?\d.* (shares|notes)|convertible|\bfda\b|trial"
    r"|phase [123i]|patent|contract|award|lawsuit|\bsues?\b|\bsuit\b|court|judge|ruling|probe|investigat|subpoena"
    r"|\bSEC\b|\bDOJ\b|\bFTC\b|settle|recall|resign|steps down|departure|dividend|repurchase|buyback|13d|\bstake\b"
    r"|short (seller|report)|citron|muddy waters|fraud|restat|delist|bankrupt|chapter 11|default|layoff|job cuts"
)
NOTE = (
    r"(?i)option alert|\bcalls?\b|\bputs?\b|PT |price target|maintain|reiterat|spik(es|ing)|moving (higher|lower)"
    r"|session (high|low)|to (highs?|lows?)|HOD|LOD|now (up|down) \d|trading .{0,12}(higher|lower)"
    r"|shares? (lower|higher|down|up|fall)|movers|52-week|volume"
)
DRUGS = (2833, 2834, 2835, 2836, 8731)
OIL = (1311, 1381, 1382, 1389)


# --------------------------------------------------------------------------- our own tables


def build() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    day = pl.col("session").is_between(pl.date(2012, 1, 1), LAST)
    n = pl.scan_parquet(RD.NEWS).filter(day & (pl.col("kind") == "story") & (pl.col("t") < 390))
    n = n.select("security_id", "session", "t", "ref", "n_tickers").collect()
    a = pl.scan_parquet(config.DATA_DIR / "clean" / "benzinga" / "news.parquet")
    a = a.filter(pl.col("published").dt.year().is_between(2011, config.RESEARCH_END.year))
    a = a.select(ref=pl.col("id").cast(pl.String), title="title", body="body_len")
    c, few = pl.col("title"), pl.col("n_tickers").fill_null(1) <= 3
    # an earnings calendar or a list with "earnings" in its title names nobody's reason
    reason = few & c.str.contains(REASON).fill_null(False)
    note = ~few | c.str.contains(NOTE).fill_null(False)
    x = n.lazy().join(a, on="ref", how="left").select(
        "security_id", "session", "t",
        cls=pl.when(reason).then(pl.lit("hard")).when(note).then(pl.lit("price"))
        .when(pl.col("body").fill_null(1) > 0).then(pl.lit("body")).otherwise(pl.lit("hard")),
    ).collect(engine="streaming")  # fmt: skip
    x.sort("session", "security_id", "t").write_parquet(OUT / "falls_news.parquet")
    q = pl.scan_parquet(R.QUOTES).filter(
        (pl.col("session_date") <= LAST) & pl.col("bucket").is_between(24, 59) & ~pl.col("is_etf"))  # fmt: skip
    cent = 2 * pl.col("quoted_hs_bps") * pl.col("mid_tw") / 100
    q = q.group_by("security_id", session="session_date").agg(cents=cent.median()).drop_nulls()
    q.collect(engine="streaming").sort("session", "security_id").write_parquet(
        OUT / "falls_spread.parquet")  # fmt: skip


def _add(D) -> None:
    if not D.news_keys:
        return
    f = OUT / "falls_news.parquet"
    x = pl.scan_parquet(f).filter(pl.col("session").dt.year() == D.year).collect()
    x = x.join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id"
    )
    x = x.join(pl.DataFrame({"session": D.dates, "d": np.arange(D.D)}), on="session")
    for c in CLASSES:
        y = x.filter(pl.col("cls") == c)
        cell = y["d"].to_numpy().astype(np.int64) * D.N + y["j"].to_numpy()
        D.news_keys[f"6{c}"] = np.sort(cell * RD.T_MUL + RD.T_OFF + y["t"].to_numpy())


RD.MORE.append(_add)


@lru_cache(maxsize=1)
def _samples() -> pl.DataFrame:
    return pl.read_parquet(OUT / "falls_spread.parquet")


def cents(D, d, j) -> np.ndarray:
    """The name's quoted midday spread in cents: median of its last three sample sessions **before** the
    session, at most 100 days old (NaN: none)."""
    x = pl.DataFrame({"security_id": D.ids[j].astype(str), "day": D.dates[d]}).with_row_index("i")
    u = x.select("security_id", "day").unique()
    s = u.join(_samples(), on="security_id").filter(
        (pl.col("session") < pl.col("day")) & (pl.col("session") >= pl.col("day") - pl.duration(days=100)))  # fmt: skip
    s = s.sort("session").group_by("security_id", "day").agg(pl.col("cents").tail(3).median())
    return x.join(s, on=["security_id", "day"], how="left").sort("i")["cents"].cast(
        pl.Float64).fill_null(np.nan).to_numpy()  # fmt: skip


@lru_cache(maxsize=2)
def _purchases_before(year: int) -> pl.DataFrame:
    """Last year's final purchases, as D.ev holds this year's only."""
    return pl.scan_parquet(RD.EVENTS).filter(
        (pl.col("kind") == "insider") & (pl.col("session") >= pl.date(year - 1, 11, 15))
        & (pl.col("session") < pl.date(year, 1, 1))).select("security_id", "session", "t", "value").collect()  # fmt: skip


def bought(D, d, j, t, days: int = 30, least: float = 5e4) -> np.ndarray:
    """An officer or director reported an open-market purchase in the ``days`` before, up to minute ``t``."""
    e = D.events("insider").select("d", "j", "t", "value")
    e = e.join(pl.DataFrame({"d": np.arange(D.D), "session": D.dates}), on="d").drop("d")
    p = _purchases_before(D.year).join(
        pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), on="security_id")  # fmt: skip
    e = pl.concat([e.select("j", "session", "t", "value"), p.select("j", "session", "t", "value")],
                  how="vertical_relaxed").filter(pl.col("value") >= least)  # fmt: skip
    x = pl.DataFrame({"i": np.arange(d.size), "j": j, "day": D.dates[d], "now": t})
    age = pl.col("day") - pl.col("session")
    hit = x.join(e, on="j").filter(
        (age <= pl.duration(days=days)) & ((age > pl.duration(days=0)) | ((age == pl.duration(days=0)) & (pl.col("t") <= pl.col("now")))))  # fmt: skip # noqa: E501
    out = np.zeros(d.size, bool)
    out[hit["i"].to_numpy()] = True
    return out


# --------------------------------------------------------------------------- the touches


def _touch(D, lvl, above, start, last, wait, price, near):
    """``d, j, k, t``: the first minute ``k`` of the session at or under ``lvl`` of the previous close (of the
    opening price with ``near``: in names that opened within ``near`` of it), kept if it is not before
    ``start``; ``t`` = k + 1 + ``wait``, when we decide."""
    ref, o = D.pre["ref"], D.at_open["open"]
    base = o if near else ref
    with np.errstate(invalid="ignore"):
        ok = D.top(2000) & (ref > price)
        if (
            not D.testing
        ):  # the day's low only spares reading the minutes of names that never got there
            ok &= np.fmin.reduce(np.asarray(D.b.low), axis=1) <= lvl * base
        ok &= (np.abs(o / ref - 1) <= near) if near else (o > above * ref)
        d, j = np.nonzero(ok & ~D.early[:, None])
        hit = np.asarray(D.m.low[d, j], np.float64) <= (lvl * base)[d, j][:, None]
    if near:  # the opening price is known once the auction has printed
        hit &= np.arange(390) >= D.at_open["open_t"][d, j][:, None]
    k = hit.argmax(axis=1)
    t = k + 1 + wait
    q = hit.any(axis=1) & (k >= start) & (t <= last) & (D.at_open["open_t"][d, j] <= k + 1)
    return d[q], j[q], k[q], t[q]


def _ret(D, d, j, t):
    """Return from the previous close to the last full 5 minutes before ``t``."""
    p = D.px[d, np.maximum(t // 5 - 1, 0), j].astype(np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (p + D.pre["dps"][d, j]) / D.pre["ref"][d, j] - 1


def _peers(D, d, j, t):
    """Median move against the market of up to ten text peers, over the name's own (NaN: under four)."""
    beta, spy = np.nan_to_num(D.pre["beta"], nan=1.0), np.full(d.size, D.etf["SPY"])
    m = _ret(D, d, spy, t)
    i, o, _ = D.linked(d, j, "tnic3", 10)
    e = _ret(D, d[i], o, t[i]) - beta[d[i], o] * m[i]
    x = pl.DataFrame({"i": i, "e": e}).filter(pl.col("e").is_finite())
    x = x.group_by("i").agg(pl.len(), pl.col("e").median()).filter(pl.col("len") >= 4)
    out = np.full(d.size, np.nan)
    out[x["i"].to_numpy()] = x["e"].to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        return out / (_ret(D, d, j, t) - beta[d, j] * m)


def _before(d, k, g) -> np.ndarray:
    """How many touches of the same group ``g`` (negative: none) and session came in an earlier minute."""
    out = np.zeros(d.size, np.int64)
    key = np.where(g >= 0, d.astype(np.int64) * 10_000 + g, -1)
    o = np.lexsort((k, key))
    a = key[o] * 1000 + k[o]
    out[o] = np.searchsorted(a, a) - np.searchsorted(key[o], key[o])
    return np.where(g >= 0, out, 0)


def _sweeps(D, d, j, b0, n: int = 3):
    """Net signed sweeps over signed volume, and the price move, of the ``n`` buckets after bucket ``b0``."""
    i = np.minimum(b0[:, None] + 1 + np.arange(n), 77)
    f = [np.nan_to_num(np.asarray(D.flow[c][d[:, None], i, j[:, None]], np.float64)).sum(axis=1)
         for c in ("iso_b", "iso_s", "buy", "sell")]  # fmt: skip
    with np.errstate(invalid="ignore", divide="ignore"):
        r = D.px[d, i[:, -1], j].astype(np.float64) / D.px[d, b0, j] - 1
        return np.where(f[2] + f[3] > 0, (f[0] - f[1]) / (f[2] + f[3]), np.nan), r


def _crack(D, d, j, b0):
    """Share of the fall from the open to the end of bucket ``b0`` (the last full one) that its three worst buckets make up."""
    p = np.concatenate([D.at_open["open"][d, j][:, None], D.px[d, :, j].astype(np.float64)], axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.diff(p, axis=1) / p[:, :1]
        r = np.where(np.isfinite(r) & (np.arange(78) <= b0[:, None]), r, 0)
        total = r.sum(axis=1)
        return np.where(total < 0, np.sort(r, axis=1)[:, :3].sum(axis=1) / total, np.nan)


def touches(
    D, lvl=0.92, above=0.96, start=15, last=330, wait=5, price=10.0, near=None, sweeps=False
):
    """The touches with everything known of them at ``t``, as a trades frame (kept for the year). ``sweeps``:
    decided at the end of the third full bucket after that of the touch, with the flow of those three."""
    key = f"_falls6_{lvl}_{above}_{start}_{last}_{wait}_{price}_{near}_{sweeps}"
    if key in D.__dict__:
        return D.__dict__[key]
    d, j, k, t = _touch(D, lvl, above, start, last, wait, price, near)
    b0 = k // 5
    if sweeps:
        t = 5 * (b0 + 4)
        q = t <= last
        d, j, k, t, b0 = d[q], j[q], k[q], t[q], b0[q]
    ref, sic = D.pre["ref"][d, j], D.pre["sic"][d, j]
    low = np.asarray(D.m.low[d, j], np.float64)
    low = np.fmin.accumulate(low, axis=1)[np.arange(d.size), np.maximum(t - 1, 0)]
    s = np.maximum(D.sector[d, j], 0)
    seen = {c: D.news_count(d, j, None, t, kinds=(f"6{c}",)) > 0 for c in CLASSES}
    hard = seen["hard"] | E.own_news(
        D, d, j, t, kinds=("8-K", "release", "rating", "offering", "13D")
    )
    news = np.where(hard, 2, np.where(seen["price"] | seen["body"], 1, 0))
    with np.errstate(invalid="ignore", divide="ignore"):
        cols = {
            "k": k, "rk": D.pre["rank"][d, j], "ref_px": ref, "gap": D.at_open["open"][d, j] / ref - 1,
            "deep": low / ref - 1, "now": _ret(D, d, j, t), "sig": D.pre["sigma"][d, j],
            "any_news": D.news_count(d, j, None, t) > 0, "news": news, "body": seen["body"],
            "held": D.pre["ssr_prev"][d, j].astype(bool), "locked": low <= R.SSR_DROP * ref,
            "cents": cents(D, d, j), "etf_r": _ret(D, d, s, t), "spy_r": _ret(D, d, np.full(d.size, D.etf["SPY"]), t),
            "sic": sic, "herd": _before(d, k, np.where(sic > 0, sic // 10, -1)),
            "bought": bought(D, d, j, t), "peers": _peers(D, d, j, t), "crack": _crack(D, d, j, np.minimum(b0, t // 5 - 1)),
        }  # fmt: skip
    if sweeps:
        cols["sweep"], cols["r15"] = _sweeps(D, d, j, b0)
    x = D.frame(d, j, t, np.ones(d.size), **cols)
    D.__dict__[key] = x
    return x


def cut(D, q=None, hedge="sector", **kw):
    """The touches that pass ``q`` (a polars expression), hedged with the sector ETF at beta, or with
    ``fund``: drug developers with XBI and oil producers with XOP at their own 60-session beta."""
    x = touches(D, **kw)
    if q is not None:
        x = x.filter(q)
    x = own(D, lambda _: x)
    if hedge != "fund" or not x.height:
        return x
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    at = {s: i for i, s in enumerate(D.ids)}
    j = np.array([at[s] for s in x["security_id"].to_list()])
    name, beta = x["hedge"].to_list(), x["beta"].to_numpy().copy()
    for codes, etf in ((DRUGS, "XBI"), (OIL, "XOP")):
        i = np.flatnonzero(np.isin(x["sic"].to_numpy(), codes))
        if not i.size or etf not in D.etf:
            continue
        b = slope(D, d[i], j[i], D.etf[etf])
        for n, v in zip(i[np.isfinite(b)], b[np.isfinite(b)], strict=True):
            name[n], beta[n] = etf, v
    return x.with_columns(pl.Series("hedge", name), pl.Series("beta", beta))


def slope(D, d, j, etf, w: int = 60) -> np.ndarray:
    """Beta of daily returns to an ETF over the ``w`` sessions before (at least half; cut to 0.2-3)."""
    y, x = D.history(d, j, w, "ret"), D.history(d, np.full(d.size, etf), w, "ret")
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = np.where(ok, x, 0.0), np.where(ok, y, 0.0)
    n = np.maximum(ok.sum(axis=1), 1)
    cov = (x * y).sum(axis=1) / n - x.sum(axis=1) * y.sum(axis=1) / n**2
    var = (x * x).sum(axis=1) / n - (x.sum(axis=1) / n) ** 2
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(ok.sum(axis=1) >= w // 2, np.clip(cov / var, 0.2, 3.0), np.nan)


def P(**kw):
    return partial(cut, **kw)


LIQUID = pl.col("rk") < 1000
QUIET = ~pl.col("any_news")  # the old strict filter: no article of any kind, no 8-K
TICK, WIDE = pl.col("cents") < 1.3, pl.col("cents") > 3

if __name__ == "__main__":
    sys.exit(build())
