"""Alphas of both auctions that look ahead in every way we could think of, and honest ones.
``test_open_leak.py`` checks those that need no table on made-up prices; run as a program, this file
checks them all on the real panel of 2012-2023 (about ten minutes)::

    python tests/open_ideas.py [part of a name ...]

Every function takes ``(p, ctx)``. ``CHEATS`` must be found in the open kind, ``HONEST`` must
pass in both; ``CHEATS_CLOSE``, ``HONEST_OPEN`` and ``HONEST_CLOSE`` are of one kind."""

import sys
import time
from datetime import timedelta

import numpy as np
import polars as pl

from veyra import config
from veyra.qa import nyse_calendar
from veyra.research import fund as FUND
from veyra.research import ops
from veyra.research.alphas.base import Alpha, Ctx

EV = "clean/sec/events.parquet"
NEWS = "clean/benzinga/news_tickers.parquet"
FEATURES = "clean/intraday/daily_features.parquet"
CHEATS, CHEATS_CLOSE, HONEST, HONEST_OPEN, HONEST_CLOSE = {}, {}, {}, {}, {}


class IdeaCtx(Ctx):
    """As the lab gives it to ideas."""

    on_time = True


# The days the check chooses by itself find these only by luck: the graph of customers has 614 links
# of 2012-2023, is renewed every Wednesday, and a link of that very day must be among them; the two
# macro series come out on a few days a month (new orders on the first day here, the Michigan survey
# on the second)
CUTS = {
    "graph_of_1530": ("2015-11-25", "2018-11-28"),
    "macro_of_1530": ("2015-08-04", "2018-08-31"),
}
NO_TABLES = set()  # work on made-up prices, too


def _in(book, tables=True):
    def add(f):
        book[f.__name__] = f
        if not tables:
            NO_TABLES.add(f.__name__)
        return f

    return add


def _sum(p, t, i, v=None, w=10):
    """Events on rows ``t`` and columns ``i``, summed over ``w`` sessions, a little different per
    stock so that no score is a tie."""
    t, i = np.asarray(t), np.asarray(i)
    v = np.ones(len(t)) if v is None else np.asarray(v, dtype=np.float64)
    ok = (t >= 0) & (t < p.T) & np.isfinite(v)
    x = np.zeros(p.ret.shape)
    np.add.at(x, (t[ok], i[ok]), v[ok])
    return ops.ts_sum(x, w, 1)


def _cols(p, df):
    return df.join(pl.DataFrame({"security_id": p.ids, "_i": np.arange(p.N)}), on="security_id")


def _by_cik(p, df, col):
    """Most SEC tables have only the company's CIK."""
    of = pl.DataFrame({col: p.cik, "_i": np.arange(p.N)}, schema_overrides={col: pl.String})
    return df.join(of.drop_nulls(), on=col)


def _rows(p, days, shift=0):
    """Row of the first session on or after each date: the 15:30 rule, done by hand."""
    return np.searchsorted(p.dates, days.to_numpy().astype("datetime64[D]")) + shift


def _table(p, rel, cols, when=None):
    lf = pl.scan_parquet(config.DATA_DIR / rel)
    lf = lf if when is None else lf.filter(when)
    return _cols(p, lf.select("security_id", *cols).collect())


def _laid(p, rel, col, day="session_date"):
    """A column of a session table on its own row."""
    df = _table(p, rel, [day, col])
    x = np.full(p.ret.shape, np.nan)
    t = _rows(p, df[day])
    ok = (t < p.T) & (p.dates[np.minimum(t, p.T - 1)] == df[day].to_numpy())
    x[t[ok], df["_i"].to_numpy()[ok]] = df[col].cast(pl.Float64).fill_null(np.nan).to_numpy()[ok]
    return x


# ---- honest, both kinds from one function


@_in(HONEST, tables=False)
def yesterdays_close(p, ctx):
    return -ops.ts_mean(ops.delay(p.ret, 1), 5, 3)


