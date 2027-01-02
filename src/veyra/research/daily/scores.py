"""The slow scores of the frozen daily book, as plain functions of the shared context.

Each was an idea of the alpha lab (``VERSIONS`` has the number of its test) and gives what the lab's code
gave: the same steps, with the helpers they shared written once, tables read a year at a time and peer
means in single precision, so that each score fits in 2.5 GB. Nothing here is to be tuned: the book
was chosen and frozen on 2012-2023 (docs/alpha_research/daily1/book_freeze.md).

``Member.score(ctx)`` is a (T, N) array; row t is what the decision of session t knows, larger means
buy. ``Close1545`` is the context of the lab (15:45, orders for the closing auction) and ``Close1530``
decides at 15:30, orders to be filled from 15:50 to 16:00. At 15:30 *everything* ends there: prices,
filings, releases, and the part of today's return that no factor explains. (``factors`` and ``figures``
keep what belongs to 15:45 on disk whatever the context says, so ``resid_now`` and ``figure`` of this
module make both again for 15:30.)
"""

from __future__ import annotations

import gc
import re
from collections.abc import Callable, Iterator
from dataclasses import dataclass

import numpy as np
import polars as pl

from veyra import config
from veyra.research import factors, figures, ops, relations
from veyra.research.alphas.base import Ctx
from veyra.research.relations import Graph, Segment

WARMUP = 1  # sessions before the first evaluated one for which styles are made (as in the lab)
LINKS_FROM = np.datetime64("2009-06-01")


class Close1545(Ctx):
    """Decides at 15:45 with all that was public by then."""

    on_time = True


class Close1530(Ctx):
    """Decides at 15:30 with all that was public by then."""

    on_time = False


# --------------------------------------------------------------------------- what the scores share


def _years(p, first: int) -> range:
    return range(first, int(str(p.dates[-1])[:4]) + 1)


def _between(col: str, a: tuple[int, int, int], b: tuple[int, int, int]) -> pl.Expr:
    return (pl.col(col) >= pl.date(*a)) & (pl.col(col) <= pl.date(*b))


def members(p, x: np.ndarray) -> np.ndarray:
    return np.where(p.member, x, np.nan)


