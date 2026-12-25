"""News and analyst event tables for the EV news alphas (``dx/ev_news.py``).

- Jev scores (``veyra.news.jev.cached()``, anonymised text, no new LLM calls): one row per
  (Benzinga article, security) for articles with at most two tickers, 2012-2021. Placed at
  the article's ``known`` session from ``news_tickers.parquet`` (published before 15:30 ET,
  12:30 on early closes: that session, else the next).
- Analyst actions parsed from Benzinga analyst headlines by the intraday round
  (``data/research/intraday/r2_earnings/analyst_articles.parquet``: broker, action +1 up /
  -1 down, New York publication time ``ny``); placed by the same cutoff rule (15:30, 12:30 on
  early closes), never before the article's ``known`` in ``news.parquet``. Headline text is
  never read or kept here.
- 8-K filings (``events.parquet``, ``8k_*`` types) at their ``known`` session.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.dx import _ev_common as E

NT_PATH = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
ANALYST_PATH = (
    config.DATA_DIR / "research" / "intraday" / "r2_earnings" / "analyst_articles.parquet"
)
EVENTS_PATH = config.DATA_DIR / "clean" / "sec" / "events.parquet"
NEWS_PATH = config.DATA_DIR / "clean" / "benzinga" / "news.parquet"


@lru_cache(maxsize=1)
def jev() -> pl.DataFrame:
    """Jev answers with the article's known session: security_id, known, dir (P(up) -
    P(down)), dconf, mat (0-3), cat, sent (P(positive) - P(negative)), surp (0-4), nov."""
    from veyra.news import jev as J

    d = J.cached().select(
        "id", "security_id",
        (pl.col("direction_p_up") - pl.col("direction_p_down")).alias("dir"),
        pl.col("direction_conf").alias("dconf"),
        pl.col("materiality").cast(pl.Float64).alias("mat"),
        pl.col("category").alias("cat"),
        (pl.col("sentiment_p_positive") - pl.col("sentiment_p_negative")).alias("sent"),
        pl.col("surprise").cast(pl.Float64).alias("surp"),
        pl.col("novelty").alias("nov"),
    ).unique(["id", "security_id"])  # fmt: skip
    nt = pl.scan_parquet(NT_PATH).select("id", "security_id", "known").collect()
    return d.join(nt.unique(["id", "security_id"]), on=["id", "security_id"], how="inner")


def _lay(p, df: pl.DataFrame, val: str, how: str = "sum") -> np.ndarray:
    r = E.rows(p, df["known"].to_numpy())
    c = E.cols(p, df["security_id"].to_list())
    return E.scatter(p, r, c, df[val].to_numpy().astype(np.float64), how)


def news_drift_panel(p, min_conf: float = 0.8) -> np.ndarray:
    """NW1 daily flow: sum over articles known at t of (P(up) - P(down)) x materiality,
    direction confidence >= ``min_conf``, earnings and price-commentary categories dropped."""
    d = jev().filter((pl.col("dconf") >= min_conf)
                     & ~pl.col("cat").is_in(["earnings", "price_commentary"]))  # fmt: skip
    d = d.with_columns((pl.col("dir") * pl.col("mat")).alias("v"))
    return _lay(p, d, "v")


def materiality_panels(p) -> np.ndarray:
    """Stack of (T, N): [max materiality of articles known at t (-1 none),
    sum of direction of articles with materiality >= 2 known at t]."""
    d = jev()
    mx = _lay(p, d.with_columns((pl.col("mat") + 1.0).alias("m1")), "m1", "max") - 1.0
    # directions that cancel out sum to 0, not to a float residue whose sign NW2 would read
    md = np.round(_lay(p, d.filter(pl.col("mat") >= 2), "dir"), 9)
    return np.stack([mx, md])


def k8_panel(p) -> np.ndarray:
    """(T, N) number of 8-K filings (any item, originals) known at t."""
    df = (
        pl.scan_parquet(EVENTS_PATH)
        .filter(pl.col("event_type").str.starts_with("8k_") & ~pl.col("amendment"))
        .select("security_id", "known", "accn")
        .unique(["security_id", "accn"])
        .collect()
        .with_columns(pl.lit(1.0).alias("one"))
    )
    return _lay(p, df, "one")


def analyst_articles(p) -> pl.DataFrame:
    """The parsed analyst headlines, refused when they stop before the panel's end."""
    return E.require_through(pl.read_parquet(ANALYST_PATH), "ny", p,
                             "r2_earnings analyst_articles.parquet")  # fmt: skip