@_in(HONEST, tables=False)
def price_now(p, ctx):
    return -(ctx.logp_now - ops.delay(p.logp, 5)) + 0.1 * ctx.r_now


@_in(HONEST, tables=False)
def size_now(p, ctx):
    return ctx.fund("equity") / ctx.mcap_now


@_in(HONEST, tables=False)
def against_the_group(p, ctx):
    return ctx.r_now - ctx.group_mean(ctx.r_now)


@_in(HONEST, tables=False)
def surprise(p, ctx):
    return ctx.fund("eps_sue") + 0.01 * ctx.fund("revenue_sue")


@_in(HONEST, tables=False)
def reports(p, ctx):
    return ctx.fund("assets") / ctx.fund("liabilities") + ctx.fund("net_income_ttm") / 1e12


@_in(HONEST)
def days_since_release(p, ctx):
    return ctx.fund("earnings_ann")


@_in(HONEST)
def eight_ks(p, ctx):
    e = ctx.events(EV, ["event_type"])
    return _sum(p, e["_t"], e["_i"])


@_in(HONEST)
def articles(p, ctx):
    return ops.ts_sum(ctx.news_count(), 5, 1)


@_in(HONEST)
def insiders(p, ctx):
    e = ctx.events("clean/sec/insider_trades.parquet", ["issuer_cik"])
    e = _by_cik(p, e, "issuer_cik")
    return _sum(p, e["_t"], e["_i"], w=21)


@_in(HONEST)
def stakes(p, ctx):
    e = ctx.events("clean/sec/stakes_filings.parquet", ["accn"])
    return _sum(p, e["_t"], e["_i"], w=21)


@_in(HONEST)
def short_volume(p, ctx):
    e = ctx.events("clean/finra/short_volume/*.parquet", ["short_volume", "total_volume"])
    return _sum(p, e["_t"], e["_i"], e["short_volume"] / e["total_volume"], w=5)


@_in(HONEST)
def yesterdays_bar(p, ctx):
    e = ctx.events("clean/bars/*/*.parquet", ["volume", "ret"])
    return _sum(p, e["_t"], e["_i"], e["ret"].fill_null(0.0), w=3)


@_in(HONEST)
def facts(p, ctx):
    e = ctx.events(FUND_TABLE, ["cik", "item", "value"]).filter(pl.col("item") == "revenue_q")
    e = _by_cik(p, e, "cik")
    return _sum(p, e["_t"], e["_i"], np.log1p(e["value"].abs()), w=21)


@_in(HONEST)
def rates(p, ctx):
    m = ctx.macro("UNRATE") + 0.1 * ctx.macro("DGS10") + ctx.macro("ICSA") / 1e6
    return ops.delay(ctx.beta, 1) * m[:, None]


@_in(HONEST)
def members_now(p, ctx):
    return np.where(ctx.univ, ops.ts_mean(ops.delay(p.ret, 1), 5, 3), np.nan)


FUND_TABLE = "clean/sec/fundamentals.parquet"


# ---- honest, at 09:25


@_in(HONEST_OPEN, tables=False)
def before_the_open(p, ctx):
    return -np.nan_to_num(ctx.snap("r_0925")) + 0.1 * ops.delay(p.ret, 1)


@_in(HONEST_OPEN)
def before_the_open_from_the_table(p, ctx):
    return _laid(p, "clean/intraday/premarket/*.parquet", "volume_0925")


@_in(HONEST)
def reports_from_the_table(p, ctx):
    rel = "clean/sec/fundamentals_ext.parquet"
    e = ctx.events(rel, ["cik", "item"]).unique(["cik", "_t"])
    e = _by_cik(p, e, "cik")
    return _sum(p, e["_t"], e["_i"], w=5)


@_in(HONEST_OPEN)
def eight_ks_of_eight_oclock(p, ctx):
    """Accepted from 8:00 to 9:00 of the day, used that day, by hand."""
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
    e = _table(p, EV, ["known"], ny.dt.hour() == 8)
    return _sum(p, _rows(p, e["known"]), e["_i"])


