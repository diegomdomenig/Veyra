"""Calibration of the intraday pipeline on three published effects (in-sample window).

1. **End-of-day reversal** (Baltussen, Da & Soebhag, "End-of-Day Reversal"): the return
   from the previous close to 15:00 (ROD3; 15:00-15:30 is skipped) predicts the 15:30-close
   return negatively. Paper, 1993-2024, stocks above $5: quintile long-short 3.55 bp/day value
   weighted (t 10.6), 5.81 bp/day equal weighted (t 17.8); the loser decile earns 4.8 bp/day.
   Here: members' bottom / top ``frac`` of ROD3 bought / sold at the 15:30-15:35 VWAP, out at
   the closing auction.
2. **Market intraday momentum** (Gao, Han, Li & Zhou 2018; Baltussen, Da, Lammers & Martens
   2021): the market's return from the previous close to 15:30 predicts the sign of its
   15:30-16:00 return. Here: SPY, regression slope and the timing strategy (long or short SPY
   over the last half hour by the sign of the rest-of-day return).
3. **News drift vs no-news reversal** (Jiang, Li & Wang 2021, "Pervasive underreaction"; the
   liquidity-provision literature): a large 15-minute abnormal move right after a Benzinga
   article keeps going; a move of the same size with no news reverses. Here: the first
   article of the session on a stock (at most ``max_tickers`` tickers), the abnormal (vs SPY)
   return from the bucket before it to two buckets after it; a move beyond ``z`` times its
   typical 15-minute volatility is followed (news) or faded (no article since the previous
   close). Exit at the close or the next session's close.
"""

from __future__ import annotations

import logging
import warnings
from datetime import date

import numpy as np
import polars as pl

from veyra import config
from veyra.research import panel as P
from veyra.research import ph
from veyra.research.intraday import bars as B
from veyra.research.intraday import costs as C
from veyra.research.intraday import events as E

log = logging.getLogger(__name__)

NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
REPORT = config.REPORTS_DIR / "intraday_calibration.md"


def _members(b: B.Bars, p: P.Panel) -> np.ndarray:
    return b.daily(p, p.member, False) & ~b.daily(p, p.suspect, True)


def rod3(b: B.Bars, p: P.Panel, end: str = "15:00") -> np.ndarray:
    """(D, N) return from the previous close to the end of bucket ``end`` (through the
    official open, so splits and dividends are handled by ``r_on``)."""
    k = B.bucket_of(end)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (1 + b.daily(p, p.r_on)) * (np.asarray(b.close[:, k, :]) / b.daily(p, p.open)) - 1


def eod_reversal(frac: float = 0.1, end: str = "15:00", at: str = "15:30"):
    """Signal: buy the bottom ``frac`` and sell the top ``frac`` of ROD3 at ``at``."""

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        x = rod3(b, p, end)
        m = _members(b, p) & np.isfinite(x) & ~b.early[:, None]
        sig = np.zeros((b.D, B.NB, b.N), np.int8)
        k = B.bucket_of(at)
        for d in range(b.D):
            j = np.flatnonzero(m[d])
            if j.size < 50:
                continue
            r = x[d, j].argsort().argsort() / (j.size - 1)
            sig[d, k, j[r <= frac]] = 1
            sig[d, k, j[r >= 1 - frac]] = -1
        return sig

    return fn


def market_intraday_momentum(years: list[int], ticker: str = "SPY") -> dict:
    """SPY: rest-of-day (previous last trade -> 15:30) vs last half hour (15:30 -> last trade);
    slope, R², and the sign-timing strategy (gross and with 2 x 0.5 bp costs)."""
    rod, lh = [], []
    prev_last = np.nan
    for y in years:
        b = B.load_year(y)
        h = b.etf[ticker]
        end = np.where(b.early, B.NB_EARLY, B.NB) - 1
        last = np.asarray(b.close[np.arange(b.D), end, h], dtype=np.float64)
        c1530 = np.asarray(b.close[:, B.bucket_of("15:30"), h], dtype=np.float64)
        prev = np.append(prev_last, last[:-1])
        ok = ~b.early
        rod.append(np.where(ok, c1530 / prev - 1, np.nan))
        lh.append(np.where(ok, last / c1530 - 1, np.nan))
        prev_last = last[-1]
    x, yv = np.concatenate(rod), np.concatenate(lh)
    m = np.isfinite(x) & np.isfinite(yv)
    x, yv = x[m], yv[m]
    X = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(X, yv, rcond=None)
    e = yv - X @ coef
    se = np.sqrt(e.var(ddof=2) / ((x - x.mean()) ** 2).sum())
    r2 = 1 - e.var() / yv.var()
    strat = np.sign(x) * yv
    net = strat - 2 * 0.5e-4
    sh = lambda v: float(v.mean() / v.std(ddof=1) * np.sqrt(252))  # noqa: E731
    return {"days": int(m.sum()), "slope": float(coef[1]), "t": float(coef[1] / se),
            "r2_pct": float(100 * r2), "timing_bps": float(strat.mean() * 1e4),
            "timing_sharpe": sh(strat), "timing_sharpe_net": sh(net),
            "hit": float((strat > 0).mean()), "always_long_sharpe": sh(yv)}  # fmt: skip


