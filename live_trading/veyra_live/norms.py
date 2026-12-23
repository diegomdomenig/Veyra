"""Daily norms of the universe and the ETFs for one session: ``python -m veyra_live.norms``.

The numbers follow ``daily_rows`` and ``norms`` in research's ``r3_ref.py``, which stops at 2023 on
purpose. This builder feeds the raw daily bars of the last ``SPAN`` days through research's own
cleaning (``veyra.clean.prices``) and takes each trailing figure after the last completed session.
What research knows only afterwards is unknown here: a bad previous close that the next one would
expose, and the value of a spinoff on its first day.

``build`` is an offline tool and imports ``veyra``; ``load``, ``names_by_cik`` and ``etfs`` do not.
Files: ``data/live/norms/<session>.parquet`` with a ``.json`` of what needs a look beside it;
``data/live/market/`` holds the bars, splits, dividends and opening auctions fetched here, and in
``clean.parquet`` the clean bars of the last session built, for ``build_facts.py``.
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import sys
from datetime import UTC, date, datetime, timedelta
from datetime import time as clock
from pathlib import Path
from unittest import mock

import httpx
import numpy as np
import polars as pl

from . import prices as px
from . import sessions
from .model import Norm
from .sessions import NOT_READY, SHUT
from .settings import ETFS, LIVE, NY, PAPER_URL, ROOT, secret

log = logging.getLogger(__name__)

NORMS = LIVE / "norms"
MARKET = LIVE / "market"
SHARED = ROOT / "data"
FUNDS = tuple(dict.fromkeys((*ETFS, "XBI", "XOP")))  # the last two hedge drug makers and oil producers
SPAN = 760  # calendar days of bars: two years of returns, and a share count's splits
LEAST_BARS = 0.97  # of the members must have a bar on the previous session
FINAL = clock(11, 30)  # of the next day: Massive has marked the daily bars final
FIELDS = tuple(Norm.__dataclass_fields__)
NO_RANK = 10**6
CLOSING_PRINT, OFFICIAL_CLOSE = {8, 19}, {15}  # trade condition codes
CLOSES_SCHEMA = {"ticker": pl.String, "close_shares": pl.Float64}
DRUGS, OIL = ("2833", "2834", "2835", "2836", "8731"), ("1311", "1381", "1382", "1389")  # ``f407.own_fund``
CLEAN = ("security_id", "ticker", "date", "open", "high", "low", "close", "ret", "split_factor", "dividend", "dollar_volume")
MORNING = clock(4)  # what was built before that on the session's day is last evening's


class NotReady(RuntimeError):
    """The data for the session is not complete; no norms are written."""


class Closed(ValueError):
    """No session on that day."""




# ---- reading (runtime)


def norms_path(session: date) -> Path:
    return NORMS / f"{session}.parquet"


def _read(session: date) -> list[tuple[Norm, list[str]]]:
    path = norms_path(session)
    if not path.exists():
        raise FileNotFoundError(f"no norms for {session}: run python -m veyra_live.norms")
    if pl.read_parquet_metadata(path).get("session") != str(session):
        raise ValueError(f"{path.name} holds the norms of another session")
    there = pl.read_parquet_schema(path)  # a file from before a field was added has not got it
    rows = pl.read_parquet(path, columns=[c for c in (*FIELDS, "ciks") if c in there]).iter_rows(named=True)
    nan = {f for f, x in Norm.__dataclass_fields__.items() if x.type == "float"}
    return [
        (Norm(**{k: math.nan if v is None and k in nan else v for k, v in r.items()}), ciks or [])
        for r in rows
        for ciks in [r.pop("ciks")]
    ]


def load(session: date) -> dict[str, Norm]:
    """The session's norms by security id, ETFs included (``member`` False). A name that cannot be
    traded is not a member. Refuses a missing file and one of another session."""
    return {n.security_id: n for n, _ in _read(session)}


def names_by_cik(session: date) -> dict[str, list[Norm]]:
    """Members by issuer CIK, every share class of a company, for ``decide.py``. A company that
    changed its CIK lately is under both."""
    out: dict[str, list[Norm]] = {}
    for n, ciks in _read(session):
        for c in ciks if n.member else ():
            out.setdefault(c, []).append(n)
    return out


def etfs(session: date) -> dict[str, Norm]:
    """The ETFs by ticker, for ``decide.py``."""
    return {n.ticker: n for n, _ in _read(session) if n.ticker in FUNDS and not n.member}


def built(session: date) -> datetime | None:
    """When the session's norms were built (New York time), None without a file of this session."""
    try:
        m = pl.read_parquet_metadata(norms_path(session))
    except (OSError, pl.exceptions.PolarsError):
        return None
    if m.get("session") != str(session) or not m.get("built_at"):
        return None
    return datetime.fromisoformat(m["built_at"]).astimezone(NY)


def fresh(session: date) -> bool:
    """Built on the morning of the session itself, so with last night's announcements."""
    at = built(session)
    return at is not None and at >= datetime.combine(session, MORNING, tzinfo=NY)


