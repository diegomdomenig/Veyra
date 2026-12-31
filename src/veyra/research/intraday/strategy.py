"""The intraday strategy: 15 trades in one book of $1M (``python -m veyra.research.intraday.strategy tilt|vol|equal``).

The 22 trades of ``r6_book`` less seven (``OUT``), all taken out by the owner on 2026-12-23:

- EV122, CR-06, E-01 down, RT-02, LL58 lost or did not earn their cost on 2024-2026;
- EV12 earns 18 to 28 bp a trade and pays 14 to 17 for it (a market entry at 09:45); E-01 up earns more than its cost but holds its
  money for six nights that the other trades use better. Without the two the strategy has a higher return and Sharpe in each of
  the three periods.

The rules of every trade, the capital, the caps and the costs are unchanged (``r3_book``). ``r6_book`` and ``r6_holdout`` stay as they
were: they are the record of the looks. Until 2026-12-23 this module was ``book17`` and held EV12 and E-01 up as well.

**Sizing**, chosen on 2012-2023 alone, on the 17 trades, before they were sized any other way than in equal dollars on 2024-2026:

- ``tilt`` (the strategy since the owner's decision of 2026-12-23): ``vol`` with a multiplier per alpha on top, set anew on the first session of each quarter: half way
  between 1 and the mean-variance weight (0 to 3) of the two years before (``strategy_mvo``, plan "mvo, half way"). No trade grows over $25,000. It was chosen
  after its result on 2024-2026 was known; the difference to ``vol`` is small in every period;
- ``vol``: $25,000 x 2% / the stock's daily volatility known the day before, between $5,000 and $25,000. Its net Sharpe
  was at or above that of equal dollars in each of the 12 years, with a smaller largest loss from a peak
  (with the 15 trades in 11 of the 12; in 2020 it is slightly below);
- ``equal``: $25,000 a trade. More return a year, from more risk;
- one unit of equal risk per *trade type* came between the two and was left out.

2024-2026 was used to take trades out, so those years flatter this book. It runs in open mode on ``data/ho_book`` and writes
``ROOT``: one row per session (``daily``), profit by session and trade (``alphas``), and a table of the trades (``table``). The
dashboard's page reads these files and computes no trade itself.
"""

from __future__ import annotations

import json
import sys

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import _replace, write_parquet_atomic
from veyra.research.intraday import r3, r5_run
from veyra.research.intraday import r3_book as B
from veyra.research.intraday import r6_book as K
from veyra.research.intraday import r6_holdout as H

ROOT = config.PROJECT_ROOT / "data" / "ho_book" / "research" / "intraday" / "strategy"
OUT = ("EV122", "CR-06", "E-01 down", "RT-02", "LL58", "EV12", "E-01 up")
NAMES = tuple(k for k in H.MAIN if k not in OUT)
SIZINGS = {"tilt": B.Rules(risk=True), "vol": B.Rules(risk=True), "equal": B.Rules()}
SMALL = 100.0  # when the capital is used up an order shrinks to nothing; below this many dollars it isn't counted as a trade
# The years that found, chose and thinned out the alphas. They stay as they are when the data goes on (``spans``)
SPANS = {"is": range(2012, 2022), "cf": (2022, 2023), "ho": (2024, 2025, 2026), "all": range(2012, 2027)}
C = pl.col


def spans() -> dict:
    """``SPANS``, with ``all`` to the year of the last session that has data."""
    return SPANS | {"all": range(2012, r3.calendar()["date"].max().year + 1)}


def load() -> pl.DataFrame:
    x = pl.concat([pl.concat([H._past(k), pl.read_parquet(H._file(k))], how="vertical_relaxed").with_columns(trade=pl.lit(k))
                   for k in NAMES])  # fmt: skip
    return x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")


def sized(x: pl.DataFrame, rules: B.Rules) -> pl.DataFrame:
    """The trades that were given money, as fractions of capital (``u``)."""
    return B.sizes(x, rules).filter(C("usd") > 0).with_columns(u=C("usd") / B.CAPITAL)


