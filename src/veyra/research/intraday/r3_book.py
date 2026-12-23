"""One book of the round-3 trades that held on 2022-2023 (owner's request, 2026-12-22).

``python -m veyra.research.intraday.r3_book price [modules]`` prices the trades of
``r3_confirm.PLAN`` once more with unchanged settings and keeps them (``ROOT``);
``... book`` combines them. The rules of the main book were fixed before any combined result:

- $1M of capital, ``UNIT`` = $25,000 a trade in equal dollars, cut to what the engine could fill;
- open stock positions never exceed ``Rules.cap`` x capital: orders of one decision time that ask
  for more than the room left shrink by the same factor. Room is taken by what was ordered until
  the decision time has passed, then by what was filled;
- LL21 gives way to LL25 in the same name, session and side (one effect); the two holding periods
  of EV110 get half a unit each (same entries); one name and side holds at most ``Rules.name``;
- each trade keeps its own hedge and its own costs at $25,000. Opposite trades in one name are not
  netted, so costs are a little too high.

Profit is booked by session: a position held over nights is marked at each close.
"""

from __future__ import annotations

import argparse
import logging
from dataclasses import dataclass

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3, r3_confirm, r3_run
from veyra.research.intraday import r3_ref as R

log = logging.getLogger(__name__)

ROOT = R.ROOT / "book"
CAPITAL, UNIT = 1_000_000.0, 25_000.0
FAILED = ("TS27", "FL26", "EV21", "LL77")  # did not hold on 2022-2023
HALF = ("EV110", "EV110 3d")
KEEP = ["security_id", "session", "x_session", "side", "t", "e_t", "x_t", "x_kind", "x_flag", "hedge", "beta",
        "weight", "frac", "sigma", "rank", "gross", "gross_u", "ret", "hedge_ret", "cost", "cost_borrow",
        "px_e"]  # fmt: skip


def label(thesis: str, name: str) -> str:
    return "EV110 3d" if thesis == "EV110" and "3 sessions" in name else thesis


def price(modules: list[str]) -> None:
    """The plan's trades of ``modules`` on both windows, exactly as they were tested."""
    ROOT.mkdir(parents=True, exist_ok=True)
    for m in modules:
        use = [r3_confirm.variant(*x) for x in r3_confirm.PLAN if x[0] == m]
        for w in ("ex", "cf"):
            tr = r3_run.trades(m, w, variants=use)
            for v in use:
                k = label(v.thesis, v.name)
                r = r3.run(tr[r3_run._key(v.fn)], v.spec, w,
                           f"{v.thesis} {v.name} (combined book, same trades)", allow_cf=True)  # fmt: skip
                r.trades.select(KEEP).with_columns(pl.lit(k).alias("trade")).write_parquet(
                    ROOT / f"{k.replace(' ', '_')}__{w}.parquet"
                )
                log.info("%s %s: %r", k, w, r)


def load(failed: bool = False) -> pl.DataFrame:
    """The priced trades of 2012-2023, by session and decision time."""
    fs = [p for p in sorted(ROOT.glob("*__*.parquet"))
          if failed or p.stem.split("__")[0] not in FAILED]  # fmt: skip
    x = pl.concat([pl.read_parquet(p) for p in fs], how="diagonal_relaxed")
    return x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")