# --------------------------------------------------------------------------- news


def news_counts(b: B.Bars, max_tickers: int = 2) -> tuple[np.ndarray, np.ndarray]:
    """(D, NB, N) Benzinga articles published in each bucket, and (D, N) articles published
    between the previous session's close and this session's open (both by ``published``
    time, New York; articles naming at most ``max_tickers`` tickers)."""
    lo, hi = b.dates[0].astype(object), b.dates[-1].astype(object)
    nt = (
        pl.scan_parquet(NEWS_TICKERS)
        .filter(pl.col("security_id").is_in(b.ids) & (pl.col("n_tickers") <= max_tickers))
        .with_columns(pl.col("published").dt.convert_time_zone("America/New_York").alias("ny"))
        .filter(pl.col("ny").dt.date().is_between(date(lo.year - 1, 12, 20), hi))
        .select("security_id", "ny")
        .collect()
    )
    pos = {s: i for i, s in enumerate(b.ids)}
    j = np.array([pos[s] for s in nt["security_id"].to_list()], dtype=np.int64)
    ny = nt["ny"]
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    # session of each article: its own date if before the close, else the next session
    di = np.searchsorted(b.dates, day, side="left")
    same = (di < b.D) & (b.dates[np.minimum(di, b.D - 1)] == day)
    in_reg = same & (mod >= 570) & (mod < 960)
    k = (mod - 570) // 5
    intra = np.zeros((b.D, B.NB, b.N), np.int16)
    np.add.at(intra, (di[in_reg], k[in_reg], j[in_reg]), 1)
    after = same & (mod >= 960)
    nxt = np.where(after, di + 1, np.where(same, di, di))  # pre-open (same day) or weekend
    pre = (~in_reg) & (nxt < b.D)
    over = np.zeros((b.D, b.N), np.int16)
    np.add.at(over, (nxt[pre], j[pre]), 1)
    return intra, over


def _abnormal(b: B.Bars, w: int) -> np.ndarray:
    """(D, NB, N) w-bucket return minus SPY's (from the end of bucket k-w to the end of k)."""
    c = np.asarray(b.close, dtype=np.float64)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.full(c.shape, np.nan)
        r[:, w:, :] = c[:, w:, :] / c[:, :-w, :] - 1
    return r - r[:, :, [b.etf["SPY"]]]


def news_vs_nonews(kind: str, z: float = 3.0, max_tickers: int = 2, last: str = "15:00"):
    """``kind="news"``: follow the 15-minute abnormal move after the session's first article;
    ``kind="nonews"``: fade the session's first move of the same size on a name with no
    article since the previous close."""
    kmax = B.bucket_of(last)

    def fn(b: B.Bars, p: P.Panel) -> np.ndarray:
        sig_d, _ = C.daily_risk(p)
        sd = b.daily(p, sig_d) * np.sqrt(15 / 390)  # typical 15-minute move
        intra, over = news_counts(b, max_tickers)
        ab = _abnormal(b, 3)
        m = _members(b, p) & ~b.early[:, None]
        out = np.zeros((b.D, B.NB, b.N), np.int8)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            big = np.abs(ab) > z * sd[:, None, :]
        if kind == "news":
            has = intra > 0
            first = np.where(has.any(axis=1), has.argmax(axis=1), -1)  # (D, N) news bucket
            d, j = np.nonzero((first >= 1) & m)
            ks = first[d, j] + 2  # reaction: end of bucket b_n - 1 -> end of b_n + 2
            ok = (ks <= kmax) & big[d, np.minimum(ks, B.NB - 1), j]
            d, j, ks = d[ok], j[ok], ks[ok]
            out[d, ks, j] = np.sign(ab[d, ks, j]).astype(np.int8)
        elif kind == "nonews":
            # Point in time: no article since the previous close up to the decision (end of
            # bucket k). Articles published later that session must not filter the trade.
            quiet = ((over == 0) & m)[:, None, :] & (np.cumsum(intra, axis=1) == 0)
            cand = big & quiet
            cand[:, :3] = False
            cand[:, kmax + 1 :] = False
            hit = cand.any(axis=1)
            ks = cand.argmax(axis=1)
            d, j = np.nonzero(hit)
            k = ks[d, j]
            out[d, k, j] = -np.sign(ab[d, k, j]).astype(np.int8)
        else:
            raise ValueError(kind)
        return out

    return fn