def analyst_rows(p, a: pl.DataFrame) -> np.ndarray:
    """Known row of each parsed analyst headline: the cutoff rule on its New York time
    (``E.ny_session``), never before the article's ``known`` in ``news.parquet`` (which is
    later for articles Benzinga inserted days after their stated time)."""
    r = E.ny_session(p, a["ny"].to_numpy())
    k = (
        pl.scan_parquet(NEWS_PATH)
        .select("id", "known")
        .join(a.select("id").unique().lazy(), on="id", how="semi")
        .collect()
    )
    kd = a.select("id").join(k, on="id", how="left", maintain_order="left")["known"]
    kd = kd.to_numpy().astype("datetime64[D]")
    return np.maximum(r, np.where(np.isnat(kd), 0, E.rows(p, kd)))


def analyst_panel(p, action: int = -1) -> np.ndarray:
    """(T, N) number of distinct brokers with an ``action`` headline known at t."""
    a = analyst_articles(p).filter(pl.col("action") == action)
    r = analyst_rows(p, a)
    c = E.cols(p, a["security_id"].to_list())
    df = pl.DataFrame({"r": r, "c": c, "b": a["broker"].fill_null("").to_list()})
    df = df.filter((pl.col("r") < p.T) & (pl.col("c") >= 0)).unique(["r", "c", "b"])
    return E.scatter(p, df["r"].to_numpy(), df["c"].to_numpy(), 1.0)


def sentiment_panels(p, min_mat: float = 2.0) -> np.ndarray:
    """Stack (T, N): [sum of sentiment of articles with materiality >= ``min_mat`` known at t,
    their count]."""
    d = jev().filter(pl.col("mat") >= min_mat).with_columns(pl.lit(1.0).alias("one"))
    return np.stack([_lay(p, d, "sent"), _lay(p, d, "one")])


def guidance_panel(p) -> np.ndarray:
    """NW9: sum over Jev ``guidance`` articles known at t of the mean of the direction
    (P(up) - P(down)) and the centred surprise ((surprise - 2) / 2)."""
    d = jev().filter(pl.col("cat") == "guidance").drop_nulls(["dir", "surp"])
    d = d.with_columns(((pl.col("dir") + (pl.col("surp") - 2.0) / 2.0) / 2.0).alias("v"))
    return _lay(p, d, "v")


def novelty_panels(p) -> np.ndarray:
    """Stack (T, N): [number of articles known at t, number of those Jev calls new
    information]."""
    d = jev().with_columns(pl.lit(1.0).alias("one"),
                           (pl.col("nov") == "new").cast(pl.Float64).alias("new"))  # fmt: skip
    return np.stack([_lay(p, d, "one"), _lay(p, d, "new")])


def channel_panel(p, channel: str, max_tickers: int = 2) -> np.ndarray:
    """(T, N) number of Benzinga articles in ``channel`` tagged to the name (articles with at
    most ``max_tickers`` tickers) known at t. Only the channel list is read, never text."""
    ids = (pl.scan_parquet(NEWS_PATH)
           .filter(pl.col("channels").list.contains(channel))
           .select("id").collect())  # fmt: skip
    nt = (pl.scan_parquet(NT_PATH)
          .filter(pl.col("security_id").is_not_null() & (pl.col("n_tickers") <= max_tickers))
          .select("id", "security_id", "known").collect())  # fmt: skip
    d = (
        nt.join(ids, on="id", how="semi")
        .unique(["id", "security_id"])
        .with_columns(pl.lit(1.0).alias("one"))
    )
    return _lay(p, d, "one")


def legal_panel(p) -> np.ndarray:
    """(T, N) number of Jev ``legal`` articles with materiality >= 2 and a down direction
    (P(down) > P(up)) known at t."""
    d = jev().filter((pl.col("cat") == "legal") & (pl.col("mat") >= 2) & (pl.col("dir") < 0))
    return _lay(p, d.with_columns(pl.lit(1.0).alias("one")), "one")


def deal_filings_panel(p) -> np.ndarray:
    """(T, N) number of merger or tender filings and item-1.01 8-Ks known at t (the name as
    subject or filer)."""
    types = ["merger_communication", "merger_registration", "merger_proxy",
             "tender_offer_third_party", "tender_offer_issuer", "tender_offer_response",
             "8k_1.01", "8k_2.01"]  # fmt: skip
    df = (pl.scan_parquet(EVENTS_PATH).filter(pl.col("event_type").is_in(types))
          .select("security_id", "known", "accn").unique(["security_id", "accn"]).collect()
          .with_columns(pl.lit(1.0).alias("one")))  # fmt: skip
    return _lay(p, df, "one")


# --------------------------------------------------------------------------- AN2-AN4


def publication_rows(p, ts_ny: np.ndarray) -> np.ndarray:
    """Row of the session an article was published in: the last session on or before its
    New York publication date (a weekend or holiday article belongs to the session before,
    whose prices it was written against); -1 before the panel. Unlike its known row
    (``analyst_rows``), an article after the cutoff stays on its own day."""
    day = np.asarray(ts_ny).astype("datetime64[m]").astype("datetime64[D]")
    return np.searchsorted(p.dates.astype("datetime64[D]"), day, side="right") - 1


