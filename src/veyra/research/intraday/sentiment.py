"""Does a change in a company's news tone predict its return, beyond the tone itself? (2027-01-01)

    python -m veyra.research.intraday.sentiment build            # tone of every article, no returns
    python -m veyra.research.intraday.sentiment check            # coverage and distributions, no returns
    python -m veyra.research.intraday.sentiment explore          # every variant tried, 2012-2021
    python -m veyra.research.intraday.sentiment test             # the short list for the later check, 2012-2021
    python -m veyra.research.intraday.sentiment test --window cf # the single look at 2022-2023

Definitions, signs and results: ``docs/alpha_research/sentiment/results.md``. Output goes to
``data/research/intraday/sentiment/`` only; the round-3 ledger is not touched.

**Articles** (``articles/<year>.parquet``): one row per article and security of the universe, at most five
tickers, with the counts of ``sentiment_text`` and no text. ``ts``: when its stored version was complete, the
later of ``published`` and ``last_updated``; known one minute after (``r3_data._on_session``). ``late``: revised
more than 30 minutes after publication, counts for history but never triggers. Articles inserted
days later (``id_lag_days`` of 2 or more) are left out. ``dup``: the words of the headline repeat an article on
the same name of the five days before.

**Tone of an article** ``a``: headline score and body score, each over its standard deviation among
stories of 2010-2011 (``SCALE``, fixed), cut at +-3 and averaged; without a readable body the headline's.
"""

from __future__ import annotations

import argparse
import gc
import logging
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import r3
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R
from veyra.research.intraday import sentiment_text as T

log = logging.getLogger(__name__)

ROOT = config.DATA_DIR / "research" / "intraday" / "sentiment"
BZ = config.DATA_DIR / "clean" / "benzinga"
FIRST = 2010
MAX_TICKERS = 5
WORKERS = 4
SAME, SAME_DAYS = 0.7, 5  # share of headline words in common; days
MIN_BODY = 30  # words
# standard deviations of the two scores among first-time stories of 2010-2011, from ``build``'s output
SCALE = {"h": 0.473, "b": 1.562}


def articles_path(year: int):
    return ROOT / "articles" / f"{year}.parquet"


# --------------------------------------------------------------------------- build


def _members() -> pl.DataFrame:
    return pl.scan_parquet(config.universe_path()).select("security_id").unique().collect()


def _score(args) -> pl.DataFrame:
    year, ids = args
    lo, hi = min(ids), max(ids)
    x = (
        pl.scan_parquet(BZ / "news.parquet").filter(pl.col("id").is_between(lo, hi))
        .select("id", "title", "channels").collect()
        .join(pl.DataFrame({"id": ids}), on="id", how="semi")
    )  # fmt: skip
    b = (
        pl.scan_parquet(BZ / "news_body" / f"{year}.parquet").filter(pl.col("id").is_between(lo, hi))
        .collect().join(x.select("id"), on="id", how="semi")
    )  # fmt: skip
    x = x.join(b, on="id", how="left")
    out = []
    for i, t, ch, body in x.select("id", "title", "channels", "body").iter_rows():
        out.append({"id": i, "kind": T.kind(t, ch), "topic": T.topic(ch), **T.scores(t, body)})
    return pl.DataFrame(out, schema_overrides={k: pl.Float32 for k in ("hp", "hn", "bp", "bn")})


def _repeats(x: pl.DataFrame) -> pl.Series:
    """Whether the headline repeats one on the same name of the days before (``x``: security_id, ts,
    title, sorted by both)."""
    out, sid, past = [], None, []
    for s, ts, t in x.select("security_id", "ts", "title").iter_rows():
        if s != sid:
            sid, past = s, []
        w = T.title_words(t)
        past = [(u, v) for u, v in past if (ts - u).days < SAME_DAYS][-12:]
        out.append(any(len(w & v) >= SAME * max(len(w | v), 1) for _, v in past))
        past.append((ts, w))
    return pl.Series("dup", out, pl.Boolean)