def marks(x: pl.DataFrame) -> pl.DataFrame:
    """``i``, ``date``, ``g``: each trade's gross return booked on each session it was held. The
    parts add up to ``gross``.

    The hedge is valued back from the last close, where both legs leave. A trade that enters at the close and leaves
    before one (at the open) has its hedge valued forward from the entry's close instead."""
    one = x.filter(pl.col("x_session") == pl.col("session"))
    out = [one.select("i", pl.col("session").alias("date"), pl.col("gross").alias("g"))]
    n = x.filter(pl.col("x_session") != pl.col("session"))
    if n.height:
        ys = range(n["session"].min().year, n["x_session"].max().year + 1)
        d = pl.concat([r3.days(y).select("security_id", "date", "close", "tr") for y in ys])
        tick = {}
        for y in ys:
            tick |= {(y, k): v[0] for k, v in r3._etf_ids(y).items()}
        cal = r3.calendar().select("date", "early")
        h = n.select("i", "security_id", "session", "x_session", "side", "beta", "gross", "hedge_ret", "px_e", "e_t", "x_kind",
                     pl.struct(pl.col("session").dt.year().alias("y"), "hedge").map_elements(
                         lambda r: tick.get((r["y"], r["hedge"])), return_dtype=pl.String).alias("hid"))  # fmt: skip
        g = h.join(cal, how="cross").filter(
            (pl.col("date") >= pl.col("session")) & (pl.col("date") <= pl.col("x_session"))
        )
        e = d.rename({"security_id": "hid", "tr": "htr"}).drop("close")
        g = g.join(d, on=["security_id", "date"], how="left").join(
            e, on=["hid", "date"], how="left"
        )
        g = g.sort("i", "date").with_columns(pl.col("tr", "htr").forward_fill().over("i"))
        first = lambda c: pl.col(c).first().over("i")  # noqa: E731
        stock = first("close") / pl.col("px_e") * pl.col("tr") / first("tr") - 1
        end = pl.when(first("early")).then(r3.NMIN_EARLY).otherwise(r3.NMIN)
        fwd = (pl.col("e_t") >= end) & (pl.col("x_kind") != r3.CLOSE)
        back = (1 + pl.col("hedge_ret")) * pl.col("htr") / pl.col("htr").last().over("i") - 1
        hedge = pl.when(fwd).then(pl.col("htr") / first("htr") - 1).otherwise(back)
        cum = pl.col("side") * (stock - pl.col("beta") * hedge.fill_null(0.0))
        last = pl.col("date") == pl.col("x_session")
        g = g.with_columns(pl.when(last).then(pl.col("gross")).otherwise(cum).alias("c"))
        g = g.with_columns((pl.col("c") - pl.col("c").shift(1).over("i").fill_null(0.0)).alias("g"))
        out.append(g.select("i", "date", "g"))
    return pl.concat(out)


@dataclass(frozen=True)
class Rules:
    cap: float = 1.0  # open stock positions, times capital
    name: float = 50_000.0  # one name and side
    risk: bool = False  # units of equal risk instead of equal dollars


def sizes(x: pl.DataFrame, r: Rules) -> pl.DataFrame:
    """Dollars ordered and filled for every trade of ``x`` (sorted by session and ``t``)."""
    peer = x.filter(pl.col("trade") == "LL25").select("security_id", "session", "side")
    dup = x.filter(pl.col("trade") == "LL21").join(peer, on=["security_id", "session", "side"],
                                                   how="semi")["i"]  # fmt: skip
    u = UNIT * x["weight"].to_numpy()
    u = np.where(x["trade"].is_in(HALF).to_numpy(), u / 2, u)
    u = np.where(x["i"].is_in(dup.implode()).to_numpy(), 0.0, u)
    if r.risk:  # by volatility known the day before; never above the equal-dollar unit
        s = x["sigma"].fill_null(strategy="mean").to_numpy()
        u = u * np.clip(0.02 / s, 0.2, 1.0)
    s = x["session"].to_numpy().astype("datetime64[D]").astype(np.int64)
    sx = x["x_session"].to_numpy().astype("datetime64[D]").astype(np.int64)
    t, xt = x["t"].to_numpy(), x["x_t"].to_numpy()
    # when the position is gone, on one clock: sessions in minutes
    gone = sx * 1440 + np.minimum(xt, 1000)
    now = s * 1440 + t
    key = (x["security_id"] + x["side"].cast(pl.String)).to_numpy()
    frac = x["frac"].to_numpy()
    asked, filled, room_used = np.zeros(x.height), np.zeros(x.height), np.zeros(x.height)
    live: list[int] = []
    cuts = np.flatnonzero(np.diff(now, prepend=now[0] - 1))
    for a, b in zip(cuts, np.append(cuts[1:], x.height), strict=True):
        live = [q for q in live if gone[q] > now[a]]
        held: dict[str, float] = {}
        for q in live:
            held[key[q]] = held.get(key[q], 0.0) + filled[q]
        want = u[a:b].copy()
        ks = key[a:b]
        for k in set(ks[want > 0]):
            m = ks == k
            top = max(r.name - held.get(k, 0.0), 0.0)
            if want[m].sum() > top:
                want[m] *= top / want[m].sum()
        room = max(r.cap * CAPITAL - sum(held.values()), 0.0)
        tot = want.sum()
        f = min(1.0, room / tot) if tot > 0 else 1.0
        asked[a:b] = want * f
        room_used[a:b] = f
        # the engine's fill at one full unit is a dollar limit; a smaller order may fill whole
        filled[a:b] = np.minimum(asked[a:b], frac[a:b] * UNIT)
        live += [q for q in range(a, b) if filled[q] > 0]
    return x.with_columns(
        asked=pl.Series(asked), usd=pl.Series(filled), scaled=pl.Series(room_used)
    )