def opened(z: pl.DataFrame) -> pl.DataFrame:
    """By session: the largest share of capital in open stock positions at any minute of the day."""
    day = lambda c: C(c).cast(pl.Date).cast(pl.Int64) * 1440  # noqa: E731
    a = z.select(now=day("session") + C("t"), u=C("u"), k=pl.lit(1))
    b = z.select(now=day("x_session") + C("x_t").clip(None, 1000), u=-C("u"), k=pl.lit(0))  # leaves first
    e = pl.concat([a, b], how="vertical_relaxed").sort("now", "k").with_columns(held=C("u").cum_sum())
    e = e.group_by("now", maintain_order=True).agg(C("held").last())
    # what was carried in from the evening before counts too
    e = e.with_columns(date=(C("now") // 1440).cast(pl.Date), before=C("held").shift(1).fill_null(0.0))
    return e.group_by("date").agg(peak=pl.max_horizontal(C("held").max(), C("before").first())).sort("date")


def hedges(z: pl.DataFrame) -> pl.DataFrame:
    """By session: dollars of hedge ETFs traded, orders of one fund and minute netted, as a share of capital."""
    v = -C("side") * C("beta") * C("u")
    a = z.select(date=C("session"), t=C("t").clip(0, None), h=C("hedge"), v=v)
    b = z.select(date=C("x_session"), t=C("x_t").clip(None, 1000), h=C("hedge"), v=-v)
    e = pl.concat([a, b], how="vertical_relaxed").group_by("date", "t", "h").agg(C("v").sum())
    return e.group_by("date").agg(hedge_turnover=C("v").abs().sum(), etfs=C("h").n_unique())


def daily(z: pl.DataFrame, m: pl.DataFrame) -> pl.DataFrame:
    """One row per session from 2012 to the end of the data. Money is a share of the $1M."""
    long = C("side") > 0
    size = C("u") * B.CAPITAL
    counts = z.filter(size >= SMALL).group_by(date=C("session")).agg(
        trades=pl.len(), names=C("security_id").n_unique(), n_long=long.sum(), n_short=(~long).sum(), alphas=C("trade").n_unique(),
        p10=size.quantile(0.1), p50=size.median(), p90=size.quantile(0.9), n_overnight=(C("x_session") > C("session")).sum(),
    )  # fmt: skip
    stock = z.group_by("session", "security_id").agg(C("u").sum()).sort("u", descending=True)
    a = z.group_by(date=C("session")).agg(
        bought=C("u").sum(), long=C("u").filter(long).sum(), short=C("u").filter(~long).sum(),
        cost=(C("cost") * C("u")).sum(),
        auction=C("u").filter(C("t") < 0).sum(), overnight=C("u").filter(C("x_session") > C("session")).sum(),
    )  # fmt: skip
    top = stock.group_by(date=C("session")).agg(max_pos=C("u").max(), top10=C("u").head(10).sum())
    sold = z.group_by(date=C("x_session")).agg(sold=C("u").sum())
    p = m.join(z.select("i", "u", "side"), on="i").with_columns(g=C("g") * C("u"))
    p = p.group_by("date").agg(gross=C("g").sum(), pnl_long=C("g").filter(long).sum(), pnl_short=C("g").filter(~long).sum())
    cal = r3.calendar().filter(C("date").dt.year() >= 2012).select("date")
    d = cal
    for t in (counts, a, top, sold, p, opened(z), hedges(z)):
        d = d.join(t, on="date", how="left")
    spy = pl.concat([r3.days(y).join(pl.DataFrame({"security_id": [r3._etf_ids(y)["SPY"][0]]}), on="security_id").select("date", "tr")
                     for y in spans()["all"]]).sort("date")  # fmt: skip
    spy = spy.with_columns(spy=C("tr") / C("tr").shift(1) - 1).select("date", "spy")
    sizes = ("p10", "p50", "p90")
    d = d.sort("date").with_columns(pl.exclude("date", *sizes).fill_null(0)).join(spy, on="date", how="left").sort("date")
    return d.with_columns(net=C("gross") - C("cost"), turnover=C("bought") + C("sold"), spy=C("spy").fill_null(0.0))


def table(x: pl.DataFrame, z: pl.DataFrame, net: pl.DataFrame) -> list[dict]:
    """The trades: the edge per dollar with every trade counted at a full unit, as in the reports, and the part in this book."""
    spec = {k: v.spec for m in H.plan().values() for k, v in m.items()}
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    year, ny = cal.astype("datetime64[Y]").astype(int) + 1970, net["date"].dt.year().to_numpy()
    mins = (C("x_session") - C("session")).dt.total_days() * 1440 + C("x_t").clip(None, 390) - C("t").clip(0, None)
    rows, periods = [], spans()
    for k in NAMES:
        t, b, v = x.filter(C("trade") == k).with_columns(tier=pl.lit("all")), z.filter((C("trade") == k) & (C("usd") >= SMALL)), net[k].to_numpy()
        row = {"trade": k, "hold_min": float(t.select(mins.median()).item()), "days": spec[k].days, "last": str(t["session"].max())}
        for s, ys in (periods | {str(y): (y,) for y in periods["all"]}).items():
            q, w = r5_run.describe(t, cal[np.isin(year, list(ys))], 2 * spec[k].days, ys), b.filter(C("session").dt.year().is_in(list(ys)))
            r = v[np.isin(ny, list(ys))] / B.CAPITAL
            row[s] = {c: q.get(c) for c in ("n", "days", "gross", "t", "cost", "median", "long", "short")} | {
                "hit": float((t.filter(C("session").dt.year().is_in(list(ys)))["gross"] > 0).mean()) if q["n"] else None,
                "a_year": w.height / r.size * 252, "size": float(w["usd"].mean()) if w.height else None,
                "ret": float(r.mean() * 252), "sharpe": float(r.mean() / r.std(ddof=1) * 252**0.5) if r.std() > 0 else None,
            }  # fmt: skip
        rows.append(row)
    return rows


def _text(name: str, x: str) -> None:
    """Text in ``ROOT``, whole or not at all: the dashboard may be reading."""
    tmp = ROOT / f"{name}.tmp"
    tmp.write_text(x, encoding="utf-8")
    _replace(tmp, ROOT / name)


def build(how: str) -> None:
    H._open()
    x = load()
    m, weights = B.marks(x), None
    if how == "tilt":
        from veyra.research.intraday import strategy_mvo as V  # it builds on this module

        ordered, weights = V.tilted(x, m)
        z = sized(ordered, SIZINGS[how])
    else:
        z = sized(x, SIZINGS[how])
    g, n = (B.wide(B.pnl(z, m), c) for c in ("gross", "net"))
    d = daily(z, m).with_columns(sizing=pl.lit(how))
    if not (np.allclose(d["net"], K.total(n) / B.CAPITAL) and d["peak"].max() < SIZINGS[how].cap + 1e-6):
        raise ValueError("the daily rows don't agree with the book, or a cap is broken")
    if abs(d["turnover"].sum() - 2 * z["u"].sum()) > 1e-6:
        raise ValueError("not every position was sold")
    rows = table(x, z, n)
    ROOT.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(d, ROOT / f"daily_{how}.parquet")
    a = pl.concat([w.unpivot(index="date", variable_name="trade", value_name=c).with_columns(C(c) / B.CAPITAL).select(
        *(("date", "trade", c) if c == "gross" else (c,))) for c, w in (("gross", g.select("date", *NAMES)), ("net", n.select("date", *NAMES)))],
        how="horizontal")  # fmt: skip
    # the trades behind it, counted as in ``table``
    c = z.filter(C("usd") >= SMALL).group_by("trade", date=C("session")).agg(n=pl.len(), usd=C("usd").sum())
    write_parquet_atomic(a.join(c, on=["date", "trade"], how="left", maintain_order="left").with_columns(C("n", "usd").fill_null(0)),
                         ROOT / f"alphas_{how}.parquet")  # fmt: skip
    if weights:
        for r in rows:
            r["weights"] = weights["weights"][r["trade"]]
        _text("weights.json", json.dumps(weights, indent=1))
    _text(f"table_{how}.json", json.dumps(rows))
    y = d["date"].dt.year()
    for s, ys in spans().items():
        q = d.filter(y.is_in(list(ys)))
        a, b = (B.stats(q[c].to_numpy() * B.CAPITAL) for c in ("gross", "net"))
        print(f"{how} {s}: gross {a['ret']:.1%} net {b['ret']:.1%} vol {b['vol']:.1%} Sharpe {a['sharpe']:.2f} / {b['sharpe']:.2f} t {b['t']:.1f} "
              f"largest loss from a peak {b['dd']:.1%} | {q['trades'].mean():.0f} trades in {q['names'].mean():.0f} stocks a session, "
              f"turnover {q['turnover'].mean():.0%}, peak {q['peak'].mean():.0%}")  # fmt: skip


if __name__ == "__main__":
    build(sys.argv[1])
