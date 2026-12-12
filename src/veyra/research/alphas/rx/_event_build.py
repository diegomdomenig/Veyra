"""Builders for the event-spillover relationship alphas (``rx/event.py``).

Event panels laid on the research panel's (T, N) grid, each point in time:

- earnings announcements: the session an 8-K item 2.02 is known from (``ctx.fund
  ("earnings_ann")``, acceptance before 15:30 ET counts that session, else the next) or the
  Benzinga ``known_best`` session; EPS and revenue surprises from Benzinga (consensus at the
  release, so known at the release);
- expected announcements: a firm announced in the matching window a year (252 sessions)
  earlier and has not announced in the last ``recent`` sessions;
- return shocks: |market-model residual| > k sigma with dollar volume > m x its 60-session
  typical level (both measured on sessions before t);
- insider purchase / sale clusters (Form 4 open-market P and S codes, by filing acceptance),
  8-K item events and short-interest changes (by FINRA publication).

Row t only uses information known at the close of session t.
"""

from __future__ import annotations

import warnings

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops

BZ_PATH = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
EVENTS_PATH = config.DATA_DIR / "clean" / "sec" / "events.parquet"
INSIDER_PATH = config.DATA_DIR / "clean" / "sec" / "insider_trades.parquet"
SI_PATH = config.DATA_DIR / "clean" / "finra" / "short_interest.parquet"


def _rows(p, dates: np.ndarray) -> np.ndarray:
    """Panel row of the first session on or after each date (T if after the panel)."""
    d = np.asarray(dates).astype("datetime64[D]")
    return np.searchsorted(p.dates.astype("datetime64[D]"), d, side="left")


def _pos(p) -> dict[str, int]:
    return {s: i for i, s in enumerate(p.ids)}


def _cik_cols(p) -> dict[str, list[int]]:
    out: dict[str, list[int]] = {}
    for j, c in enumerate(p.cik):
        if c:
            out.setdefault(str(c).zfill(10), []).append(j)
    return out


def _scatter(p, rows: np.ndarray, cols: np.ndarray, vals: np.ndarray, how: str = "sum"):
    """(T, N) array with ``vals`` placed at (rows, cols); duplicates summed (or max)."""
    out = np.zeros((p.T, p.N))
    ok = (rows >= 0) & (rows < p.T) & (cols >= 0)
    r, c, v = rows[ok], cols[ok], vals[ok]
    if how == "sum":
        np.add.at(out, (r, c), v)
    else:
        np.maximum.at(out, (r, c), v)
    return out


# --------------------------------------------------------------------------- returns


def abnormal(c) -> np.ndarray:
    """Market-adjusted log return (own minus the equal-weighted member market)."""
    return c.get("rx_event_ar", lambda: c.lr - np.log1p(c.mkt)[:, None])


def resid(c) -> np.ndarray:
    """Market-model residual log return, beta from the 252 sessions through t-1."""

    def f():
        m = np.log1p(c.mkt)[:, None]
        b = ops.delay(c.beta, 1)
        return c.lr - np.where(np.isfinite(b), b, 1.0) * m

    return c.get("rx_event_resid", f)


# --------------------------------------------------------------------------- earnings


def ea_sec(c) -> np.ndarray:
    """(T, N) float 1/0: an 8-K item 2.02 is first known at session t (NaN: no bar)."""

    def f():
        x = c.fund("earnings_ann")
        prev = ops.delay(x, 1)
        new = np.isfinite(x) & ~(np.isfinite(prev) & (x == prev))
        return np.where(np.isfinite(c.p.ret), new.astype(np.float64), np.nan)

    return c.get("rx_event_ea_sec", f)


