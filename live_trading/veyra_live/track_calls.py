"""NE65 for ``track.py``: what the brokers' calls of the morning say, by research's own functions on Massive's news.

NE65 is tracked in paper beside the strategy (``veyra.research.intraday.beside``). The program that trades does not know it and sends no
order for it, so the rule is here and not in ``strategy.py``.

At 09:25 each call since the last close counts with what the same broker's calls of that kind were followed by in 2012-2017; where the sum
is over 10 bp either way the stock is traded from the opening to the closing auction. Left out is a trade that only confirms: the newest
analyst item has the trade's sign, and so had the average of those of the 20 sessions before.

**What it needs**

- the analyst items of the two years before, for each broker's last target on a stock. Research has those until ``beside.BEGIN`` (``seed``);
- all articles from then on: Massive's list, one file for each day (UTC) of publication in ``work/news``. A day's file is read once more on the next
  evening, when it is final, and then never again. It has the headlines, but of a text only the counts of good and bad words;
- each session's tickers, previous closes and splits: ``work/rows``, and for a stock that was no member yet the daily closes and the splits of all.

An article that Massive entered days later with an old date is known to research and is left out there; here it was never seen.
"""

from __future__ import annotations

import html
from collections.abc import Mapping, Sequence
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from types import SimpleNamespace
from unittest import mock

import numpy as np
import polars as pl

from veyra.benzinga import news as BZ
from veyra.research.intraday import beside, r3
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import sentiment as X
from veyra.research.intraday import sentiment_text as T
from veyra.research.intraday.alphas import r2_earnings as RE
from veyra.research.intraday.rules import _brokers, _ratings

from . import prices as px
from .model import LAST_OPEN, Decision, Exit, Norm
from .news import norm_ticker
from .settings import NY

NE65 = (Exit("NE65", 1.0, 0),)
LEAST = 10e-4  # the sum of the calls' records, as in ``f212_brokers.book``
UNIVERSE = 2000
SPAN = 20 + 6  # sessions of articles: those of the average, and a week before them, in which a headline may have been said already
FEW = 50  # articles on a weekday that are fewer are a fault
LONG_AGO = timedelta(days=3)
TIME = pl.Datetime("us", "UTC")
NEWS = {"id": pl.Int64, "title": pl.String, "published": TIME, "last_updated": TIME, "tickers": pl.List(pl.String), "n_tickers": pl.Int16,
        "rated": pl.Boolean, "kind": pl.String, "topic": pl.String, "hp": pl.Float32, "hn": pl.Float32, "hw": pl.Int64, "bp": pl.Float32,
        "bn": pl.Float32, "bw": pl.Int64}  # fmt: skip
c = pl.col


class NoNews(RuntimeError):
    """The articles of a day could not be had."""


# --------------------------------------------------------------------------- the articles


def read(raw: list[dict]) -> pl.DataFrame:
    """Massive's articles as ``NEWS``. Of one that is listed twice the record updated last, as in research (``benzinga.news._latest``).
    A record that makes no sense is left out: every later session needs this day too."""
    rows, bad = [], 0
    for a in raw:
        if not (a.get("benzinga_id") and a.get("published")):
            bad += 1
            continue
        title, channels, given = a.get("title") or "", [html.unescape(k) for k in a.get("channels") or () if k], [t for t in a.get("tickers") or () if t]
        kind = T.kind(title, channels)
        # the tone is asked of analyst items only, and only they are worth reading the text of
        tone = T.scores(title, a.get("body")) if kind == "rating" else dict.fromkeys(("hp", "hn", "hw", "bp", "bn", "bw"), 0)
        rows.append({"id": int(a["benzinga_id"]), "title": title, "published": datetime.fromisoformat(a["published"]),
                     "last_updated": datetime.fromisoformat(a["last_updated"]) if a.get("last_updated") else None, "tickers": [norm_ticker(t) for t in given],
                     "n_tickers": len(given), "rated": bool(set(channels) & set(RE.ANALYST_CHANNELS)), "kind": kind, "topic": T.topic(channels), **tone})  # fmt: skip
    if bad > max(0.05 * len(raw), 1):
        raise NoNews(f"{bad} of {len(raw)} articles are not understood")
    return BZ._latest(pl.DataFrame(rows, schema=NEWS)) if rows else pl.DataFrame(schema=NEWS)


def day(d: date) -> pl.DataFrame:
    """What was published on the day ``d`` (UTC)."""
    from . import track_inputs as I

    path = I.WORK / "news" / f"{d}.parquet"
    if not I.settled(path, d):
        x = read(px.pages("/benzinga/v2/news", {"published.gte": f"{d}T00:00:00Z", "published.lt": f"{d + timedelta(days=1)}T00:00:00Z",
                                                "sort": "published.asc", "limit": 10_000}))  # fmt: skip
        few = x.height < (FEW if datetime.now(NY) < I.due(d) + LONG_AGO else min(FEW, 1))  # a thin day must not stop all later ones for good
        if few and d.weekday() < 5 and d != datetime.now(UTC).date() and not _holiday(d):
            raise NoNews(f"only {x.height} articles of {d}")
        I._write(x, path)
    return pl.read_parquet(path)