def _analyst(p) -> pl.DataFrame:
    """Parsed analyst headlines on the grid: r (known row, ``analyst_rows``), r_pub
    (publication session, ``publication_rows``), c, broker, action, pt_old, pt_new."""
    a = analyst_articles(p)
    r = analyst_rows(p, a)
    c = E.cols(p, a["security_id"].to_list())
    pub = publication_rows(p, a["ny"].to_numpy())
    return a.with_columns(pl.Series("r", r), pl.Series("r_pub", pub), pl.Series("c", c),
                          pl.col("broker").fill_null("")).filter(
        (pl.col("r") < p.T) & (pl.col("c") >= 0))  # fmt: skip


def pt_change_panels(p) -> np.ndarray:
    """AN2 stack (T, N): [sum of log(new / old target) of target changes known at t, count]."""
    a = _analyst(p).filter(pl.col("pt_old").is_finite() & pl.col("pt_new").is_finite()
                           & (pl.col("pt_old") > 0) & (pl.col("pt_new") > 0)
                           & (pl.col("pt_old") != pl.col("pt_new")))  # fmt: skip
    a = a.unique(["r", "c", "broker"]).with_columns(
        (pl.col("pt_new") / pl.col("pt_old")).log().clip(-1, 1).alias("lc")
    )
    r, c = a["r"].to_numpy(), a["c"].to_numpy()
    return np.stack([E.scatter(p, r, c, a["lc"].to_numpy()), E.scatter(p, r, c, 1.0)])


def coverage_panel(p, life: int = 252) -> np.ndarray:
    """AN3: (T, N) number of distinct brokers with an analyst headline on the name in the last
    ``life`` sessions (rows t-life+1 .. t)."""
    a = _analyst(p).filter(pl.col("broker") != "").select("r", "c", "broker").unique()
    a = a.sort("c", "broker", "r")
    a = a.with_columns(pl.col("r").shift(-1).over("c", "broker").alias("nxt"))
    r = a["r"].to_numpy()
    nxt = a["nxt"].fill_null(10**9).to_numpy()
    end = np.minimum(r + life, nxt)  # active on rows [r, end)
    c = a["c"].to_numpy()
    d = np.zeros((p.T + 1, p.N))
    np.add.at(d, (r, c), 1.0)
    ok = end < p.T
    np.add.at(d, (end[ok], c[ok]), -1.0)
    return np.cumsum(d, axis=0)[: p.T]


def split_cum(split: np.ndarray) -> np.ndarray:
    """(T, N) cumulative split factor: the product of ``split`` (new shares per old share
    taking effect that session) up to and including each row. A price or price target as of
    row t times ``split_cum[t]`` is in the units of the first row, comparable across splits
    (a 2-for-1 split halves the price and doubles the factor)."""
    return np.cumprod(np.where(np.isfinite(split) & (split > 0), split, 1.0), axis=0)


def target_panels(p, split: np.ndarray, max_age: int) -> np.ndarray:
    """AN4 stack (T, N): [sum over brokers of their latest price target (at most ``max_age``
    sessions old) in split-adjusted units (target x cumulative split factor at the session
    it was published in, ``split_cum`` at ``r_pub``), number of such brokers]. The factor is
    the publication session's, not the known row's: a target published after the cutoff on
    the session before a split's ex-date is known on the ex-date but in pre-split units."""
    a = _analyst(p).filter(
        pl.col("pt_new").is_finite() & (pl.col("pt_new") > 0) & (pl.col("broker") != "")
    )
    a = a.sort("r").unique(["r", "c", "broker"], keep="last").sort("c", "broker", "r")
    a = a.with_columns(pl.col("r").shift(-1).over("c", "broker").alias("nxt"))
    r = a["r"].to_numpy()
    c = a["c"].to_numpy()
    pub = np.clip(np.minimum(a["r_pub"].to_numpy(), r), 0, None)
    v = a["pt_new"].to_numpy() * split_cum(split)[pub, c]
    end = np.minimum(r + max_age, a["nxt"].fill_null(10**9).to_numpy())
    s = np.zeros((p.T + 1, p.N))
    n = np.zeros((p.T + 1, p.N))
    np.add.at(s, (r, c), v)
    np.add.at(n, (r, c), 1.0)
    ok = end < p.T
    np.add.at(s, (end[ok], c[ok]), -v[ok])
    np.add.at(n, (end[ok], c[ok]), -1.0)
    return np.stack([np.cumsum(s, axis=0)[: p.T], np.cumsum(n, axis=0)[: p.T]])