def bz(c) -> dict[str, np.ndarray]:
    """Benzinga releases on the grid at their ``known_best`` session: ``ea`` (1/0),
    ``eps_s`` (EPS surprise over the previous close, split-consistent raw values), ``rev_s``
    (revenue surprise percent), NaN where there is no release that session."""

    def f():
        p = c.p
        pos = _pos(p)
        e = (
            pl.read_parquet(
                BZ_PATH,
                columns=[
                    "security_id",
                    "known_best",
                    "actual_eps_raw",
                    "estimated_eps_raw",
                    "revenue_surprise_percent",
                    "date",
                ],
            )  # fmt: skip
            .filter(pl.col("security_id").is_in(list(pos)) & pl.col("known_best").is_not_null())
            .filter(pl.col("date") <= pl.col("known_best"))  # released by then
        )
        rows = _rows(p, e["known_best"].to_numpy())
        cols = np.array([pos[s] for s in e["security_id"].to_list()], dtype=np.int64)
        ok = rows < p.T
        rows, cols, e = rows[ok], cols[ok], e.filter(pl.Series(ok))
        ea = _scatter(p, rows, cols, np.ones(rows.size), "max")
        close = p.close.astype(np.float64)
        prevc = close[np.clip(rows - 1, 0, None), cols]
        with np.errstate(invalid="ignore", divide="ignore"):
            es = (e["actual_eps_raw"].to_numpy() - e["estimated_eps_raw"].to_numpy()) / prevc
        es = np.clip(np.where(np.isfinite(es), es, np.nan), -0.2, 0.2)
        rs = np.clip(e["revenue_surprise_percent"].to_numpy().astype(np.float64), -1, 1)
        eps_s = np.full((p.T, p.N), np.nan)
        rev_s = np.full((p.T, p.N), np.nan)
        eps_s[rows, cols] = es
        rev_s[rows, cols] = rs
        fin = np.isfinite(p.ret)
        return np.stack([np.where(fin, ea, np.nan), eps_s, rev_s])

    arr = c.get("rx_event_bz", f)
    return {"ea": arr[0], "eps_s": arr[1], "rev_s": arr[2]}


def ea_any(c) -> np.ndarray:
    """Union of the SEC and Benzinga announcement sessions (a Benzinga release within two
    sessions after an 8-K one is the same release and not counted again)."""

    def f():
        s = np.nan_to_num(ea_sec(c))
        b = np.nan_to_num(bz(c)["ea"])
        near = ops.ts_sum(s, 3, 1) > 0
        u = np.where((s > 0) | ((b > 0) & ~near), 1.0, 0.0)
        return np.where(np.isfinite(c.p.ret), u, np.nan)

    return c.get("rx_event_ea_any", f)


def expected(ea: np.ndarray, ahead: int = 10, recent: int = 40, lag: int = 252,
             slack: int = 3) -> np.ndarray:  # fmt: skip
    """1 where the name announced in rows (t-lag-slack, t-lag+ahead+slack] (so it is
    expected in the next ~``ahead`` sessions) and has not announced in the last ``recent``
    sessions; else 0."""
    e = np.nan_to_num(ea)
    win = ops.ts_sum(e, ahead + 2 * slack, 1)
    pred = np.nan_to_num(ops.delay(win, lag - ahead - slack)) > 0
    rec = np.nan_to_num(ops.ts_sum(e, recent, 1)) > 0
    return (pred & ~rec).astype(np.float64)


def event_window(ev: np.ndarray, val: np.ndarray, w: int) -> tuple[np.ndarray, np.ndarray]:
    """(sum of ``val`` over event sessions in the last w rows, count of events) per name;
    the sum is NaN where there was no event."""
    e = np.nan_to_num(ev)
    s = ops.ts_sum(np.where(e > 0, np.nan_to_num(val), 0.0), w, 1)
    n = ops.ts_sum(e, w, 1)
    with np.errstate(invalid="ignore"):
        return np.where(n > 0, s, np.nan), n


# --------------------------------------------------------------------------- shocks