def _holiday(d: date) -> bool:
    from veyra.qa import nyse_calendar as cal

    return not cal.is_session(d)


def articles(days: Sequence[date], who: Mapping[date, Mapping[str, str]], since: date) -> pl.DataFrame:
    """One row for each article published from ``since`` to the 16:00 of the last of ``days`` and each security in it. ``who``: ticker ->
    security by session; an article goes by the names of its day in New York, or of the next session."""
    end = datetime.combine(days[-1], clock(16), tzinfo=NY).astimezone(UTC)
    x = pl.concat([day(since + timedelta(days=k)) for k in range((end.date() - since).days + 1)])
    x = BZ._latest(x).filter(c("published") <= end)
    ny = c("published").dt.convert_time_zone(NY.key).dt.date()
    x = x.explode("tickers").rename({"tickers": "ticker"}).drop_nulls("ticker").with_columns(day=ny).sort("day")
    x = x.join_asof(pl.DataFrame({"of": list(days)}).sort("of"), left_on="day", right_on="of", strategy="forward")
    names = pl.concat([pl.DataFrame({"of": d, "ticker": list(w), "security_id": list(w.values())}, schema={"of": pl.Date, "ticker": pl.String, "security_id": pl.String})
                       for d, w in who.items()])  # fmt: skip
    return x.join(names, on=["of", "ticker"]).drop("day", "of").unique(["id", "security_id"])


# --------------------------------------------------------------------------- what research makes of them


def items(x: pl.DataFrame) -> pl.DataFrame:
    """The analyst items among the ``articles``, as ``_ratings.told``."""
    x = x.filter(c("rated"), c("n_tickers") == 1)
    said = pl.DataFrame([RE.parse_rating(t) for t in x["title"]], schema={"broker": pl.String, "action": pl.Int8, "pt_dir": pl.Int8, "pt_old": pl.Float64, "pt_new": pl.Float64})
    x = pl.concat([x, said], how="horizontal").with_columns(pl.Series("lev", [_ratings.level(t) for t in x["title"]], pl.Int8), ts=c("published"), late=_late())
    return RD._on_session(x.select("id", "security_id", *said.columns, "lev", "late", "ts"))


def _late() -> pl.Expr:
    return ((c("last_updated") - c("published")) > pl.duration(minutes=30)).fill_null(False)


def tones(x: pl.DataFrame) -> pl.DataFrame:
    """The analyst items among the ``articles`` with their tone, as ``sentiment.articles``."""
    x = x.filter(c("n_tickers") <= X.MAX_TICKERS).with_columns(ts=pl.max_horizontal("published", "last_updated"), late=_late()).sort("security_id", "ts", "id")
    x = x.with_columns(X._repeats(x))
    return X.toned(x.lazy(), 2, ("rating",)).sort("security_id", "s", "t", "id")


def trades(today: date, names: pl.DataFrame, told: pl.DataFrame, before: pl.DataFrame, tone: pl.DataFrame) -> pl.DataFrame:
    """Security, session, side, hedge and its ratio. ``names``: the norms of ``today``; ``told``: ``items`` of two years; ``before``: the previous
    closes and the splits of their sessions; ``tone``: ``tones``."""
    known = _ratings.previous(told.filter(c("session") <= today), before.sort("security_id", "session"))
    n = names.sort("security_id").unique("security_id", keep="first", maintain_order=True)
    rank, member = n["rank"].fill_null(-1).to_numpy(), n["member"].fill_null(False).to_numpy()
    D = SimpleNamespace(ids=n["security_id"].to_numpy(), N=n.height, dates=np.array([today], "datetime64[D]"), D=1,
                        pre={"ref": n["ref"].cast(pl.Float64).fill_null(float("nan")).to_numpy()[None, :]},
                        top=lambda hi, lo=0: (member & (rank >= lo) & (rank < hi))[None, :])  # fmt: skip
    with mock.patch.object(_ratings, "_all", lambda: known), mock.patch.object(_brokers, "WEIGHTS", beside.ROOT / "NE65_weights.parquet"):
        s = np.where(D.top(UNIVERSE), _brokers.score(D), 0.0)[0]
    on = np.flatnonzero(np.abs(s) >= LEAST)
    x = pl.DataFrame({"security_id": [str(D.ids[j]) for j in on], "session": [today] * on.size, "side": np.sign(s[on])},
                     schema={"security_id": pl.String, "session": pl.Date, "side": pl.Int8}, strict=False)  # fmt: skip
    sectors = n.select("security_id", "sector", pl.col("beta", "beta_sec").cast(pl.Float64).fill_nan(None), session=pl.lit(today))
    if x.height and tone.filter(c("session") == today).height:
        day_ = r3.calendar().filter(c("date") == today)["s"].cast(pl.Int32)[0]
        # the tone of a sector is not asked for, so all may have the same; the last five sessions neither
        e = X.signals(tone.filter(c("session") <= today), "open", sectors.select("security_id", s=pl.lit(day_, pl.Int32), sector=pl.lit("SPY")))
        x = beside.unconfirmed(x, e)
    return beside.hedged(x, sectors).sort("security_id")