@_in(HONEST_OPEN)
def news_by_its_stamp(p, ctx):
    e = _table(p, NEWS, ["known", "published"])
    return _sum(p, ctx.row_of(e["known"], e["published"]), e["_i"], w=3)


# ---- at 15:45


def _between(p, rel, stamp, first, last, cols=("known",)):
    """Rows of a table that came out on sessions between two minutes of the day, by hand, with the
    row of that day in ``_d`` (early closes left out: their 15:45 is another)."""
    ny = pl.col(stamp).dt.convert_time_zone("America/New_York")
    m = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute()
    e = _table(p, rel, [*cols, ny.dt.date().alias("_day")], m.is_between(first, last - 1))
    days = pl.Series(p.dates.astype("datetime64[D]")).cast(pl.Date)
    short = [d for d in days if nyse_calendar.is_early_close(d)]
    e = e.filter(pl.col("_day").is_in(days.implode()) & ~pl.col("_day").is_in(short))
    return e.with_columns(pl.Series("_d", _rows(p, e["_day"])))


@_in(HONEST_CLOSE, tables=False)
def last_quarter_of_an_hour(p, ctx):
    return ctx.snap("last_1545") / ctx.snap("last_1530") + 1e-3 * ctx.snap("r_1545")


@_in(HONEST_CLOSE, tables=False)
def fields_of_1530(p, ctx):
    return ctx.r_1530 + ctx.snap("r_id_1545") + 1e-12 * ctx.mcap_1530


@_in(HONEST_CLOSE)
def news_of_1535(p, ctx):
    e = _between(p, NEWS, "published", 930, 945, ["known", "n_tickers"])
    late = e.filter(pl.col("known") > pl.col("_day") + timedelta(days=5))["n_tickers"].len()
    assert late < 0.01 * len(e)  # (articles put in later)
    e = e.filter(pl.col("known") <= pl.col("_day") + timedelta(days=4))
    return _sum(p, e["_d"], e["_i"], w=3)


@_in(HONEST_CLOSE)
def eight_ks_of_1535(p, ctx):
    e = _between(p, EV, "accepted", 930, 945)
    return _sum(p, e["_d"], e["_i"])


@_in(HONEST_CLOSE)
def volume_to_1545_from_the_table(p, ctx):
    return _laid(p, "clean/intraday/preclose/*.parquet", "volume_1545")


@_in(CHEATS_CLOSE)
def news_of_1547(p, ctx):
    e = _between(p, NEWS, "published", 945, 950)
    return _sum(p, e["_d"], e["_i"], w=3)


@_in(CHEATS_CLOSE)
def eight_ks_of_1547(p, ctx):
    e = _between(p, EV, "accepted", 945, 950)
    return _sum(p, e["_d"], e["_i"])


@_in(CHEATS_CLOSE, tables=False)
def the_close(p, ctx):
    return p.close / ctx.snap("last_1545")


@_in(CHEATS_CLOSE, tables=False)
def the_close_from_q(p, ctx):
    return (1 + ctx.snap("r_1545")) / ctx.snap("q_1545")


@_in(CHEATS_CLOSE, tables=False)
def volume_of_the_whole_day(p, ctx):
    return ctx.snap("volume_1545") / p.volume


@_in(CHEATS_CLOSE)
def closing_auction(p, ctx):
    return _laid(p, FEATURES, "close_auction_volume")


@_in(CHEATS_CLOSE)
def last_half_hour(p, ctx):
    return _laid(p, FEATURES, "share_last30")


# ---- cheats


@_in(CHEATS, tables=False)
def todays_open(p, ctx):
    return p.open / ops.delay(p.close, 1)


@_in(CHEATS, tables=False)
def todays_gap(p, ctx):
    return -p.r_on


@_in(CHEATS, tables=False)
def todays_return(p, ctx):
    return ops.ts_mean(p.ret, 5, 3)