def pnl(x: pl.DataFrame, m: pl.DataFrame) -> pl.DataFrame:
    """Profit in dollars by session and trade: gross and net (costs on the entry session)."""
    g = m.join(x.select("i", "trade", "usd"), on="i").group_by("date", "trade").agg(
        (pl.col("g") * pl.col("usd")).sum().alias("gross"))  # fmt: skip
    c = x.group_by(pl.col("session").alias("date"), "trade").agg(
        (pl.col("cost") * pl.col("usd")).sum().alias("cost")
    )
    p = g.join(c, on=["date", "trade"], how="full", coalesce=True).with_columns(
        pl.col("gross", "cost").fill_null(0.0)
    )
    return p.with_columns(net=pl.col("gross") - pl.col("cost")).sort("date", "trade")


def wide(p: pl.DataFrame, value: str) -> pl.DataFrame:
    """Every session from 2012 to ``config.RESEARCH_END`` by trade, zero where nothing was held."""
    cal = r3.calendar().filter(pl.col("date").dt.year().is_between(2012, config.RESEARCH_END.year)).select("date")
    w = p.pivot(on="trade", index="date", values=value)
    return cal.join(w, on="date", how="left").fill_null(0.0).sort("date")


def stats(v: np.ndarray, lag: int = 5) -> dict:
    """Of a daily series in dollars, on constant capital."""
    r = v / CAPITAL
    sd = r.std(ddof=1)
    eq = np.cumsum(r)
    se = np.sqrt(r3._long_run(r - r.mean(), lag)) / r.size
    return {"ret": r.mean() * 252, "vol": sd * np.sqrt(252), "sharpe": r.mean() / sd * np.sqrt(252),
            "t": r.mean() / se, "dd": float((np.maximum.accumulate(np.append(0, eq))[1:] - eq).max()),
            "worst": r.min()}  # fmt: skip


def _line(name: str, gross: np.ndarray, net: np.ndarray, year: np.ndarray) -> str:
    out = [name]
    for on in (year < 2022, year >= 2022, year > 0):
        g, n = stats(gross[on]), stats(net[on])
        out.append(
            f"{g['ret']:.1%} / {n['ret']:.1%}, {g['sharpe']:.2f} / {n['sharpe']:.2f}, dd {n['dd']:.1%}"
        )
    return " | ".join(out)