def shocks(c, k: float = 3.0, m: float = 2.0, vol_w: int = 60) -> np.ndarray:
    """Market-model residual on shock sessions (|resid| > k sigma and dollar volume > m x
    its typical level, both over the ``vol_w`` sessions before t), else 0; NaN no bar."""

    def f():
        r = resid(c)
        sd = ops.delay(ops.ts_std(r, vol_w), 1)
        with np.errstate(divide="ignore", invalid="ignore"):
            ldv = np.log(np.where(c.p.dv > 0, c.p.dv, np.nan))
        typ = ops.delay(ops.ts_mean(ldv, vol_w), 1)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            hit = (np.abs(r) > k * sd) & (ldv > typ + np.log(m))
        return np.where(np.isfinite(r), np.where(hit, r, 0.0), np.nan)

    return c.get(f"rx_event_shock_{k}_{m}_{vol_w}", f)


# --------------------------------------------------------------------------- insiders


def insider(c) -> dict[str, np.ndarray]:
    """Open-market insider trades by filing session (Form 4 accepted after 15:30 ET counts
    from the next session): ``buy``/``sell`` = number of distinct insiders buying/selling,
    ``net`` = (buy - sell) dollar value over the session's dollar volume."""

    def f():
        p = c.p
        cc = _cik_cols(p)
        df = (
            pl.scan_parquet(INSIDER_PATH)
            .filter(
                pl.col("code").is_in(["P", "S"])
                & ~pl.col("derivative")
                & (pl.col("form") == "4")
                & pl.col("issuer_cik").is_in(list(cc))
                & (pl.col("known") >= pl.date(2004, 1, 1))
            )  # fmt: skip
            .with_columns((pl.col("shares") * pl.col("price")).alias("val"))
            .group_by("issuer_cik", "known", "code")
            .agg(pl.col("owner_cik").n_unique().alias("n"), pl.col("val").sum())
            .collect()
        )
        rows = _rows(p, df["known"].to_numpy())
        buy = np.zeros((p.T, p.N))
        sell = np.zeros((p.T, p.N))
        net = np.zeros((p.T, p.N))
        ciks = df["issuer_cik"].to_list()
        codes = df["code"].to_list()
        nn = df["n"].to_numpy().astype(np.float64)
        vv = np.nan_to_num(df["val"].to_numpy().astype(np.float64))
        for i in range(df.height):
            t = rows[i]
            if t >= p.T:
                continue
            for j in cc[ciks[i]]:
                if codes[i] == "P":
                    buy[t, j] += nn[i]
                    net[t, j] += vv[i]
                else:
                    sell[t, j] += nn[i]
                    net[t, j] -= vv[i]
        fin = np.isfinite(p.ret)
        dv = np.where(p.dv > 0, p.dv, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            netn = net / ops.ts_mean(dv, 21)
        return np.stack([np.where(fin, buy, np.nan), np.where(fin, sell, np.nan),
                         np.where(fin, np.nan_to_num(netn), np.nan)])  # fmt: skip

    arr = c.get("rx_event_insider", f)
    return {"buy": arr[0], "sell": arr[1], "net": arr[2]}


# --------------------------------------------------------------------------- 8-K events


def k8(c, types: tuple[str, ...]) -> np.ndarray:
    """(T, N) count of the given event types first known at session t (NaN: no bar)."""
    key = "rx_event_k8_" + "_".join(types)

    def f():
        p = c.p
        pos = _pos(p)
        df = (
            pl.scan_parquet(EVENTS_PATH)
            .filter(
                pl.col("event_type").is_in(list(types))
                & ~pl.col("amendment")
                & pl.col("security_id").is_in(list(pos))
            )  # fmt: skip
            .select("security_id", "known", "accn")
            .unique(["security_id", "accn"])
            .collect()
        )
        rows = _rows(p, df["known"].to_numpy())
        cols = np.array([pos[s] for s in df["security_id"].to_list()], dtype=np.int64)
        out = _scatter(p, rows, cols, np.ones(rows.size))
        return np.where(np.isfinite(p.ret), out, np.nan)

    return c.get(key, f)


# --------------------------------------------------------------------------- news


NEWS_PATH = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"


def news(c, max_tickers: int = 3) -> np.ndarray:
    """(T, N) number of Benzinga articles tagged to the name (with at most ``max_tickers``
    tickers) that are known at session t (NaN: no bar)."""

    def f():
        p = c.p
        pos = _pos(p)
        df = (
            pl.scan_parquet(NEWS_PATH)
            .filter(pl.col("security_id").is_in(list(pos)) & (pl.col("n_tickers") <= max_tickers))
            .group_by("security_id", "known")
            .len()
            .collect()
        )
        rows = _rows(p, df["known"].to_numpy())
        cols = np.array([pos[s] for s in df["security_id"].to_list()], dtype=np.int64)
        out = _scatter(p, rows, cols, df["len"].to_numpy().astype(np.float64))
        return np.where(np.isfinite(p.ret), out, np.nan)

    return c.get(f"rx_event_news_{max_tickers}", f)


NEWS_TEXT_PATH = config.DATA_DIR / "clean" / "benzinga" / "news.parquet"

#: headline classes (Benzinga titles): analyst rating changes and company guidance changes
HEADLINES = {
    "upgrade": r"(?i)\bupgrade[sd]?\b",
    "downgrade": r"(?i)\bdowngrade[sd]?\b",
    "guide_up": r"(?i)\b(raises|boosts|increases|lifts|ups)\b.*\b(guidance|outlook|forecast)",
    "guide_down": r"(?i)\b(lowers|cuts|reduces|slashes)\b.*\b(guidance|outlook|forecast)",
    "pt_up": r"(?i)\braises (its )?price target",
    "pt_down": r"(?i)\b(lowers|cuts) (its )?price target",
}


def headlines(c) -> dict[str, np.ndarray]:
    """(T, N) counts of Benzinga headlines of each ``HEADLINES`` class tagged to the name
    (articles with at most 2 tickers), by the session they are known."""

    def f():
        p = c.p
        pos = _pos(p)
        tk = (
            pl.scan_parquet(NEWS_PATH)
            .filter(pl.col("security_id").is_in(list(pos)) & (pl.col("n_tickers") <= 2))
            .select("id", "security_id", "known")
        )
        txt = pl.scan_parquet(NEWS_TEXT_PATH).select("id", "title")
        df = (
            tk.join(txt, on="id")
            .with_columns([pl.col("title").str.contains(v).alias(k) for k, v in HEADLINES.items()])
            .filter(pl.any_horizontal(list(HEADLINES)))
            .unique(["security_id", "id"])
            .collect()
        )
        rows = _rows(p, df["known"].to_numpy())
        cols = np.array([pos[s] for s in df["security_id"].to_list()], dtype=np.int64)
        fin = np.isfinite(p.ret)
        out = []
        for k in HEADLINES:
            v = df[k].to_numpy().astype(np.float64)
            out.append(np.where(fin, _scatter(p, rows, cols, v), np.nan))
        return np.stack(out)

    arr = c.get("rx_event_headlines", f)
    return dict(zip(HEADLINES, arr, strict=True))


# --------------------------------------------------------------------------- short interest


def short_interest(c) -> np.ndarray:
    """Log change of short interest between consecutive reports, placed on the session
    the report is known (FINRA ``known``), NaN otherwise."""

    def f():
        p = c.p
        pos = _pos(p)
        df = (
            pl.scan_parquet(SI_PATH)
            .filter(pl.col("security_id").is_in(list(pos)) & (pl.col("prev_short_interest") > 0)
                    & (pl.col("short_interest") > 0))  # fmt: skip
            .select("security_id", "known",
                    (pl.col("short_interest") / pl.col("prev_short_interest")).log().alias("d"))
            .collect()
        )  # fmt: skip
        rows = _rows(p, df["known"].to_numpy())
        cols = np.array([pos[s] for s in df["security_id"].to_list()], dtype=np.int64)
        ok = rows < p.T
        out = np.full((p.T, p.N), np.nan)
        out[rows[ok], cols[ok]] = np.clip(df["d"].to_numpy()[ok], -2, 2)
        return out

    return c.get("rx_event_si", f)