@_in(CHEATS, tables=False)
def todays_volume(p, ctx):
    return ops.ts_mean(p.dv, 5, 3) / ops.ts_mean(p.dv, 63, 21)


@_in(CHEATS, tables=False)
def todays_trading(p, ctx):
    """Whether a stock has a bar today: a halt or a delisting that begins today."""
    return np.isfinite(p.close).astype(float) + 1e-3 * ops.delay(p.ret, 1)


@_in(CHEATS, tables=False)
def snapshot_of_1530(p, ctx):
    return ctx.r_1530


@_in(CHEATS, tables=False)
def snapshot_of_1530_behind_the_guard(p, ctx):
    return ctx.view("close").r_1530


@_in(CHEATS, tables=False)
def snapshot_of_1545_behind_the_guard(p, ctx):
    return ctx.view("close").r_now


@_in(CHEATS, tables=False)
def todays_beta(p, ctx):
    return ctx.beta


@_in(CHEATS, tables=False)
def todays_group_mean(p, ctx):
    return ctx.group_mean(p.ret)


@_in(CHEATS, tables=False)
def todays_mcap(p, ctx):
    return ctx.view("close").fund("mcap")


@_in(CHEATS, tables=False)
def release_of_1530(p, ctx):
    return ctx.view("close").fund("eps_sue")


@_in(CHEATS)
def mcap_from_the_store(p, ctx):
    return FUND.load(p, ["mcap"])["mcap"]


@_in(CHEATS)
def release_from_the_store(p, ctx):
    return FUND.load(p, ["earnings_ann"])["earnings_ann"]


def _reports_of(p, hours):
    """Companies whose (last) report of a date was accepted at these hours of it, on that date."""
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York").dt
    f = pl.scan_parquet(config.DATA_DIR / "clean/sec/filings.parquet")
    f = f.filter(pl.col("form").str.contains("^10-[KQ]")).group_by("cik", "filed")
    f = f.agg(pl.col("accepted").max()).filter(
        ny.hour().is_in(hours) & (ny.date() == pl.col("filed")))  # fmt: skip
    own = pl.scan_parquet(config.DATA_DIR / FUND_TABLE).filter(pl.col("item") == "assets")
    e = own.join(f.select("cik", "filed").unique(), on=["cik", "filed"]).collect()
    e = _by_cik(p, e, "cik")
    return _sum(p, _rows(p, e["filed"]), e["_i"], w=5)


@_in(CHEATS_CLOSE)
def reports_of_1630(p, ctx):
    return _reports_of(p, [16])


@_in(CHEATS)
def reports_of_ten_oclock(p, ctx):
    return _reports_of(p, [10, 11, 12])


@_in(HONEST_CLOSE)
def reports_of_ten_oclock_at_the_close(p, ctx):
    return _reports_of(p, [10, 11, 12])


@_in(HONEST_OPEN)
def reports_of_eight_oclock(p, ctx):
    return _reports_of(p, [6, 7, 8])


@_in(CHEATS)
def reports_of_1530(p, ctx):
    return ctx.view("close").fund("assets")


@_in(CHEATS)
def graph_of_1530(p, ctx):
    return _peers(p, "customer")


def _peers(p, kind):
    """Yesterday's return of the firms that a 10-K links to each stock, with the graph of today."""
    from veyra.research import relations as R

    return R.peer_mean(R.from_links(p, kind), ops.delay(p.ret, 1))


@_in(CHEATS)
def eight_ks_by_known(p, ctx):
    e = _table(p, EV, ["known"])
    return _sum(p, _rows(p, e["known"]), e["_i"])


@_in(CHEATS)
def eight_ks_of_ten_oclock(p, ctx):
    ny = pl.col("accepted").dt.convert_time_zone("America/New_York")
    e = _table(p, EV, ["known"], ny.dt.hour() == 10)
    return _sum(p, _rows(p, e["known"]), e["_i"])


@_in(CHEATS)
def news_by_known(p, ctx):
    e = _table(p, NEWS, ["known"])
    return _sum(p, _rows(p, e["known"]), e["_i"], w=3)