def notes(session: date) -> dict:
    """What the build found worth a look ({} if there is nothing to read)."""
    try:
        return json.loads(norms_path(session).with_suffix(".json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# ---- fetching


def _write(df: pl.DataFrame, path: Path, metadata: dict[str, str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    df.write_parquet(tmp, metadata=metadata)
    px.swap(tmp, path)


def _shared(path: Path) -> Path:
    """A big table of research's (daily bars, auctions), always read in the shared folder: a frozen
    version of research (``freeze.py``) has a data folder with only the small ones."""
    from veyra import config

    return SHARED / path.relative_to(config.DATA_DIR)


def _is_final(path: Path, day: date) -> bool:
    """Fetched after Massive marked the day's bars final."""
    return path.exists() and datetime.fromtimestamp(path.stat().st_mtime, NY) >= datetime.combine(
        day + timedelta(days=1), FINAL, tzinfo=NY
    )


def _day_bars(day: date, notes: dict) -> pl.DataFrame:
    """All tickers' daily bars of one session: research's file, else ours. Ours is fetched again
    until it is final, and the number of closes that changed is noted."""
    from veyra.ingest import grouped_daily as G

    if _is_final(theirs := _shared(G.path_for(day)), day):
        return pl.read_parquet(theirs)
    path = MARKET / "bars" / f"{day}.parquet"
    old = pl.read_parquet(path) if path.exists() else None
    if old is not None and _is_final(path, day):
        return old
    d = px.get(f"/v2/aggs/grouped/locale/us/market/stocks/{day}",
               {"adjusted": "false", "include_otc": "false"})  # fmt: skip
    if not d.get("results"):
        raise NotReady(f"Massive has no daily bars for {day}")
    df = pl.DataFrame(d["results"], infer_schema_length=None).rename(G.RENAME, strict=False)
    df = df.with_columns(pl.lit(day).alias("date"))
    df = df.select(pl.col(c).cast(t) for c, t in G.SCHEMA.items()).sort("ticker")
    if old is not None:
        j = old.join(df, on="ticker", suffix="_new")
        n = j.filter((pl.col("close_new") / pl.col("close") - 1).abs() > 1e-6).height
        notes.setdefault("closes_revised", {})[str(day)] = n + abs(old.height - df.height)
    _write(df, path)
    return df


ACTIONS = {
    "splits": ("execution_date", ["ticker", "execution_date", "split_from", "split_to"]),
    "dividends": ("ex_dividend_date", ["ticker", "ex_dividend_date", "cash_amount", "currency",
                                       "distribution_type"]),
}  # fmt: skip


def _actions(first: date, session: date, live: bool) -> Path:
    """Folder with the splits and dividends that take effect in [first, session]: asked from Massive
    for a live session (announcements for today included), research's files for a past one."""
    out = MARKET / ("actions" if live else "actions_past")
    for name, (day, cols) in ACTIONS.items():
        if live:
            rows = px.pages(f"/stocks/v1/{name}", {f"{day}.gte": str(first),
                                                   f"{day}.lte": str(session),
                                                   "limit": 5000})  # fmt: skip
            if not rows:
                raise NotReady(f"Massive served no {name}")
            df = pl.DataFrame(rows, infer_schema_length=None)
        else:
            df = pl.read_parquet(SHARED / "raw" / f"{name}.parquet", columns=cols)
        inside = pl.col(day).is_between(pl.lit(str(first)), pl.lit(str(session)))
        _write(df.select(cols).filter(inside), out / f"{name}.parquet")
    return out


def _alpaca() -> dict[str, dict]:
    """Alpaca's active US stocks by symbol: one read-only request."""
    r = httpx.get(f"{PAPER_URL}/v2/assets", params={"status": "active", "asset_class": "us_equity"},
                  headers={"APCA-API-KEY-ID": secret("ALPACA_PAPER_KEY_ID"),
                           "APCA-API-SECRET-KEY": secret("ALPACA_PAPER_SECRET_KEY")},
                  timeout=30)  # fmt: skip
    r.raise_for_status()
    return {x["symbol"]: x for x in r.json()}


def _open_days(first: date, last: date) -> set[date]:
    """The sessions by the broker's calendar, which knows closures nobody could plan for."""
    r = httpx.get(f"{PAPER_URL}/v2/calendar", params={"start": str(first), "end": str(last)},
                  headers={"APCA-API-KEY-ID": secret("ALPACA_PAPER_KEY_ID"),
                           "APCA-API-SECRET-KEY": secret("ALPACA_PAPER_SECRET_KEY")},
                  timeout=30)  # fmt: skip
    r.raise_for_status()
    return {date.fromisoformat(x["date"]) for x in r.json()}


def _spinoffs(session: date, notes: dict) -> dict[str, str]:
    """The tickers that go ex a spinoff on ``session``, with what is handed out: from Alpaca's corporate actions.
    Massive books some spinoffs as splits with an odd ratio (Honeywell 2025: 1,061 for 1,000) and others not
    at all. Without an answer the build goes on, and says so."""
    out, page = {}, None
    try:
        while True:  # by processing date, which can be weeks after the ex-date
            r = httpx.get("https://data.alpaca.markets/v1/corporate-actions", timeout=30,
                          params={"types": "spin_off", "start": f"{session - timedelta(days=7)}",
                                  "end": f"{session + timedelta(days=45)}", "limit": 1000, "data_quality": "all"}
                          | ({"page_token": page} if page else {}),
                          headers={"APCA-API-KEY-ID": secret("ALPACA_PAPER_KEY_ID"),
                                   "APCA-API-SECRET-KEY": secret("ALPACA_PAPER_SECRET_KEY")})  # fmt: skip
            r.raise_for_status()
            d = r.json()
            out |= {x["source_symbol"]: x.get("new_symbol") or "?" for x in d["corporate_actions"].get("spin_offs") or []
                    if x.get("ex_date") == str(session)}  # fmt: skip
            if not (page := d.get("next_page_token")):
                break
    except (httpx.HTTPError, KeyError, ValueError, RuntimeError) as e:
        notes["spinoff_list"] = f"not available ({type(e).__name__}): a spinoff today is not seen"
    if out:
        notes["spinoffs_today"] = out
    return out


def _sec_tickers(notes: dict) -> dict[str, str]:
    """The SEC's current CIK (10 digits) by ticker: one request. Without it the build goes on."""
    try:
        r = httpx.get("https://www.sec.gov/files/company_tickers.json", timeout=30,
                      headers={"User-Agent": secret("SEC_USER_AGENT")})  # fmt: skip
        r.raise_for_status()
        x = r.json().values()
    except (httpx.HTTPError, ValueError) as e:  # ValueError: a page about maintenance
        notes["sec_list"] = f"not available ({type(e).__name__}): new holding companies are missed"
        return {}
    return {x["ticker"].replace("-", "."): f"{x['cik_str']:010d}" for x in x}


# ---- names


def current_tickers(names: pl.DataFrame, active: pl.DataFrame) -> pl.DataFrame:
    """``names`` (security_id, ticker, name, figi, cik: as last known) with ``now``, the ticker each
    trades under today (null: none). ``active``: Massive's list of today. The old ticker counts only
    while it is the same security: by FIGI, CIK or, after a reorganisation that changed both (Sysco,
    December 2026), by name. A renamed one is found by its FIGI. A ticker that passed to another
    company must not be traded: after a takeover the dead company can pass by its name while the buyer
    has the ticker now, so a ticker goes to one security, the one with the best proof, and to none if
    two are as good."""
    from veyra.clean.names import names_similar

    by_ticker = {r["ticker"]: r for r in active.iter_rows(named=True)}
    figis = active["composite_figi"].drop_nulls()
    by_figi = {f: t for t, f in active.select("ticker", "composite_figi").iter_rows()
               if f and f not in set(figis.filter(figis.is_duplicated()))}  # fmt: skip
    now, claims = [], {}
    for r in names.iter_rows(named=True):
        a = by_ticker.get(r["ticker"]) or {}
        proof = (3 if r["figi"] and r["figi"] == a.get("composite_figi") else 2 if r["cik"] and r["cik"] == a.get("cik")
                 else 1 if a and names_similar(r["name"], a["name"]) else 0)  # fmt: skip
        t = r["ticker"] if proof else by_figi.get(r["figi"])
        now.append((t, proof or 3))
        claims.setdefault(t, []).append(now[-1][1])
    alone = {t: max(c) if c.count(max(c)) == 1 else math.inf for t, c in claims.items()}
    return names.with_columns(
        pl.Series("now", [t if t and proof >= alone[t] else None for t, proof in now], dtype=pl.String))


def _segments(tmap: pl.DataFrame, bars: pl.DataFrame, renamed: pl.DataFrame) -> pl.DataFrame:
    """The ticker map carried on past its last day: a ticker still in use then stays with its
    security, until the first bar of the new ticker of a ``renamed`` one (security_id, ticker,
    now)."""
    end = tmap["end_date"].max()
    first = (
        bars.filter(pl.col("date") > end)
        .join(renamed.rename({"ticker": "_old"}), left_on="ticker", right_on="now")
        .group_by("security_id", "ticker").agg(pl.col("date").min().alias("_from"))
    )  # fmt: skip
    x = tmap.join(first.select("security_id", "_from"), on="security_id", how="left")
    runs = pl.col("end_date") == end
    x = x.with_columns(
        pl.when(runs).then(pl.coalesce(pl.col("_from") - pl.duration(days=1), pl.lit(date.max)))
        .otherwise(pl.col("end_date")).alias("end_date")
    ).drop("_from")  # fmt: skip
    new = first.select("security_id", "ticker", pl.col("_from").alias("start_date"),
                       pl.lit(date.max).alias("end_date"))  # fmt: skip
    return pl.concat([x, new], how="diagonal_relaxed")


# ---- bars


def _clean(raw: pl.DataFrame, ids: list[str], days: list[date], session: date, segs: pl.DataFrame,
           actions: Path, auctions: pl.DataFrame | None = None,
           ) -> tuple[pl.DataFrame, pl.DataFrame]:  # fmt: skip
    """Research's clean bars of ``ids`` on ``days`` (``prices._process``), and per name what takes
    effect on ``session`` itself: ``split`` and ``dps``, from the announcements alone. ``auctions``:
    closing prints, which replace a daily close more than 1% away."""
    from veyra.clean import identity, prices
    from veyra.ingest import bulk

    seg = segs.filter(pl.col("security_id").is_in(ids))
    bars = (
        raw.lazy()
        .join(seg.lazy().select("security_id", "ticker", "start_date", "end_date"), on="ticker")
        .filter(pl.col("date").is_between("start_date", "end_date"))
        .drop("start_date", "end_date")
        .join(pl.LazyFrame({"date": days}).with_row_index("di"), on="date")
        .sort("security_id", "date").collect()
    )  # fmt: skip
    # a line on the session itself, so that what takes effect that day finds a bar
    today = bars.group_by("security_id").agg(pl.col("ticker").last()).with_columns(
        pl.lit(session).alias("date"))  # fmt: skip
    with_today = pl.concat([bars, today], how="diagonal")
    # the loaders read the files ``bulk`` names: point them at ours
    with mock.patch.object(bulk, "path_for", lambda name: actions / f"{name}.parquet"):
        splits, _ = prices.load_split_events(with_today, segs)
        divs, _ = prices.load_dividend_events(with_today, segs)
    here = pl.col("bar_date") == session
    ahead = (
        today.select("security_id")
        .join(splits.filter(here).select("security_id", "k"), on="security_id", how="left")
        .join(divs.filter(here).select("security_id", "dividend"), on="security_id", how="left")
        .select("security_id", pl.col("k").list.first().fill_null(1.0).alias("split"),
                pl.col("k").list.len().fill_null(0).alias("n_splits"),
                pl.col("dividend").fill_null(0.0).alias("dps"))
    )  # fmt: skip
    derived = pl.read_parquet(identity.ADJUSTMENTS_PATH).select(
        "security_id", pl.col("date").alias("bar_date"), pl.col("factor").alias("k_derived"),
        pl.lit(1.0).alias("k_manual"))  # fmt: skip
    manual = prices.manual_factors(segs).with_columns(pl.col("k_derived").alias("k_manual"))
    derived = (
        pl.concat([derived, manual], how="vertical_relaxed").group_by("security_id", "bar_date")
        .agg(pl.col("k_derived").product(), pl.col("k_manual").product())
    )  # fmt: skip
    past = pl.col("bar_date") < session
    df = prices._process(bars, splits.filter(past), divs.filter(past), derived, auctions,
                         prices.split_overrides(segs), prices.unvalued_actions(segs))  # fmt: skip
    return df, ahead


def _table_auctions(first: date, last: date, ids: list[str]) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """From research's table: opening auctions (security_id, date, price, shares), closing prints as
    ``prices._process`` takes them, and closing auctions (security_id, date, close_shares)."""
    from veyra.intraday import trades as T

    months = pl.date_range(first.replace(day=1), last, "1mo", eager=True)
    files = [f for m in months if (f := _shared(T.month_path(m.year, m.month))).exists()]
    x = (
        pl.scan_parquet(files)
        .filter(pl.col("session_date").is_between(first, last) & pl.col("security_id").is_in(ids))
        .select("security_id", "ticker", pl.col("session_date").alias("date"),
                pl.col("open_auction_price").alias("price"),
                pl.col("open_auction_volume").alias("shares"),
                "close_auction_price", "close_auction_source",
                pl.col("close_auction_volume").alias("close_shares"))
        .collect()
    )  # fmt: skip
    key = ["security_id", "date"]
    opens = x.select(*key, "price", "shares").unique(key, keep="first", maintain_order=True)
    closes = x.filter(
        (pl.col("close_auction_source") == "print") & (pl.col("close_auction_price") > 0)
    )
    shut = x.select(*key, "close_shares").unique(key, keep="first", maintain_order=True)
    return opens, closes.select(*key, "ticker", "close_auction_price").unique([*key, "ticker"]), shut


def _fetched_opens(bars: pl.DataFrame, after: date, venues: dict[str, int]) -> pl.DataFrame:
    """The openings of the sessions after research's table, from the tape. ``venues``: listing
    exchange of every ticker still listed."""
    rows = []
    for (day,), g in bars.filter(pl.col("date") > after).group_by("date"):
        got = px.opens([t for t in g["ticker"] if t in venues], day, venues)
        rows += [(i, day, got[t].price, got[t].shares)
                 for i, t in g.select("security_id", "ticker").iter_rows() if t in got]  # fmt: skip
    schema = {"security_id": pl.String, "date": pl.Date, "price": pl.Float64, "shares": pl.Float64}
    return pl.DataFrame(rows, schema=schema, orient="row").with_columns(
        pl.col("price", "shares").fill_nan(None))  # fmt: skip


def _closing(ticker: str, day: date, venue: int, early: bool) -> float:
    """Shares of the closing auction from the tape, by research's rule (``trades_features``): the closing
    prints of the listing exchange, else the size of its official close; NaN if there is neither."""
    shut = datetime.combine(day, clock(13 if early else 16), tzinfo=NY)
    start, end = (int(t.timestamp()) * 10**9 for t in (shut, shut + timedelta(minutes=30)))
    official, limit = math.nan, 1000
    while start < end:
        rows = px.get(f"/v3/trades/{ticker}", {"timestamp.gte": start, "timestamp.lt": end, "order": "asc",
                                               "limit": limit}).get("results") or []  # fmt: skip
        own = [x for x in rows if x["exchange"] == venue and not x.get("correction")]
        if shares := sum(x["size"] for x in own if CLOSING_PRINT & set(x.get("conditions") or ())):
            return float(shares)
        for x in own:
            if OFFICIAL_CLOSE & set(x.get("conditions") or ()) and x["size"] and math.isnan(official):
                official = float(x["size"])
        if len(rows) < limit:
            break
        start = max(rows[-1]["sip_timestamp"], start + 1)
        limit = min(limit * 10, 50_000)
    return official


def _fetched_closes(bars: pl.DataFrame, days: list[date], venues: dict[str, int], early: set[date]) -> pl.DataFrame:
    """The closing auctions of ``days`` from the tape: security_id, date, close_shares. Kept by session in
    ``market/closes``; a name whose request failed is asked again next time."""
    out = []
    for day in days:
        path = MARKET / "closes" / f"{day}.parquet"
        have = pl.read_parquet(path) if path.exists() else pl.DataFrame(schema=CLOSES_SCHEMA)
        on = bars.filter((pl.col("date") == day) & pl.col("ticker").is_in(list(venues)))
        if todo := sorted(set(on["ticker"]) - set(have["ticker"])):
            got = px._each(lambda t, d=day: _closing(t, d, venues[t], d in early), todo)
            have = pl.concat([have, pl.DataFrame(list(got.items()), schema=CLOSES_SCHEMA, orient="row")])
            _write(have, path)
        out.append(on.select("security_id", "date", "ticker").join(have, on="ticker").drop("ticker"))
    schema = {"security_id": pl.String, "date": pl.Date, "close_shares": pl.Float64}
    return pl.concat([pl.DataFrame(schema=schema), *out]).with_columns(pl.col("close_shares").fill_nan(None))


def _instead(old: pl.DataFrame, new: pl.DataFrame) -> pl.DataFrame:
    """``old`` with the rows of ``new`` in place of its own. Research's table does not know the Texas Stock
    Exchange and has small prints of other exchanges for names that moved there."""
    return pl.concat([old.join(new, on=["security_id", "date"], how="anti"), new])


# ---- the norms


def compute(bars: pl.DataFrame, ahead: pl.DataFrame, opens: pl.DataFrame, closes: pl.DataFrame,
            info: pl.DataFrame, sectors: pl.DataFrame, etf_ids: dict[str, str], days: list[date],
            ) -> pl.DataFrame:  # fmt: skip
    """One row per name: its trailing norms after the last of ``days``, by ``r3_ref``'s formulas
    (rolling windows over a name's own bars; the rank's ADV over calendar sessions, as in the
    research panel). ``info``: security_id, listed (in the universe); ``sectors``: security_id, date
    (first session of effect), sic, sector."""
    me = "security_id"
    x = bars.select(me, "date", "open", "low", "dollar_volume", "ret",
                    pl.col("close_clean").alias("close"), pl.col("split_factor").alias("split"),
                    pl.col("dividend").alias("div"))  # fmt: skip
    x = x.join(opens, on=[me, "date"], how="left").join(closes, on=[me, "date"], how="left").sort("date")
    x = x.join_asof(sectors.sort("date"), on="date", by=me, check_sortedness=False)
    etf = x.join(pl.DataFrame({me: list(etf_ids.values()), "_e": list(etf_ids)}), on=me).select(
        "date", pl.col("_e").alias("sector"), pl.col("ret").alias("_rs"))  # fmt: skip
    spy = etf.filter(pl.col("sector") == "SPY").select("date", pl.col("_rs").alias("_rm"))
    x = (
        x.join(spy, on="date", how="left")
        .join(etf, on=["date", "sector"], how="left")
        .sort(me, "date")
    )
    x = x.with_columns(pl.col("close").shift(1).over(me).alias("pc"),
                       pl.coalesce("price", "open").alias("open"))  # fmt: skip
    x = x.with_columns(
        ((pl.col("open") * pl.col("split") + pl.col("div")) / pl.col("pc") - 1).alias("r_on")
    )

    def beta(f: str) -> pl.Expr:
        b = pl.rolling_cov(pl.col("ret"), pl.col(f), window_size=252, min_samples=60)
        a = pl.when(pl.col("ret").is_not_null()).then(pl.col(f))
        return (b / a.rolling_var(252, min_samples=60)).over(me)

    recent = pl.col("date") > (days[-22] if len(days) > 21 else date.min)
    dv = pl.col("dollar_volume").filter(recent)
    x = x.with_columns(
        (pl.col("low") <= 0.9 * pl.col("pc") / pl.col("split")).fill_null(False).alias("ssr_prev"),
        pl.col("ret").rolling_std(63, min_samples=20).over(me).alias("sigma"),
        pl.col("r_on").rolling_std(63, min_samples=20).over(me).alias("sig_on"),
        pl.col("dollar_volume").rolling_mean(21, min_samples=5).over(me).alias("adv"),
        pl.col("shares").rolling_median(20, min_samples=10).over(me).alias("open_vol20"),
        pl.col("close_shares").rolling_median(20, min_samples=10).over(me).alias("close_vol20"),
        beta("_rm").alias("beta"), beta("_rs").alias("beta_sec"),
    )  # fmt: skip
    x = x.group_by(me, maintain_order=True).agg(
        pl.col("date").last().alias("last_bar"), pl.col("close").last().alias("pc"),
        pl.when(dv.count() >= 5).then(dv.mean()).alias("_adv"),
        pl.col("ssr_prev", "sigma", "sig_on", "adv", "open_vol20", "close_vol20", "beta", "beta_sec").last(),
    )  # fmt: skip
    now = sectors.sort("date").group_by(me).agg(pl.col("sic", "sector").last())
    x = info.join(x, on=me, how="left").join(ahead, on=me, how="left").join(now, on=me, how="left")
    return x.with_columns(
        (pl.col("pc") / pl.col("split")).alias("ref"),
        pl.when(pl.col("listed") & pl.col("_adv").is_not_null())
        .then(pl.col("_adv").rank("ordinal", descending=True).over("listed") - 1)
        .when("listed").then(NO_RANK).otherwise(-1).cast(pl.Int64).alias("rank"),
        (pl.col("listed") & (pl.col("last_bar") == days[-1])).fill_null(False).alias("member"),
        pl.when("listed").then(pl.col("sic").fill_null("")).otherwise(pl.lit("")).alias("sic"),
    )  # fmt: skip


def own_funds(x: pl.DataFrame, bars: pl.DataFrame, etf_ids: dict[str, str], days: list[date]) -> pl.DataFrame:
    """``fund`` and ``beta_fund`` of each name, by ``f407.own_fund``: drug makers go with XBI and oil
    producers with XOP, at the slope of 60 sessions through zero, within 0 and 3 (1 with under 30 of them);
    the others with their sector's ETF (SPY without one) at ``beta_sec`` (1 if unknown)."""
    x = x.with_columns(
        pl.when(~pl.col("listed")).then(pl.lit(""))
        .when(pl.col("sic").is_in(DRUGS)).then(pl.lit("XBI")).when(pl.col("sic").is_in(OIL)).then(pl.lit("XOP"))
        .otherwise(pl.col("sector").fill_null("SPY")).alias("fund"))  # fmt: skip
    ret = bars.filter(pl.col("date") >= days[-60:][0]).select("security_id", "date", "ret").drop_nulls()
    etf = ret.join(pl.DataFrame({"security_id": list(etf_ids.values()), "fund": list(etf_ids)}), on="security_id")
    own = x.filter(pl.col("fund").is_in(["XBI", "XOP"])).select("security_id", "fund")
    y = ret.join(own, on="security_id").join(etf.select("date", "fund", _f="ret"), on=["date", "fund"])
    y = y.group_by("security_id").agg(
        pl.when(pl.len() >= 30).then(((pl.col("ret") * pl.col("_f")).sum() / (pl.col("_f") ** 2).sum()).clip(0, 3))
        .otherwise(1.0).alias("_b"))  # fmt: skip
    return x.join(y, on="security_id", how="left").with_columns(
        pl.when(pl.col("listed")).then(pl.when(pl.col("fund").is_in(["XBI", "XOP"])).then(pl.col("_b"))
                                       .otherwise(pl.col("beta_sec")).fill_nan(None).fill_null(1.0)).alias("beta_fund")
    ).drop("_b")  # fmt: skip


def market_values(bars: pl.DataFrame, names: pl.DataFrame, days: list[date]) -> pl.DataFrame:
    """``security_id``, ``mcap``: the company's market value at the close of ``days[-1]``, by research's own
    function (``sec.fundamentals.market_cap``) on a small panel of our bars. ``names``: the universe's rows
    (formation_date, security_id, cik, rank) of every line of the companies wanted. A share count
    older than 200 days counts no more, so the SEC tables must not grow much older than that."""
    from types import SimpleNamespace

    from veyra.research import panel as P
    from veyra.sec import fundamentals as F

    ids = sorted(names["security_id"])
    names = P.company_keys(names, P.security_ciks()).sort("security_id")
    code = names.select(pl.col("company").rank("dense").cast(pl.Int32))["company"].to_list()
    at = {d: i for i, d in enumerate(days)}
    pos = {s: j for j, s in enumerate(ids)}
    b = bars.filter(pl.col("security_id").is_in(ids))
    t, j = (b[c].replace_strict(m, return_dtype=pl.Int64).to_numpy() for c, m in (("date", at), ("security_id", pos)))

    def grid(col: str, empty: float) -> np.ndarray:
        a = np.full((len(days), len(ids)), empty)
        a[t, j] = b[col].cast(pl.Float64).fill_null(empty).to_numpy()
        return a

    p = SimpleNamespace(
        ids=ids, dates=np.array(days, dtype="datetime64[D]"), cik=names["cik"].to_list(),
        close=grid("close_clean", math.nan), split=grid("split_factor", 1.0), dv=grid("dollar_volume", math.nan),
        ret=grid("ret", math.nan),
        company=np.tile(np.array([-1 - k if c is None else c for k, c in enumerate(code)], np.int32), (len(days), 1)))  # fmt: skip
    fund = pl.scan_parquet(F.FUND_PATH).filter(pl.col("item").is_in(F.SHARE_ITEMS)).collect()
    return pl.DataFrame({"security_id": ids, "mcap": F.market_cap(p, fund)[-1]}).with_columns(pl.col("mcap").fill_nan(None))


def _nice(k: pl.Expr) -> pl.Expr:
    """A split as companies make them: 3 for 2, 1 for 20. Anything else may be the value of something handed
    out, booked as shares, and then the reference price is not to be trusted."""
    x = pl.max_horizontal(k, 1 / k)
    return pl.any_horizontal((x * q - (x * q).round()).abs() < 1e-6 * x for q in (1, 2, 3, 4, 5))


# ---- the universe


def _universe(session: date) -> tuple[pl.DataFrame, bool]:
    """The candidates of the formation in force on ``session`` (research's table, else our own
    file), and whether it covers the session's month."""
    from veyra import universe as U

    x = [pl.scan_parquet(U.path())]
    x += [pl.scan_parquet(f) for f in sorted((NORMS / "universe").glob("*.parquet"))]
    cols = [*U.OUT_COLS]
    f = pl.concat([y.select("formation_date", "effective_end") for y in x]).unique().collect()
    f = f.filter(pl.col("formation_date") < session).sort("formation_date")
    day, end = f.row(-1)
    for y in x:  # research's table wins where both hold the formation
        u = y.select(cols).filter(pl.col("formation_date") == day).collect()
        if u.height:
            return u, session <= end
    raise AssertionError("unreachable")


BAR_RULES = ("price", "history", "thin_trading", "suspect_return", "no_volume")


def form(prev: pl.DataFrame, bars: pl.DataFrame, days: list[date], effective_end: date,
         effective_start: date) -> pl.DataFrame:  # fmt: skip
    """The formation at the close of ``days[-1]`` from the one before it (``prev``: all candidates):
    ``veyra.universe``'s bar rules, ranks and buffer on ``bars``. What a name *is* (ADR, fund, REIT,
    partnership) is carried over from ``prev``: it needs downloads we do not have here."""
    from veyra import universe as U

    stats = (
        U.trailing_stats(bars.lazy().select("security_id", "date", "di", "dollar_volume",
                                            "ret_suspect", pl.col("close_clean").alias("close")))
        .filter(pl.col("date") == days[-1])
        .drop("date", "di", "dollar_volume", "ret_suspect").collect()
    )  # fmt: skip
    new = prev.drop("formation_date", *(c for c in stats.columns if c != "security_id")).join(
        stats, on="security_id", how="left")  # fmt: skip
    why = (
        pl.when(pl.col("reason").is_not_null() & ~pl.col("reason").is_in(BAR_RULES)).then("reason")
        .when(pl.col("close").is_null() | (pl.col("close") < U.MIN_PRICE)).then(pl.lit("price"))
        .when(pl.col("history_bars") < U.HISTORY_MIN_BARS).then(pl.lit("history"))
        .when(pl.col("adv_bars") < U.ADV_MIN_BARS).then(pl.lit("thin_trading"))
        .when("suspect_recent").then(pl.lit("suspect_return"))
        .when(pl.col("adv").is_null() | (pl.col("adv") <= 0)).then(pl.lit("no_volume"))
    )  # fmt: skip
    new = new.with_columns(
        why.alias("reason"), pl.lit(days[-1]).alias("formation_date"),
        pl.lit(effective_start).alias("effective_start"),
        pl.lit(effective_end).alias("effective_end"),
    ).with_columns(pl.col("reason").is_null().alias("eligible"))  # fmt: skip
    rank = pl.struct(-pl.col("adv"), "security_id").rank("ordinal").over("eligible").cast(pl.Int32)
    new = new.with_columns(pl.when("eligible").then(rank).alias("rank")).select(prev.columns)
    # yesterday's members alone, all with a seat, are what the buffer has to start from
    seats = prev.with_columns(pl.col("member").alias("eligible"))
    seats = seats.with_columns(pl.when("member").then(pl.col("rank")).alias("rank"))
    both = pl.concat([seats, new], how="vertical_relaxed").drop("member", "new_member")
    return U.select_members(both).filter(pl.col("formation_date") == days[-1]).select(prev.columns)


# ---- build


def _sectors(session: date, now: pl.DataFrame, ids: list[str]) -> pl.DataFrame:
    """SIC code and sector ETF of the members ``ids`` by month (security_id, date of effect, sic, sector),
    from the last known code (``r3_ref.sic_by_month``)."""
    from veyra import universe as U
    from veyra.research.intraday.r3_ref import sector_etf

    old = pl.scan_parquet(U.path()).filter(pl.col("effective_start") <= session)
    x = pl.concat([
        y.select("security_id", pl.col("effective_start").alias("date"),
                 pl.col("sic_code").replace("", None).alias("sic"))
        for y in (old, now.lazy())
    ])  # fmt: skip
    x = x.filter(pl.col("security_id").is_in(ids)).drop_nulls().unique().collect()
    codes = {c: sector_etf(c) for c in x["sic"].unique()}
    return x.select("security_id", "date", "sic", pl.col("sic").replace_strict(
        codes, return_dtype=pl.String).alias("sector"))  # fmt: skip


def _ciks(session: date, ids: list[str]) -> dict[str, list[str]]:
    """The issuer CIKs whose filings count for each security on ``session``."""
    from veyra.sec import insider

    m = insider.security_map().filter(
        pl.col("security_id").is_in(ids)
        & (pl.col("lo").is_null() | (pl.col("lo") <= session))
        & (pl.col("hi").is_null() | (pl.col("hi") >= session))
    )
    return dict(m.group_by("security_id").agg(pl.col("issuer_cik").unique().sort()).iter_rows())


def make(session: date, live: bool = True) -> tuple[pl.DataFrame, dict]:
    """The table of ``session`` and the notes on it. ``live=False`` runs the same steps on a past
    session from research's files alone (no requests, nothing written but scratch): for checks."""
    from veyra.clean import identity
    from veyra.intraday import trades as T
    from veyra.qa import nyse_calendar as cal

    if not cal.is_session(session):
        raise Closed(f"{session} is not a session")
    notes: dict = {}
    d, days = session - timedelta(days=SPAN), []
    while d < session:
        if cal.is_session(d):
            days.append(d)
        d += timedelta(days=1)
    if live:
        known = _open_days(days[0], session)
        if session not in known:
            if sessions.close(session):  # by our own table: closed over night, or a wrong answer. Asked again, and told
                raise NotReady(f"the broker's calendar has no session on {session}")
            raise Closed(f"the exchange is closed on {session}")
        if shut := [x for x in days if x not in known]:
            if len(shut) > sessions.MISSING or days[-1] in shut:
                raise NotReady(f"the broker's calendar lacks {len(shut)} sessions, the last of them {shut[-1]}")
            notes["closed_unplanned"], days = [str(x) for x in shut], [x for x in days if x in known]
    early = session in cal.early_closes(session.year, session.year)
    notes |= {"session": str(session), "last_bar": str(days[-1]), "early_close": early}
    if live and datetime.now(NY) < datetime.combine(days[-1], clock(20, 5), tzinfo=NY):
        raise NotReady(f"{days[-1]} is still trading: build after 20:05")
    raw = pl.concat([_day_bars(x, notes) for x in days])
    if live:
        notes["last_bar_final"] = _is_final(MARKET / "bars" / f"{days[-1]}.parquet", days[-1])

    (uni, covered), formed = _universe(session), None
    tmap = identity.load_ticker_map()
    if live:
        rows = px.pages(
            "/v3/reference/tickers", {"market": "stocks", "active": "true", "limit": 1000}
        )
        active = pl.DataFrame(rows, infer_schema_length=None)
        master = identity.load_master().select(
            "security_id", pl.col("composite_figi").alias("figi"), "cik", "name")  # fmt: skip
        last = tmap.filter(pl.col("end_date") == tmap["end_date"].max())
        names = last.select("security_id", "ticker").join(master, on="security_id", how="left")
        names = current_tickers(names, active)
        renamed = names.filter(pl.col("now") != pl.col("ticker")).select(
            "security_id", "ticker", "now"
        )
        segs = _segments(tmap, raw, renamed)
    else:
        segs = tmap
        names = tmap.filter(pl.lit(session).is_between("start_date", "end_date")).select(
            "security_id", pl.col("ticker").alias("now"))  # fmt: skip
    ticker = dict(names.select("security_id", "now").iter_rows())
    # earlier than the bars: whose dividend a record is depends on those of the 120 days before
    actions = _actions(days[0] - timedelta(days=130), session, live)

    if not covered:
        month = [x for x in days if (x.year, x.month) != (session.year, session.month)]
        cand = uni.filter(pl.col("reason").is_null() | pl.col("reason").is_in(BAR_RULES))
        seats = uni.filter("member").join(raw.filter(pl.col("date") == month[-1]), on="ticker", how="semi").height
        if seats < LEAST_BARS * uni["member"].sum():  # names without a bar would lose their place for a month
            raise NotReady(f"only {seats} of {uni['member'].sum()} members have a bar on {month[-1]}")
        old, _ = _clean(raw.filter(pl.col("date") <= month[-1]), cand["security_id"].to_list(),
                        month, cal.next_session(month[-1]), segs, actions)  # fmt: skip
        uni = form(uni, old, month, cal.last_session_of_month(session.year, session.month),
                   cal.next_session(month[-1]))  # fmt: skip
        formed = uni if not live or _is_final(MARKET / "bars" / f"{month[-1]}.parquet", month[-1]) else None
        del old
    mem = uni.filter("member")
    notes["formation"] = str(uni["formation_date"][0])
    notes["new_members"] = sorted(mem.filter("new_member")["ticker"]) if not covered else []

    etf_ids = {t: i for t, i in segs.filter(pl.lit(days[-1]).is_between("start_date", "end_date")
                                            & pl.col("ticker").is_in(FUNDS))
               .select("ticker", "security_id").iter_rows()}  # fmt: skip
    ids = [*mem["security_id"], *etf_ids.values()]
    info = pl.DataFrame({"security_id": ids,
                         "listed": [True] * mem.height + [False] * len(etf_ids)})  # fmt: skip
    sectors = _sectors(session, uni, mem["security_id"].to_list())
    # every line of the members' companies, for their market value
    lines = uni.filter(pl.col("security_id").is_in(mem["security_id"].to_list())
                       | pl.col("cik").is_in(mem["cik"].drop_nulls().to_list()))  # fmt: skip
    opens, prints, closes = _table_auctions(days[0], days[-1], ids)
    bars, ahead = _clean(raw, sorted({*ids, *lines["security_id"]}), days, session, segs, actions, prints)
    values = market_values(bars, lines, days)
    bars = bars.filter(pl.col("security_id").is_in(ids))
    if live:
        _write(bars.select(CLEAN), MARKET / "clean.parquet", {"session": str(session)})
        after = pl.scan_parquet(_shared(T.OUT_DIR) / "parts_holdout" / "*" / "*.parquet").select(
            pl.col("session_date").max()).collect().item()  # fmt: skip
        venues = {
            t: px.venue(m)
            for t, m in active.select("ticker", "primary_exchange").iter_rows()
        }
        opens = pl.concat([opens, _fetched_opens(bars, after, venues)])
        short = cal.early_closes(days[0].year, session.year)
        closes = pl.concat([closes, _fetched_closes(bars, [q for q in days[-20:] if q > after], venues, short)])
        moved = bars.filter(pl.col("ticker").is_in([t for t in ticker.values() if venues.get(t) == px.TEXAS]))
        texas = _fetched_opens(moved.filter(pl.col("date").is_in(days[-63:])), date.min, venues)
        opens = _instead(opens, texas.filter(pl.col("shares") > 0))
        texas = _fetched_closes(moved, days[-20:], venues, short)
        closes = _instead(closes, texas.filter(pl.col("close_shares") > 0))
    x = own_funds(compute(bars, ahead, opens, closes, info, sectors, etf_ids, days), bars, etf_ids, days)
    x = x.join(values, on="security_id", how="left").with_columns(
        pl.when(pl.col("listed") & (pl.col("mcap") > 0))
        .then(pl.struct(-pl.col("mcap"), "security_id").rank("ordinal").over("listed", pl.col("mcap") > 0) - 1)
        .otherwise(NO_RANK).cast(pl.Int64).alias("cap_rank"))  # fmt: skip

    # the SEC's own list adds the CIK of a new holding company, and names research's map leaves out;
    # a bank that reports to its regulator instead is on neither, and has no Form 4 to wait for
    ciks = _ciks(session, mem["security_id"].to_list())
    sec = _sec_tickers(notes) if live else {}
    first = {
        i: sec.get(ticker.get(i)) or c for i, c in mem.select("security_id", "cik").iter_rows()
    }
    for i in first:
        if (c := sec.get(ticker.get(i))) and c not in ciks.setdefault(i, []):
            ciks[i].append(c)
            notes.setdefault("cik_from_sec", {})[ticker[i]] = c
    assets = _alpaca() if live else None
    spun = _spinoffs(session, notes) if live else {}
    symbol = {i: t if t and (assets is None or assets.get(t, {}).get("tradable")) else ""
              for i, t in ((i, ticker.get(i)) for i in ids)}  # fmt: skip
    x = x.with_columns(
        pl.Series("ticker", [ticker.get(i) or "" for i in ids]),
        pl.Series("symbol", [symbol[i] for i in ids]),
        pl.Series("cik", [first[i] if first.get(i) in ciks.get(i, ()) else (ciks.get(i) or [""])[0]
                          for i in ids]),
        pl.Series("ciks", [ciks.get(i, []) for i in ids], dtype=pl.List(pl.String)),
        pl.Series("was", [*mem["ticker"], *etf_ids]),
    )  # fmt: skip
    x = x.with_columns(_why_not(days[-1], list(spun)).alias("why")).with_columns(
        (pl.col("member") & pl.col("why").is_null()).alias("member"))  # fmt: skip
    if live:
        _check(x, notes, days)
    if formed is not None:  # for the rest of the month; before Massive's bars are final it is formed anew each time
        _write(formed, NORMS / "universe" / f"{month[-1]}.parquet")
    return x.select(*FIELDS, "ciks", "why", "split", "last_bar"), notes


def _why_not(last: date, spun: list[str]) -> pl.Expr:
    """Why a name cannot be traded on the session after ``last``, null if it can. On the day of a split that is not
    clear, or of a spinoff (``spun``), its reference price is not one."""
    return (
        pl.when(pl.col("ticker") == "").then(pl.lit("not listed at Massive"))
        .when(pl.col("last_bar").is_null() | (pl.col("last_bar") < last)).then(pl.lit("no bar"))
        .when(pl.col("symbol") == "").then(pl.lit("not tradable at Alpaca"))
        .when(~(pl.col("ref") > 0)).then(pl.lit("no reference price"))
        .when(pl.col("n_splits") > 1).then(pl.lit("two split records today"))
        .when(~_nice(pl.col("split"))).then(pl.lit("unclear split today"))
        .when(pl.col("ticker").is_in(spun)).then(pl.lit("a spinoff today"))
    )  # fmt: skip


def _check(x: pl.DataFrame, notes: dict, days: list[date]) -> None:
    """Refuse an incomplete table, or one with a stock in it twice; note what a person should look at."""
    mem = x.filter("listed")
    share = mem.filter(pl.col("last_bar") == days[-1]).height / mem.height
    if share < LEAST_BARS:
        raise NotReady(f"only {share:.0%} of the members have a bar on {days[-1]}")
    if (share := x["member"].sum() / mem.height) < LEAST_BARS:  # half a list of tickers or tradable stocks
        raise NotReady(f"only {share:.0%} of the members can be traded")
    good = x.filter(pl.col("member") | (~pl.col("listed") & pl.col("why").is_null()))
    if twice := sorted({*good.filter(pl.col("ticker").is_duplicated())["ticker"],
                        *good.filter(pl.col("symbol").is_duplicated())["symbol"]}):  # fmt: skip
        raise NotReady(f"two securities under one ticker: {twice}")
    lost = set(FUNDS) - set(good.filter(~pl.col("listed"))["ticker"])
    needed = {"SPY", *x.filter("member")["sector"].drop_nulls(), *x.filter("member")["fund"]}
    if lost & needed:
        raise NotReady(f"an ETF is missing or unusable: {sorted(lost & needed)}")
    if lost:
        notes["etfs_missing"] = sorted(lost)
    notes |= {
        "members": x["member"].sum(),
        "unusable": dict(mem.filter(pl.col("why").is_not_null())
                         .select("was", "why").iter_rows()),
        "renamed": dict(mem.filter((pl.col("ticker") != "") & (pl.col("ticker") != pl.col("was")))
                        .select("was", "ticker").iter_rows()),
        "no_cik": mem.filter(pl.col("cik") == "")["ticker"].to_list(),
        "splits_today": dict(mem.filter(pl.col("split") != 1)
                             .select("ticker", "split").iter_rows()),
        "unclear_splits_today": mem.filter((pl.col("n_splits") > 1) | ~_nice(pl.col("split")))["ticker"].to_list(),
        "large_dividends_today": dict(mem.filter(pl.col("dps") > 0.05 * pl.col("ref"))
                                      .select("ticker", "dps").iter_rows()),
        "missing": {c: n for c in ("beta", "beta_sec", "sector", "sigma", "sig_on", "adv", "open_vol20",
                                   "close_vol20", "mcap") if (n := mem.filter("member")[c].null_count())},
    }  # fmt: skip


def build(session: date) -> dict:
    """Build and store the norms of ``session``; the notes, also beside the file."""
    import veyra

    x, notes = make(session)
    notes["built_at"] = datetime.now(UTC).isoformat(timespec="seconds")
    notes["research"] = str(Path(veyra.__file__).parents[2])
    norms_path(session).parent.mkdir(parents=True, exist_ok=True)
    norms_path(session).with_suffix(".json").write_text(
        json.dumps(notes, indent=1), encoding="utf-8"
    )
    _write(x, norms_path(session), {"session": str(session), "last_bar": notes["last_bar"],
                                    "built_at": notes["built_at"]})  # fmt: skip
    return notes


def next_session(now: datetime | None = None) -> date:
    """Today before 09:30 of a session, else the next one."""
    from veyra.qa import nyse_calendar as cal

    now = now or datetime.now(NY)
    today = now.date()
    return today if cal.is_session(today) and now.time() < clock(9, 30) else cal.next_session(today)


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", type=date.fromisoformat, help="default: the next session")
    session = ap.parse_args().session or next_session()
    if session < datetime.now(NY).date():
        raise SystemExit("past sessions are not built: the rules must not run on them")
    try:
        print(json.dumps(build(session), indent=1))
    except (NotReady, httpx.HTTPError, ConnectionError, json.JSONDecodeError) as e:  # to be tried again; any other error is a fault of ours
        print(f"NO NORMS for {session}: {e}", file=sys.stderr)
        raise SystemExit(NOT_READY) from None
    except Closed as e:
        print(e)
        raise SystemExit(SHUT) from None


if __name__ == "__main__":
    main()