# --------------------------------------------------------------------------- report


def _row(r: E.Result, label: str) -> str:
    s = r.summary
    return (f"| {label} | {s['n_trades']:,} | {s['trades_per_day']:.1f} | {s['gross_bps']:.2f} | "
            f"{s['t_gross']:.1f} | {s['hit_rate']:.3f} | {s['cost_bps']:.2f} | {s['net_bps']:.2f} | "
            f"{s['sharpe_gross']:.2f} | {s['sharpe_net']:.2f} |")  # fmt: skip


HEAD = ("| test | trades | per day | gross bp | t | hit | cost bp | net bp | Sharpe gross | "
        "Sharpe net |\n|---|---|---|---|---|---|---|---|---|---|")  # fmt: skip


def run_all(write: bool = True) -> dict:
    p = P.cached()
    out: dict = {}
    spy = E.Spec(exit="close", hedge="SPY")
    raw = E.Spec(exit="close", hedge=None)
    out["eod"] = [
        ("ROD3 decile, SPY hedge", E.run(eod_reversal(0.1), spy, name="eod_d10", p=p)),
        ("ROD3 decile, unhedged", E.run(eod_reversal(0.1), raw, name="eod_d10_raw", p=p)),
        ("ROD3 2%, SPY hedge", E.run(eod_reversal(0.02), spy, name="eod_p2", p=p)),
    ]
    out["mim"] = market_intraday_momentum(ph.years("is"))
    out["news"] = []
    for kind in ("news", "nonews"):
        for ex in (6, "close", "next_close"):
            spec = E.Spec(exit=ex, hedge="SPY")
            lab = f"{kind}, z 3, exit {ex if isinstance(ex, str) else f'{5 * ex} min'}"
            out["news"].append((lab, E.run(news_vs_nonews(kind), spec, name=f"{kind}_{ex}",
                                           p=p)))  # fmt: skip
    if write:
        REPORT.write_text(render(out), encoding="utf-8")
    return out


def render(out: dict) -> str:
    m = out["mim"]
    eod = out["eod"][0][1]
    lines = [
        f"# Intraday pipeline calibration (in-sample {ph.IS_START.year}-{ph.IS_END.year})",
        "",
        "Three published effects, re-run on our 5-minute bars with the event backtester "
        "(`veyra.research.intraday`). Per-trade numbers are per side traded; costs are the "
        "bar-based estimate (not yet calibrated to quotes):",
        f"{eod.spec.cost.describe()}.",
        "",
        "## 1. End-of-day reversal",
        "",
        "Signal: return from the previous close to 15:00; buy the bottom and sell the top of "
        "the members at 15:30 (entry at the 15:30-15:35 VWAP), exit at the closing auction. "
        "Paper (1993-2024): quintile long-short 3.55 bp/day value weighted, 5.81 equal "
        "weighted; loser decile +4.8 bp/day.",
        "",
        HEAD,
        *[_row(r, lab) for lab, r in out["eod"]],
        "",
        "## 2. Market intraday momentum (SPY)",
        "",
        f"{m['days']} days. Slope of the 15:30-16:00 return on the previous-close-to-15:30 "
        f"return: {m['slope']:.4f} (t {m['t']:.1f}), R² {m['r2_pct']:.2f}%. Sign-timing "
        f"strategy: {m['timing_bps']:.2f} bp/day, hit rate {m['hit']:.3f}, Sharpe "
        f"{m['timing_sharpe']:.2f} gross, {m['timing_sharpe_net']:.2f} after 2 x 0.5 bp "
        f"(always long: {m['always_long_sharpe']:.2f}).",
        "",
        "## 3. News drift vs no-news reversal",
        "",
        "Signal: a 15-minute abnormal (vs SPY) move beyond 3 times its typical size, measured "
        "from the bucket before the session's first Benzinga article (at most 2 tickers) to "
        "two buckets after it, is followed; the session's first such move on a name with no "
        "article since the previous close is faded. SPY-hedged.",
        "",
        HEAD,
        *[_row(r, lab) for lab, r in out["news"]],
        "",
        "## By year (gross bp per trade)",
        "",
    ]
    allr = out["eod"] + out["news"]
    years = sorted(set().union(*[set(r.by_year["year"].to_list()) for _, r in allr]))
    lines.append("| test | " + " | ".join(map(str, years)) + " |")
    lines.append("|---|" + "---|" * len(years))
    for lab, r in allr:
        d = dict(zip(r.by_year["year"].to_list(), r.by_year["gross_bps"].to_list(), strict=True))
        lines.append(f"| {lab} | " + " | ".join(f"{d.get(y, float('nan')):.1f}" for y in years)
                     + " |")  # fmt: skip
    return "\n".join(lines) + "\n"