def build_year(year: int, pool: ProcessPoolExecutor) -> None:
    win = pl.col("published").dt.year() == year
    a = (
        pl.scan_parquet(BZ / "news.parquet").filter(win & (pl.col("id_lag_days") < 2))
        .select("id", "title", "last_updated",
                late=(pl.col("last_updated") - pl.col("published")) > pl.duration(minutes=30))
    )  # fmt: skip
    x = (
        pl.scan_parquet(BZ / "news_tickers.parquet")
        .filter(win & pl.col("security_id").is_not_null() & (pl.col("n_tickers") <= MAX_TICKERS))
        .select("id", "security_id", "published", "n_tickers").unique(["id", "security_id"])
        .join(a, on="id").collect().join(_members(), on="security_id", how="semi")
        .with_columns(ts=pl.max_horizontal("published", "last_updated"), late=pl.col("late").fill_null(False))
        .sort("security_id", "ts", "id")
    )  # fmt: skip
    x = x.with_columns(_repeats(x)).drop("title", "last_updated")
    ids = x["id"].unique().sort().to_list()
    n = max(len(ids) // 24, 1)
    s = pl.concat(list(pool.map(_score, [(year, ids[i : i + n]) for i in range(0, len(ids), n)])))
    x = x.join(s, on="id").with_columns(lexicon=pl.lit(T.LEXICON, pl.Int16))
    write_parquet_atomic(x.sort("ts", "id", "security_id"), articles_path(year))
    log.info("sentiment %d: %d articles, %d rows", year, len(ids), x.height)


def build(years: list[int], again: bool = False) -> None:
    with ProcessPoolExecutor(WORKERS) as pool:
        for y in years:
            p = articles_path(y)
            if p.exists() and not again and pl.scan_parquet(p).select("lexicon").head(1).collect().item() == T.LEXICON:
                continue
            build_year(y, pool)
            gc.collect()


# --------------------------------------------------------------------------- tone of an article


def articles(years: list[int], tickers: int = 2, kinds: tuple[str, ...] = ("story",), parts: str = "hb",
             dup: bool = False, usual: bool = False) -> pl.DataFrame:  # fmt: skip
    """Articles of the years with their tone ``a``, session ``s`` and minute ``t``, by name and time.
    ``parts``: headline and body ("hb"), or one of them. ``usual``: less the average tone of its topic in
    the calendar year before (a contract is always good news, a lawsuit never)."""
    x = toned(pl.scan_parquet([articles_path(y) for y in years]), tickers, kinds, parts, dup)
    x = x.filter(pl.col("session").dt.year() <= max(years))
    if usual:
        y = pl.col("session").dt.year()
        m = x.group_by("topic", y=y + 1).agg(m=pl.col("a").mean())
        x = x.with_columns(y=y).join(m, on=["topic", "y"], how="left").with_columns(a=pl.col("a") - pl.col("m"))
        x = x.drop("m", "y").drop_nulls("a")
    return x.sort("security_id", "s", "t", "id")


def toned(x: pl.LazyFrame, tickers: int, kinds: tuple[str, ...], parts: str = "hb", dup: bool = False) -> pl.DataFrame:
    """Those rows of the article tables ``x`` that count, with ``a``, ``session``, ``s`` and ``t``."""
    x = x.filter((pl.col("n_tickers") <= tickers) & pl.col("kind").is_in(list(kinds)))
    if not dup:
        x = x.filter(~pl.col("dup"))
    h = (10.0 * (pl.col("hp") - pl.col("hn")) / (pl.col("hw") + 5.0) / SCALE["h"]).clip(-3, 3)
    b = (100.0 * (pl.col("bp") - pl.col("bn")) / (pl.col("bw") + 30.0) / SCALE["b"]).clip(-3, 3)
    b = pl.when(pl.col("bw") >= MIN_BODY).then(b)
    a = {"h": h, "b": b, "hb": pl.coalesce((h + b) / 2, h)}[parts]
    x = x.select("id", "security_id", "ts", "late", "kind", "topic", a=a.cast(pl.Float64)).drop_nulls("a").collect()
    return RD._on_session(x).join(r3.calendar().select(pl.col("date").alias("session"), "s"), on="session")


# --------------------------------------------------------------------------- signals

TIMES = ("open", "close", "day")
LAST_OPEN, LAST_CLOSE, DAY = -5, 370, (10, 330)  # 09:25, 15:40, stories known 09:40 to 15:00
SPAN = {5: 1, 20: 2, 60: 3}  # sessions of the own average: fewest earlier articles
_K = 100_000


class _Runs:
    """Sums of ``a`` over the articles of a group in a range of sessions. ``g``: group number,
    ``s``: session, sorted by both."""

    def __init__(self, g: np.ndarray, s: np.ndarray, a: np.ndarray) -> None:
        self.key = g.astype(np.int64) * _K + s
        self.c = [np.concatenate([[0.0], np.cumsum(v)]) for v in (np.ones(a.size), a, a * a)]

    def at(self, g: np.ndarray, s: np.ndarray) -> np.ndarray:
        """Position of the first article of the group in session ``s`` or later."""
        return np.searchsorted(self.key, g.astype(np.int64) * _K + np.maximum(s, 0))

    def stats(self, lo: np.ndarray, hi: np.ndarray, least: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        n, m, q = (c[hi] - c[lo] for c in self.c)
        with np.errstate(invalid="ignore", divide="ignore"):
            mean = np.round(np.where(n >= least, m / n, np.nan), 9)  # an average of zeros is zero
            sd = np.sqrt(np.maximum(q / n - (m / n) ** 2, 0) * n / (n - 1))
        return n, mean, np.where(n >= max(least, 2), sd, np.nan)


def signals(x: pl.DataFrame, when: str, sector: pl.DataFrame, wait: int = 5) -> pl.DataFrame:
    """One row per decision with every signal of ``docs/alpha_research/sentiment/results.md`` (section 2).

    ``open``: the stories since the last 16:00, at 09:25; ``close``: the same at 15:40; ``day``: the first
    story of the session from 09:40 to 15:00, ``wait`` minutes after it is known. Nothing of the
    decision's own session enters the averages over earlier articles."""
    names, g = np.unique(x["security_id"].to_numpy().astype(str), return_inverse=True)
    s, t, a = x["s"].to_numpy().astype(np.int64), x["t"].to_numpy().astype(np.int64), x["a"].to_numpy()
    late = x["late"].to_numpy()
    R_ = _Runs(g, s, a)
    i = np.arange(a.size)
    if when == "day":
        ok = ~late & (t >= DAY[0]) & (t <= DAY[1])
    else:
        ok = ~late & (t <= (LAST_OPEN if when == "open" else LAST_CLOSE))
    j = i[ok]
    k = R_.key[j]
    edge = np.flatnonzero(np.r_[True, k[1:] != k[:-1]])
    # the first story of the day, or the newest before the auction
    j = j[edge] if when == "day" else j[np.r_[edge[1:] - 1, j.size - 1]]
    G, S = g[j], s[j]
    first = R_.at(G, S)  # the session's first article
    out = {"i": j, "L0": a[j]}
    lo = j if when == "day" else first
    out["n"], out["Lm"], _ = R_.stats(lo, j + 1, 1)
    for w, least in SPAN.items():
        n, m, sd = R_.stats(R_.at(G, S - w), first, least)
        out[f"b{w}"] = m
        if w == 60:
            out["n60"], out["sd60"] = n, np.where(n >= 5, np.maximum(sd, 0.3), np.nan)
    prev = first - 1
    has = (prev >= 0) & (g[np.maximum(prev, 0)] == G)
    has &= S - s[np.maximum(prev, 0)] <= 60
    out["prev"] = np.where(has, a[np.maximum(prev, 0)], np.nan)
    # slow: the last five sessions, this one included, against the 55 before
    out["m5"] = R_.stats(R_.at(G, S - 4), j + 1, 2)[1]
    out["m55"] = R_.stats(R_.at(G, S - 60), R_.at(G, S - 4), 3)[1]
    out["d5"] = R_.stats(R_.at(G, S - 4), j + 1, 3)[2]
    out["d55"] = R_.stats(R_.at(G, S - 60), R_.at(G, S - 4), 5)[2]
    e = pl.DataFrame({"security_id": names[G], "s": S, "session": x["session"].to_numpy()[j],
                      "t_news": t[j], "topic": x["topic"].to_numpy()[j], "id": x["id"].to_numpy()[j], **out})  # fmt: skip
    tt = {"open": pl.lit(LAST_OPEN), "close": pl.lit(LAST_CLOSE), "day": pl.col("t_news") + wait}[when]
    e = e.with_columns(t=tt.cast(pl.Int32), s=pl.col("s").cast(pl.Int32))
    e = e.join(sector, on=["security_id", "s"], how="inner")  # members of the session only
    # tone of the sector's articles in the sessions before
    y = x.join(sector, on=["security_id", "s"], how="inner").filter(pl.col("sector").is_not_null())
    sec = sorted(y["sector"].unique().to_list())
    num = {k: v for v, k in enumerate(sec)}
    y = y.with_columns(g=pl.col("sector").replace_strict(num, return_dtype=pl.Int64)).sort("g", "s")
    Q = _Runs(y["g"].to_numpy(), y["s"].to_numpy().astype(np.int64), y["a"].to_numpy())
    eg = e["sector"].replace_strict(num, default=len(sec), return_dtype=pl.Int64).fill_null(len(sec)).to_numpy()
    es = e["s"].to_numpy().astype(np.int64)
    s5 = Q.stats(Q.at(eg, es - 5), Q.at(eg, es), 10)[1]
    s60 = Q.stats(Q.at(eg, es - 60), Q.at(eg, es), 50)[1]
    e = e.with_columns(s5=pl.Series(s5), s60=pl.Series(s60)).with_columns(pl.col(pl.Float64).fill_nan(None))
    L = pl.col("L0")
    return e.with_columns(
        C5=L - pl.col("b5"), C20=L - pl.col("b20"), C60=L - pl.col("b60"), CP=L - pl.col("prev"),
        M20=pl.col("Lm") - pl.col("b20"), M60=pl.col("Lm") - pl.col("b60"),
        Z60=(L - pl.col("b60")) / pl.col("sd60"), LS=L - pl.col("s5"),
        P60=(L - pl.col("b60")) - (pl.col("s5") - pl.col("s60")),
        SLOW=pl.col("m5") - pl.col("m55"), DIS=pl.col("d55") - pl.col("d5"),
        nv=pl.col("n") / ((pl.col("n60") + 1) / 60),
    )  # fmt: skip


def sectors(years: list[int]) -> pl.DataFrame:
    """Sector ETF and the two betas of every member-session; no return is read."""
    return pl.concat([
        pl.read_parquet(R.days_path(y), columns=["security_id", "s", "sector", "member", "beta", "beta_sec"])
        .filter(pl.col("member")).drop("member") for y in years
    ])  # fmt: skip


def cutoffs(e: pl.DataFrame, col: str, q: float) -> pl.DataFrame:
    """Per year the ``q`` and ``1 - q`` quantiles of the signal in the year before."""
    return (
        e.group_by(y=pl.col("session").dt.year() + 1)
        .agg(lo=pl.col(col).quantile(q), hi=pl.col(col).quantile(1 - q))
    )  # fmt: skip


def check(years: list[int]) -> None:
    """Coverage and distributions; no return is read."""
    x = articles(years)
    z = x.group_by(y=pl.col("session").dt.year()).agg(
        pl.len(), names=pl.col("security_id").n_unique(), mean=pl.col("a").mean(), sd=pl.col("a").std(),
        zero=(pl.col("a") == 0).mean(), neg=(pl.col("a") < 0).mean(), late=pl.col("late").mean()).sort("y")  # fmt: skip
    print(z)
    sec = sectors([y for y in years if y >= 2011])
    for w in TIMES:
        e = signals(x, w, sec)
        r = e.group_by(y=pl.col("session").dt.year()).agg(
            pl.len(), *[pl.col(c).count().alias("n_" + c) for c in ("C5", "C20", "C60", "SLOW", "DIS")],
            *[pl.col(c).quantile(q).round(2).alias(f"{c}_{int(q * 100)}") for c in ("L0", "C20") for q in (0.2, 0.5, 0.8)],
            corr=pl.corr("L0", "C20")).sort("y")  # fmt: skip
        print(w, r)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["build", "check", "test", "explore"])
    ap.add_argument("--years", default="2010-2021")
    ap.add_argument("--again", action="store_true")
    ap.add_argument("--window", default="ex", choices=["ex", "cf"])
    a = ap.parse_args()
    if a.cmd in ("test", "explore"):
        from veyra.research.intraday import sentiment_test as S

        if a.cmd == "explore":
            return S.explore()
        ys = S.years_of(a.window)
        build(list(range(ys[0] - 2, ys[-1] + 1)))
        return S.show(*S.final(a.window))
    lo, _, hi = a.years.partition("-")
    years = list(range(int(lo), int(hi or lo) + 1))
    {"build": lambda: build(years, a.again), "check": lambda: check(years)}[a.cmd]()


if __name__ == "__main__":
    main()