def over(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """A figure over another of at least a million dollars."""
    return np.where(y > 1e6, x / np.where(y > 1e6, y, 1), np.nan)


def company(p) -> np.ndarray:
    """(N,) a number per company: two share classes have the same, an unknown company its own."""
    seen: dict[str, int] = {}
    return np.array([seen.setdefault(c, len(seen)) if c else -i - 1 for i, c in enumerate(p.cik)])


def resid_now(ctx, m: factors.Model) -> np.ndarray:
    """Today's return up to the decision without the factors of ``m``."""
    if ctx.on_time:
        return m.resid_now
    return m._fitted(np.asarray(ctx.r_now), ctx.p.primary, factors.LIMIT).resid


class _At1530:
    """A stand-in for the context in ``figures``: its reports by the clock of 15:30."""

    at = "close_1530"
    _fund = None

    def __init__(self, p):
        self.p = p


def _figures(ctx, item: str, kind: int, ago: int = 0) -> np.ndarray:
    if ctx.on_time or ctx._fund is not None:
        return figures._laid(ctx, item, kind, ago)
    p = ctx.p
    x = ctx.get(
        f"daily__filed_{item}",
        lambda: figures._rows(p, figures._table(item), [item], _At1530.at)[item],
    )
    out = np.empty((p.N, p.T), dtype=np.float32)
    figures._run(
        figures._lay,
        np.searchsorted(x[:, 0], np.arange(p.N + 1)),
        x[:, 1].astype(np.int64),
        x[:, 2].copy(),
        x[:, 3].copy(),
        p.dates.astype("datetime64[D]").astype(np.int64),
        kind,
        ago,
        1,
        figures.STALE_DAYS,
        out,
    )
    return out.T


def figure(ctx, item: str, ago: int = 0) -> np.ndarray:
    """``figures.figure``, by the clock of this context."""
    return _figures(ctx, item, figures.VALUE, ago)


def figure_age(ctx, item: str) -> np.ndarray:
    return _figures(ctx, item, figures.AGE)


def figure_period(ctx, item: str) -> np.ndarray:
    return _figures(ctx, item, figures.END)


def without(ctx, x: np.ndarray, **own: np.ndarray) -> np.ndarray:
    """``x`` less what industries and the given series explain of it across the stocks of the day."""
    return factors.model(ctx, [], own=own, industry="sic2", weights="equal").fit(x).resid


def move(ctx, days: int) -> np.ndarray:
    """Log return of the last ``days`` sessions up to the decision."""
    old = ops.ts_sum(ctx.lr, days - 1, max(1, (days - 1) * 2 // 3))
    return ops.delay(old, 1) + np.log1p(ctx.r_now)


def peer_mean(g: Graph, x: np.ndarray) -> np.ndarray:
    """``relations.peer_mean`` in single precision: mean of ``x`` over each stock's companies."""
    x = np.asarray(x, np.float32)
    out = np.full(x.shape, np.nan, np.float32)
    for s in g.segments:
        if s.src.size == 0:
            continue
        v = x[s.row0 : s.row1][:, s.dst]
        ok, w = np.isfinite(v), s.w.astype(np.float32)
        num = np.add.reduceat(np.where(ok, v * w, np.float32(0)), s.starts, axis=1)
        den = np.add.reduceat(np.where(ok, w, np.float32(0)), s.starts, axis=1)
        out[s.row0 : s.row1, s.usrc] = np.where(den > 1e-12, num / np.maximum(den, 1e-12), np.nan)
    return out


# --------------------------------------------------------------------------- companies with like texts


def text_links(ctx, which: str = "all", k: int = 20) -> Graph:
    """Equal-weighted links to the ``k`` companies with the most similar 10-K texts, both members when the
    links came out, taken once a quarter. ``which``: "all", or "larger": only companies with more
    dollar volume than the stock itself."""

    def make():
        p = ctx.p
        e = ctx.events(
            "clean/links/edges_tenk.parquet",
            ["weight", "period"],
            where=(pl.col("rank") <= (k + 15 if which == "all" else 60))
            & pl.col("known").dt.month().is_in([3, 6, 9, 12])
            & (pl.col("known") >= pl.date(2009, 1, 1)),
        )
        firm, adv = company(p), ops.delay(ctx.dv_mean(63), 1)
        per, t, i, j, w = (e[c].to_numpy() for c in ("period", "_t", "_i", "_j", "weight"))
        if not len(per):
            return Graph("tenk", p.N, [])
        o = np.lexsort((-w, i, per))
        per, t, i, j = per[o], t[o].astype(np.int64), i[o].astype(np.int32), j[o].astype(np.int32)
        cut = np.flatnonzero(np.r_[True, per[1:] != per[:-1]])
        ends = np.r_[cut[1:], len(per)]
        start = np.maximum(np.maximum.reduceat(t, cut), 1)
        segs = []
        for q, (a, b) in enumerate(zip(cut, ends, strict=True)):
            r0 = int(start[q])
            r1 = int(start[q + 1]) if q + 1 < len(cut) else p.T
            if r1 <= r0:
                continue
            s, d = i[a:b], j[a:b]
            ok = p.member[r0, s] & p.member[r0, d] & (firm[s] != firm[d])
            if which == "larger":
                ok &= adv[r0, d] > adv[r0, s]
            s, d = s[ok], d[ok]
            keep = np.arange(s.size) - np.searchsorted(s, s, side="left") < k
            segs.append(Segment(r0, r1, s[keep], d[keep], np.ones(int(keep.sum()))))
        return Graph("tenk", p.N, segs)

    return ctx.get(f"daily__links_{which}_{k}", make)


def newest_text_links(ctx, k: int = 20) -> Graph:
    """The same by the newest table of each day (``relations.from_links``), a year at a time."""
    p, firm = ctx.p, company(ctx.p)
    days, segs = p.dates.astype("datetime64[D]"), []
    for y in _years(p, 2009):
        # (75 of the 110 in the table are enough for the 23 nearest members)
        e = (
            pl.scan_parquet(config.DATA_DIR / "clean/links/edges_tenk.parquet")
            .filter(
                (pl.col("known") <= days[-1].item())
                & (pl.col("known") < pl.date(y + 1, 1, 1))
                & (pl.col("known") > pl.date(y - 1, 11, 15))
                & (pl.col("rank") <= 75)
            )
            .select("src_id", "dst_id", "weight", "period", "known")
            .collect(engine="streaming")
        )
        a = np.searchsorted(days, np.datetime64(f"{y}-01-01"))
        z = np.searchsorted(days, np.datetime64(f"{y + 1}-01-01"))
        a = max(int(a), int(np.searchsorted(days, LINKS_FROM)))
        if a >= z:
            continue
        g = relations.from_edges(p, e, "tenk", k=k + 3, max_age_days=45, start_row=a)
        g = relations.filter_graph(g, lambda t, s, d: firm[s] != firm[d])
        for s in relations.topk_graph(g, k).segments:
            if s.row0 < z:
                one = np.ones(s.src.size, np.float32)
                segs.append(Segment(s.row0, min(s.row1, int(z)), s.src, s.dst, one))
        del e, g
        gc.collect()
    return Graph("tenk", p.N, segs)


# --------------------------------------------------------------------------- own moves and evidence


TRADES = ["clean/intraday/trades/parts/*/*.parquet", "clean/intraday/trades/parts_holdout/*/*.parquet"]  # fmt: skip
REPORTS = "clean/benzinga/earnings.parquet"


def _trades(ctx, col: str) -> np.ndarray:
    """(T, N) a column of the day's trades, on the row whose decision may use it."""
    x = np.full(ctx.p.ret.shape, np.nan, np.float32)
    for y in _years(ctx.p, 2010):
        part = _between("session_date", (y, 6 if y == 2010 else 1, 1), (y, 12, 31))
        e = ctx.events(TRADES, [col], where=part)
        x[e["_t"], e["_i"]] = e[col].cast(pl.Float32).to_numpy()
        del e
        gc.collect()
    return x


def _fading(x: np.ndarray, halflife: int) -> np.ndarray:
    """Fading sum of the rows of ``x``; the weight ends after 12 half-lives."""
    a, w = 0.5 ** (1 / halflife), 12 * halflife
    x = np.nan_to_num(x).astype(np.float64)
    out, s = np.empty(x.shape, np.float32), np.zeros(x.shape[1])
    for t in range(len(x)):
        s = a * (s + x[t])
        if t >= w:
            s -= a ** (w + 1) * x[t - w]
        out[t] = s
    return out


def slow_evidence(ctx, halflife: int = 20) -> np.ndarray:
    """Pressure takes weeks to go away. A fading memory of a stock's own moves (without 15 statistical
    factors, over their risk), each with its evidence: a report (+1), an article (0) or nothing (-1),
    and private investors along (+1) or against it (-1)."""
    p, m = ctx.p, factors.pca(ctx)
    side = np.nan_to_num(np.sign(ops.cs_rank(_trades(ctx, "retail_oib"), p.member)))
    side = side.astype(np.float32)  # row t: private investors on the session before
    half = np.nan_to_num(np.sign(ops.cs_rank(_trades(ctx, "retail_oib_1530"), p.member)))
    e = ctx.events(REPORTS, ["fiscal_period"])
    r = np.zeros(p.ret.shape, np.float32)
    r[e["_t"], e["_i"]] = 1.0
    said = np.where(np.asarray(ctx.news_count()) > 0, 0.0, -1.0)
    said = np.where(ops.ts_sum(r, 2, 1) > 0, 1.0, said).astype(np.float32)
    risk = m.specific_risk()
    now = resid_now(ctx, m) / risk
    today = (now * said + np.abs(now) * half).astype(np.float32)
    del now, half, r
    z = m.day_resid / risk
    old = ops.delay(z * said, 1) + np.abs(ops.delay(z, 1)) * side
    del z, said, side
    gc.collect()
    return _fading(old / 2, halflife) + today / 2


def slow_spill(ctx, halflife: int = 42) -> np.ndarray:
    """What larger companies of a like business did by themselves in the last weeks, recent days counting
    more, without the stock's own moves."""
    p, m = ctx.p, factors.model(ctx, "barra")
    x = ops.delay(ops.ewm(np.nan_to_num(m.day_resid), halflife), 1)
    x = x + np.nan_to_num(resid_now(ctx, m)) * (1 - 0.5 ** (1 / halflife))
    x = x.astype(np.float32)
    y = peer_mean(text_links(ctx, "larger"), members(p, x))
    return without(ctx, y, own=x, week=move(ctx, 5), month=move(ctx, 21))


def peers_momentum(ctx) -> np.ndarray:
    """Return of the 20 companies with the most similar texts over months 2 to 12, the own taken out."""
    x = ops.delay(ops.ts_sum(ctx.lr, 231, 150), 21)
    return without(ctx, peer_mean(newest_text_links(ctx), members(ctx.p, x)), own=x)


def night_share(ctx, days: int = 126) -> np.ndarray:
    """Share of the night in a stock's variance: who moves at night moves for a reason."""
    p, vol = ctx.p, ops.delay(ctx.vol63, 1)
    a = ops.ts_mean((np.clip(p.r_on / vol, -6, 6) ** 2).astype(np.float32), days)
    b = ops.ts_mean((np.clip(p.r_id / vol, -6, 6) ** 2).astype(np.float32), days)
    return ops.delay(a / (a + b), 1)


# --------------------------------------------------------------------------- the market, short sellers


def leverage_after_big_moves(ctx, days: int = 10, big: float = 0.03) -> np.ndarray:
    """Indebted companies follow the market late: leverage in the direction of the last 10-day move of the
    market of 3% or more, for at most ten days. Unknown, and so no position, at other times."""
    p = ctx.p
    mean = lambda x: np.nan_to_num(np.nanmean(members(p, x), axis=1).astype(np.float64))  # noqa: E731
    day, now = mean(p.ret), mean(ctx.r_now)
    c, t = np.concatenate([[0.0], np.cumsum(day)]), np.arange(days, p.T)
    at_close, here = np.zeros(p.T), np.zeros(p.T)
    at_close[t] = c[t + 1] - c[t - days + 1]  # ten whole days through t
    here[t] = c[t] - c[t - days + 1] + now[t]  # nine whole days and today so far
    past, state = (np.where(np.abs(m) >= big, np.sign(m), 0) for m in (at_close, here))
    for back in range(1, days + 1):
        state = np.where(state == 0, np.concatenate([np.zeros(back), past[:-back]]), state)
    state = state[:, None]
    return np.where(state == 0, np.nan, factors.exposure(ctx, "leverage") * state)


def short_share(ctx, days: int = 21) -> np.ndarray:
    """Short volume over total volume of the last 21 sessions that are public."""
    p = ctx.p
    sums = [np.zeros(p.ret.shape, np.float32) for _ in range(2)]
    for y in _years(p, 2009):
        f = f"clean/finra/short_volume/{y}.parquet"
        if not (config.DATA_DIR / f).exists():
            continue
        e = ctx.events(f, ["short_volume", "total_volume"])
        for x, col in zip(sums, ("short_volume", "total_volume"), strict=True):
            x[e["_t"].to_numpy(), e["_i"].to_numpy()] = e[col].to_numpy()
        del e
        gc.collect()
    s, v = ops.ts_sum(sums.pop(0), days, 1), ops.ts_sum(sums.pop(0), days, 1)
    return np.where(v > 0, s / np.maximum(v, 1), np.nan).astype(np.float32)


# --------------------------------------------------------------------------- figures of the reports


SEVEN = (("eyield", 1), ("btop", 1), ("gprof", 1), ("roe", 1), ("accruals", -1), ("invest", -1), ("issuance", -1))  # fmt: skip


def figures_against_peers(ctx) -> np.ndarray:
    """Seven plain figures (cheap, profitable, thrifty), each less its mean over 20 companies with similar
    texts."""
    p, g, out = ctx.p, text_links(ctx), 0
    for name, sign in SEVEN:
        x = np.asarray(factors.exposure(ctx, name))
        x = ops.cs_rank(members(p, x).astype(np.float32), p.member)
        x = ops.cs_rank(x - np.nan_to_num(peer_mean(g, x)), p.member)
        out = out + sign * np.nan_to_num(x)
    return out


def slow_four(ctx) -> np.ndarray:
    """Gross profit, cash flow, research and buybacks: mean of ranks."""
    p = ctx.p
    assets, there = figure(ctx, "assets"), np.isfinite(figure(ctx, "cfo_ttm"))
    lines = (
        lambda: over(figure(ctx, "gross_profit_ttm"), assets),
        lambda: over(figure(ctx, "cfo_ttm"), assets),
        lambda: np.where(there, over(np.nan_to_num(figure(ctx, "rnd_ttm")), ctx.mcap_now), np.nan),
        lambda: np.where(there, over(np.nan_to_num(figure(ctx, "buyback_ttm")), assets), np.nan),
    )
    x = sum(np.nan_to_num(ops.cs_rank(f(), p.primary)) for f in lines)
    return np.where(there, x, np.nan)


# ---- the cash flow of the quarter, from the first page that shows it

PARTS = ("0000000000", "0000100000", "0000500000", "0000860000", "0000930000", "0001020000",
         "0001100000", "0001300000", "0001450000", "0001600000", "9999999999")  # fmt: skip
LINE = (
    r"(?i)net\s+cash\s+(?:flows?\s+)?[^\d\n:]{0,60}?operating\s+activities[^\d\n:]{0,40}\s*"
    r"(?:[\s$()—–\-]*\d[\d,]*(?:\.\d+)?[\s)]*){2,4}"
)
NUMBER = re.compile(r"(\(\s*\$?\s*|-)?(\d[\d,]*)(\.\d+)?")


def _numbers(text: str) -> list[tuple[float, float, int]]:
    """(value, half a unit of its last digit, digits) of each number of a line."""
    out = []
    for sign, whole, part in NUMBER.findall(text):
        digits = whole.replace(",", "")
        v = float(digits + part)
        half = 0.5 * 10.0 ** -(max(len(part) - 1, 0))
        out.append((-v if sign else v, half, len(digits + part)))
    return out


def read_cash(lines: list[str], last: np.ndarray, now: np.ndarray) -> float:
    """This quarter's cash flow in dollars, or NaN: the number whose neighbour is the one of a year before.
    ``last``: last year's quarters, this one first and then back in time; ``now``: the quarters of this
    year before this one, the newest first."""
    for line in lines:
        v = _numbers(line)
        for (a, _, _), (b, half, n) in zip(v, v[1:], strict=False):
            if n < 2 or b == 0:
                continue
            for k in range(1, 5):
                before = sum(last[:k])
                if not np.isfinite(before) or before == 0:
                    break
                for unit in (1e3, 1e6, 1.0):
                    if abs(b * unit - before) <= 1.01 * half * unit + 0.002 * abs(before):
                        q = a * unit - sum(now[: k - 1])
                        if np.isfinite(q):
                            return q
    return np.nan


def _pages(ctx) -> Iterator[tuple[int, int, list[str]]]:
    """(row, column, lines) of the releases that show the cash flow of operations."""
    p, col = ctx.p, {}
    for j, k in enumerate(p.cik):
        if k is not None:
            col.setdefault(k, []).append(j)
    for y in _years(p, 2011):
        for lo, hi in zip(PARTS, PARTS[1:], strict=False):  # (sorted by company: less memory)
            e = ctx.events(
                f"clean/sec/text/sections/year={y}/8-K.parquet",
                ["cik", "section", "text"],
                where=pl.col("cik").is_between(pl.lit(lo), pl.lit(hi), closed="left")
                & (pl.col("section") == "EX-99")
                & pl.col("text").str.contains(r"(?i)operating\s+activities"),
            )
            e = e.select("_t", "cik", m=pl.col("text").str.extract_all(LINE))
            e = e.filter(pl.col("m").list.len() > 0)
            for t, k, m in zip(e["_t"], e["cik"], e["m"].to_list(), strict=True):
                for j in col.get(k, ()):
                    yield t, j, m


def _released(ctx) -> tuple[np.ndarray, ...]:
    """(row, column, this quarter's cash flow, period's end) of each release whose line could be read."""
    found = sorted(_pages(ctx), key=lambda x: x[:2])
    t = np.array([x[0] for x in found], dtype=np.int64)
    j = np.array([x[1] for x in found], dtype=np.int64)
    past = np.column_stack([figure(ctx, "cfo_q", ago=i)[t, j] for i in range(7)]).astype(float)
    end = figure_period(ctx, "cfo_q")[t, j].astype(float)
    wait = ctx.p.dates.astype("datetime64[D]").astype(np.int64)[t] - end
    ok = (wait > 98) & (wait < 200)  # the quarter of the release is not filed yet
    q = np.array(
        [
            read_cash(x[2], past[i, 3:], past[i, :3]) if ok[i] else np.nan
            for i, x in enumerate(found)
        ]
    )
    good = np.isfinite(q)
    return t[good], j[good], q[good], end[good] + 91.3


def _first_known(ctx) -> tuple[np.ndarray, ...]:
    """The quarter's surprise and its level over assets, as known from the release or else the filing,
    sessions since it was first known, and whether a release told it."""
    p = ctx.p
    t, j, q, end = _released(ctx)
    f = lambda k, i=0: figure(ctx, k, ago=i)  # noqa: E731
    assets, period = f("assets"), figure_period(ctx, "cfo_q")
    x = over(f("cfo_q") - (0.5 * f("cfo_q", 4) + 0.125 * f("cfo_ttm", 1)), assets)
    level = over(f("cfo_q"), assets)
    usual = (0.5 * f("cfo_q", 3) + 0.125 * f("cfo_ttm"))[t, j]
    told, of, value, lev = (np.full(p.ret.shape, np.nan, np.float32) for _ in range(4))
    told[t, j], of[t, j] = t, end
    value[t, j], lev[t, j] = over(q - usual, assets[t, j]), over(q, assets[t, j])
    told, of, value, lev = (ops.ffill(z, 130) for z in (told, of, value, lev))
    row = np.arange(p.T, dtype=np.float32)[:, None]
    ahead = of - period > 45  # told, not yet filed
    same = np.abs(of - period) <= 45  # filed, and told before
    age = np.where(ahead | same, row - told, figure_age(ctx, "cfo_q"))
    out = np.where(ahead, value, x), np.where(ahead, lev, level), age, ahead | same
    return tuple(z.astype(np.float32) for z in out)


def cash_once(ctx) -> np.ndarray:
    """Three readings of the quarter's cash flow (surprise, cash less profit, fewer uses), the weight halved
    each session since it was first public, at least a tenth."""
    p = ctx.p
    x, level, age, told = _first_known(ctx)
    gc.collect()
    rank = lambda z: ops.cs_rank(z, p.primary)  # noqa: E731
    assets, uses = figure(ctx, "assets"), 0
    for k in ("receivables", "inventory", "capex_q", "acquisitions_q"):
        uses = uses - np.nan_to_num(rank(over(figure(ctx, k) - figure(ctx, k, ago=4), assets)))
    uses = uses / 4
    filed = figure_age(ctx, "cfo_q") <= age  # the 10-Q of this quarter is there
    uses = np.where(filed | (told < 1), rank(uses), 0.0)
    profit = over(figure(ctx, "net_income_q"), assets)
    out = rank(x) + np.nan_to_num(rank(level - profit)) + uses
    return out.astype(np.float32) * np.maximum(0.5**age, 0.1)


# --------------------------------------------------------------------------- results of peers


GAP = 10  # sessions: a second report of the same results within them is no new release


def _results(ctx) -> np.ndarray:
    """(T, N) bool: the first decision that may use a release of results: 8-K with item 2.02, and Benzinga's
    list from 2015."""

    def make():
        p = ctx.p
        f = ctx.events(
            "clean/sec/filings.parquet",
            ["cik", "items", "filed"],
            where=(pl.col("form") == "8-K") & pl.col("items").str.contains("2.02", literal=True),
        )
        k = pl.read_parquet(config.DATA_DIR / "clean/sec/security_ciks.parquet")
        mine = pl.DataFrame({"security_id": list(p.ids), "_i": np.arange(p.N)})
        f = f.join(k.join(mine, on="security_id").select("cik", "_i", "first", "last"), on="cik")
        f = f.filter(
            (pl.col("first").is_null() | (pl.col("filed") >= pl.col("first")))
            & (pl.col("last").is_null() | (pl.col("filed") <= pl.col("last")))
        )
        b = ctx.events(REPORTS, ["date", "actual_eps"])
        b = b.filter((pl.col("date") >= pl.date(2015, 1, 1)) & pl.col("actual_eps").is_not_null())
        ev = np.zeros(p.ret.shape, bool)
        ev[f["_t"], f["_i"]] = True
        ev[b["_t"], b["_i"]] = True
        last = np.full(p.N, -999)
        for t in range(p.T):
            new = ev[t] & (t - last > GAP)
            last[new] = t
            ev[t] = new
        return ev

    return ctx.get("daily__results", make)


def peers_have_spoken(ctx, longest: int = 63) -> np.ndarray:
    """Mean reaction of 20 similar companies since a stock's own last release of results, weighted by how near
    its next one is: nothing for 10 sessions, full weight from the 45th to the 90th."""
    p, ev = ctx.p, _results(ctx)
    m = factors.model(ctx, "core")
    with np.errstate(invalid="ignore", divide="ignore"):
        v = np.clip(m.day_resid / m.specific_risk(), -8, 8)
    v = np.where(ev, np.nan_to_num(v), 0)
    zero = np.zeros((1, p.N))
    cv = np.vstack([zero, np.cumsum(v, 0, np.float64)])  # row r: all before session r
    cn = np.vstack([zero.astype(np.float32), np.cumsum(ev, 0, np.float32)])
    del v
    last, before = np.full(p.ret.shape, -1, np.int32), np.full(p.N, -1, np.int32)
    for t in range(p.T):
        before[ev[t]] = t
        last[t] = before
    x = np.full(p.ret.shape, np.nan, np.float32)
    for s in text_links(ctx).segments:
        if not s.src.size:
            continue
        for t in range(s.row0, s.row1):
            lo = np.minimum(np.maximum(last[t, s.src] + 1, t - longest), t)
            dv = np.add.reduceat(cv[t, s.dst] - cv[lo, s.dst], s.starts)
            dn = np.add.reduceat(cn[t, s.dst] - cn[lo, s.dst], s.starts)
            x[t, s.usrc] = np.where(dn > 0, dv / np.maximum(dn, 1), 0)
    del cv, cn
    gc.collect()
    age = np.arange(p.T)[:, None] - last
    due = np.where((last < 0) | (age > 90), 0, np.clip((age - 10) / 35, 0, 1)).astype(np.float32)
    return due * without(ctx, x, week=move(ctx, 5), month=move(ctx, 21))


# --------------------------------------------------------------------------- the members


@dataclass(frozen=True)
class Member:
    """One score of the book. A new one needs its function above and a line in ``VERSIONS``."""

    name: str
    test: int  # its number in the alpha lab
    make: Callable[[Ctx], np.ndarray]
    sign: int = 1  # -1: a large value means sell
    transform: str = "rank"  # or "z", as in the lab

    def score(self, ctx) -> np.ndarray:
        """(T, N) float32, larger means buy."""
        with np.errstate(all="ignore"):
            return np.asarray(self.sign * self.make(ctx)).astype(np.float32)


# The members of each version of the book, all with the same weight. A version that was published is never
# changed: new members make a new one (docs/alpha_research/daily1/book_freeze.md has the rule)
VERSIONS: dict[int, tuple[Member, ...]] = {
    1: (
        Member("slow_evidence", 306, slow_evidence),
        Member("slow_spill", 299, slow_spill),
        Member("leverage_after_big_moves", 197, leverage_after_big_moves),
        Member("short_share", 151, short_share, sign=-1),
        Member("figures_against_peers", 267, figures_against_peers),
        Member("peers_momentum", 65, peers_momentum),
        Member("peers_have_spoken", 232, peers_have_spoken),
        Member("slow_four", 240, slow_four),
        Member("cash_once", 207, cash_once, transform="z"),
        Member("night_share", 274, night_share),
    ),
}
VERSION = 1  # the one that is frozen