# --------------------------------------------------------------------------- a session


def _seed(name: str) -> pl.DataFrame:
    return pl.read_parquet(beside.ROOT / f"NE65_{name}.parquet")


def called(use: Sequence[date], rows: Mapping[date, pl.DataFrame]) -> dict[date, dict[str, str]]:
    """Ticker -> security on each session. ``rows`` has a stock only while it was a member, but what a broker said before counts too: on
    those sessions it has the ticker of the next one that it is in, unless that was another stock's then."""
    later, who = {}, {}
    for d in reversed(use):
        have = dict(rows[d].filter(c("ticker") != "").select("security_id", "ticker").iter_rows()) if d in rows else {}
        later, taken = later | have, set(have.values())
        who[d] = {t: i for i, t in later.items() if i in have or t not in taken}
    return who


def unlisted(days: Sequence[date], who: Mapping[date, Mapping[str, str]], rows: Mapping[date, pl.DataFrame], told: pl.DataFrame) -> pl.DataFrame:
    """Previous closes and splits, as ``rows`` has them, on the sessions of a stock that are not in there. The close only where ``told`` has an item."""
    from . import track as T
    from . import track_inputs as I

    out, asked = [], set(told.select("security_id", "session").iter_rows())
    for d, names in who.items():
        have = set(rows[d]["security_id"]) if d in rows else set()
        if lack := {i: t for t, i in names.items() if i not in have}:
            split = T._actions(d)[0]
            was = I.daily(days[days.index(d) - 1]) if any((i, d) in asked for i in lack) else {}
            out += [(i, was[t] / split.get(t, 1.0) if was.get(t) else None, split.get(t, 1.0), d) for i, t in lack.items()]
    return pl.DataFrame(out, schema={"security_id": pl.String, "ref": pl.Float64, "split": pl.Float64, "session": pl.Date}, orient="row")


def calls(days: Sequence[date], names: pl.DataFrame) -> pl.DataFrame:
    """``trades`` of the last of ``days``, whose norms are ``names``."""
    from . import track_inputs as I

    today = days[-1]
    if days[0] >= beside.BEGIN:  # else what was said before the first of them would count as said on it
        raise ValueError(f"the sessions must go back to before {beside.BEGIN}")
    use = [d for d in days if d >= beside.BEGIN]
    if len(use) < SPAN:
        raise NoNews(f"{today} is too near to the first day of the articles, {beside.BEGIN}")
    keep = ["security_id", "ticker", "ref", "split"]
    rows = {d: pl.read_parquet(f, columns=keep) for d in use[:-1] if (f := I.WORK / "rows" / f"{d}.parquet").exists()} | {today: names.select(keep)}
    who = called(use, rows)
    calendar = pl.DataFrame({"date": list(days)}).with_row_index("s").select(c("s").cast(pl.Int32), "date", early=pl.lit(False))
    with mock.patch.object(r3, "calendar", lambda: calendar):
        x = articles(use, who, beside.BEGIN)
        new = items(x.filter(c("published") >= _midnight(beside.BEGIN)))  # research's items end there
        told = pl.concat([_seed("items"), new], how="diagonal_relaxed")
        before = [_seed("prices"), *(r.select("security_id", "ref", "split", session=pl.lit(d)) for d, r in rows.items()), unlisted(days, who, rows, new)]
        return trades(today, names, told, pl.concat(before, how="diagonal_relaxed"), tones(x.filter(c("published") >= _midnight(use[-SPAN]))))


def _midnight(d: date) -> datetime:
    return datetime.combine(d, clock(), tzinfo=NY).astimezone(UTC)


def decisions(x: pl.DataFrame, names: Mapping[str, Norm]) -> list[Decision]:
    return [Decision("NE65", i, names[i].symbol, s, side, LAST_OPEN, "open", hedge, NE65, {"edge": 11.5}, ratio=beta)
            for i, s, side, hedge, beta in x.select("security_id", "session", "side", "hedge", "beta").iter_rows() if i in names]  # fmt: skip