def sleeves(value: str) -> dict[str, tuple[float, float]]:
    """Sharpe on 2012-21 and 2022-23 of the nine trades and of all thirteen, each trade scaled to
    the same 2012-21 volatility: what leaving out the four failures adds by hindsight."""
    x = load(failed=True)
    half = pl.when(pl.col("trade").is_in(HALF)).then(0.5).otherwise(1.0)
    p = pnl(x.with_columns(usd=UNIT * pl.col("frac") * half), marks(x))
    v, g = wide(p, value), wide(p, "gross")
    ex = (g["date"].dt.year() < 2022).to_numpy()
    out = {}
    for name, drop in (("nine", FAILED), ("thirteen", ())):
        r = sum(v[c].to_numpy() / g[c].to_numpy()[ex].std() * (0.5**0.5 if c in HALF else 1)
                for c in g.columns if c != "date" and c not in drop)  # fmt: skip
        out[name] = (stats(r[ex])["sharpe"], stats(r[~ex])["sharpe"])
    return out


def report() -> None:
    """Prints the figures of ``docs/alpha_research/intraday3/book_2012_2023.md``."""
    x = load()
    m = marks(x)
    print("book | 2012-21 | 2022-23 | 2012-23 (gross / net a year, Sharpe, net drawdown)")
    for name, r in (("main", Rules()), ("cap 0.5x", Rules(cap=0.5)), ("cap 2x", Rules(cap=2.0)),
                    ("equal risk", Rules(risk=True))):  # fmt: skip
        z = sizes(x, r)
        p = pnl(z, m)
        g, n = wide(p, "gross"), wide(p, "net")
        c = [k for k in g.columns if k != "date"]
        yr = g["date"].dt.year().to_numpy()
        gs, ns = g.select(c).to_numpy().sum(axis=1), n.select(c).to_numpy().sum(axis=1)
        print(_line(name, gs, ns, yr))
        if name != "main":
            continue
        z.write_parquet(ROOT / "main_trades.parquet")
        n.with_columns(gross=pl.Series(gs), net=pl.Series(ns)).write_parquet(
            ROOT / "main_daily.parquet"
        )
        usd = wide(z.group_by(pl.col("session").alias("date")).agg(pl.col("usd").sum(), trade=pl.lit("usd")),
                   "usd")["usd"].to_numpy()  # fmt: skip
        for extra in (5, 10, 20):
            print(_line(f"  {extra} bp more per trade", gs, ns - usd * extra / 1e4, yr))
        ym = g["date"].dt.strftime("%Y-%m").to_numpy()
        for label_, off in (("without March 2020", ym == "2020-03"), ("without 2020", yr == 2020)):
            print(_line(f"  {label_}", gs[~off], ns[~off], yr[~off]))
        for y in np.unique(yr):
            a, b = stats(gs[yr == y]), stats(ns[yr == y])
            print(f"  {y}: gross {a['ret']:.1%}, net {b['ret']:.1%}, vol {b['vol']:.1%}, "
                  f"net Sharpe {b['sharpe']:.2f}, dd {b['dd']:.1%}")  # fmt: skip
        for s_, k in (("long", 1), ("short", -1)):
            q = z.filter(pl.col("side") == k)
            v = q.join(m, on="i").select((pl.col("g") * pl.col("usd")).sum()).item()
            cost = q.select((pl.col("cost") * pl.col("usd")).sum()).item()
            print(
                f"  {s_}: ${q['usd'].sum() / 12e6:.1f}M a year, gross {v / 12e3:.0f}k, net {(v - cost) / 12e3:.0f}k"
            )
        for k in c:
            v = n[k].to_numpy()
            print(f"  {k}: net ${v.sum() / 12e3:.1f}k a year, Sharpe alone {stats(v)['sharpe']:.2f}, "
                  f"book without it {stats(ns - v)['sharpe']:.2f}")  # fmt: skip
    for value in ("gross", "net"):
        print("equal-risk trades,", value, sleeves(value))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("what", choices=["price", "book"])
    p.add_argument("modules", nargs="*")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if a.what == "book":
        report()
    else:
        price(a.modules or list(dict.fromkeys(x[0] for x in r3_confirm.PLAN)))