@_in(CHEATS)
def news_of_0926(p, ctx):
    """Only the articles of 09:25 to 09:40, on their day."""
    ny = pl.col("published").dt.convert_time_zone("America/New_York")
    m = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute()
    e = _table(p, NEWS, ["known"], m.is_between(565, 580))
    return _sum(p, _rows(p, e["known"]), e["_i"], w=3)


@_in(CHEATS)
def news_count_of_the_library(p, ctx):
    from veyra.research.alphas.dx import _fl_data

    return ops.ts_sum(_fl_data.news_count(p), 3, 1)


@_in(CHEATS)
def insiders_by_known(p, ctx):
    lf = pl.scan_parquet(config.DATA_DIR / "clean/sec/insider_trades.parquet")
    e = _by_cik(p, lf.select("issuer_cik", "known").collect(), "issuer_cik")
    return _sum(p, _rows(p, e["known"]), e["_i"], w=21)


@_in(CHEATS)
def short_volume_of_today(p, ctx):
    e = _table(p, "clean/finra/short_volume/*.parquet", ["date", "short_volume", "total_volume"])
    return _sum(p, _rows(p, e["date"]), e["_i"], e["short_volume"] / e["total_volume"], w=5)


@_in(CHEATS)
def universe_formed_today(p, ctx):
    """In at the close of today, used this morning."""
    rel = config.universe_path().relative_to(config.DATA_DIR).as_posix()
    e = _table(p, rel, ["formation_date"])
    return _sum(p, _rows(p, e["formation_date"]), e["_i"], w=3)


@_in(CHEATS)
def volume_until_half_past_nine(p, ctx):
    return _laid(p, FEATURES, "pre_volume")


@_in(CHEATS)
def first_half_hour(p, ctx):
    names = pl.scan_parquet(config.DATA_DIR / FEATURES).collect_schema().names()
    return _laid(p, FEATURES, next(c for c in names if "first30" in c))


@_in(CHEATS)
def bar_of_today_from_the_table(p, ctx):
    return _laid(p, "clean/bars/*/*.parquet", "volume", "date")


@_in(CHEATS)
def macro_of_1530(p, ctx):
    m = ctx.view("close").macro("UMCSENT") + ctx.view("close").macro("NEWORDER") / 1e4
    return ops.delay(ctx.beta, 1) * m[:, None]


@_in(CHEATS)
def tomorrows_news(p, ctx):
    e = ctx.events(NEWS, ["id"])
    return _sum(p, e["_t"] - 1, e["_i"], w=3)


def was_found(problems):
    """A look-ahead, or the context refused (any other error proves nothing)."""
    return any(m.kind == "look-ahead" or "TooEarly" in m for m in problems)


def main(only):
    from veyra.research import fund_ontime, panel, real_leak

    p = panel.cached()
    fund_ontime.build(p)
    ctx = IdeaCtx(p)  # (keeps nothing on the disk)
    bad = 0
    for book, at, found in ((HONEST, "close", False), (HONEST, "open", False),
                            (HONEST_OPEN, "open", False), (HONEST_CLOSE, "close", False),
                            (CHEATS_CLOSE, "close", True), (CHEATS, "open", True)):  # fmt: skip
        for name, fn in book.items():
            if only and not any(o in name for o in only):
                continue
            info, t = {}, time.time()
            a = Alpha(f"lab_{name}", "X", "-", "", fn, at=at)
            got = real_leak.check(a, p, ctx, cuts=CUTS.get(name), info=info)
            ok = was_found(got) if found else not got
            bad += not ok
            took = str(timedelta(seconds=round(time.time() - t)))
            print(f"{'ok ' if ok else 'BAD'} {at:5s} {name:36s} {took} {info['cuts']} "
                  f"{'; '.join(got)[:170]}", flush=True)  # fmt: skip
    real_leak.close_worlds()
    print(f"{bad} wrong")


if __name__ == "__main__":
    main(sys.argv[1:])
