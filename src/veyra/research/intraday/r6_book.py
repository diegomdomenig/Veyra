"""The intraday book of rounds 3 to 6 on 2012-2023 (``python -m veyra.research.intraday.r6_book [price|fair]``).

``price`` prices the two second-batch trades (EV34, EV129) as ``r3_book`` priced the first nine; the others are the kept
trades of ``r5_run judge`` (2012-2021) and ``r6_confirm`` (2022-2023). ``fair`` prints the figure without hindsight. Sizing, marking and costs are those of ``r3_book``.

Fixed before any combined result was seen:

- **In:** every trade that earned more than its cost in 2022-2023 and was positive in both years: the nine of round 3 (EV122
  without its shorts in fund names), EV34 and EV129, and ``NEW``. ``THIN`` are those of them whose 2022-2023 mean
  hangs on a few days (it doesn't survive losing the best six); the main book holds them, one line shows it without.
- **Out although positive:** FA-03 (fills after a halt can't be trusted), BG-03 and UD-02 (hardly over their cost). NW-01 and FI-02 trade
  the same forms as EV110: they are a variant that takes its place, not an addition.
- PX-06, FA-04 and PF45 were still running when this was fixed. PX-06 held as well; it is shown as a variant, and the main book stays.
- $25,000 a trade; open positions up to the capital of $1M, and as variants twice and four times that.
- **The fair figure** is ``everything``: all trades fixed before their look at 2022-2023, winners and losers alike, each at the same
  2012-2021 volatility. The books themselves are chosen after the fact and flatter 2022-2023.
"""

from __future__ import annotations

import logging
import re
import sys

import numpy as np
import polars as pl

from veyra.research.intraday import r3, r3_confirm, r3_run
from veyra.research.intraday import r3_book as B

ROOT = B.R.ROOT.parent
OUT = ROOT / "r6" / "book"
JUDGED, CHECKED = ROOT / "r5" / "judged", ROOT / "r6" / "checked"
SECOND = {"EV34": ("f114_dividends", "raises of 10%, first dividends, cuts; 3 sessions"),
          "EV129": ("f144_which_calls", "at hold or sell, short, 3 sessions")}  # fmt: skip
OLD = ("LL25", "LL21", "EV111", "EV110", "EV110 3d", "EV39", "EV12", "LL58")
NEW = {
    "EV122": "f464_ratings_by_owner__EV122 ranks 1001-2000, no shorts in fund names",
    "L-04": "f301_limit__L-04 main: limit at a third",
    "LW-01": "f454_last_word__LW-01 main: results or a call today, close to open",
    "E-01 up": "f307_pay_tent__E-01 main, up",
    "E-01 down": "f307_pay_tent__E-01 main, down",
    "RT-02": "f463_small_public__RT-02 main: top third by memory",
    "LD-12": "f450_morning_after_jump__LD-12 risers since the open, lone and in a herd",
    "FI-13": "f451_quiet_filings__FI-13 both fifths, no table in the release",
    "CR-06": "f460_noon_and_analysts__CR-06 main: downgrades in fund names, bought",
    "ST-02": "f458_who_trades__ST-02 trade: twenty deepest gaps, household names",
    "SH-02": "f403_who_sells__SH-02 fourth or later, sector fund as hedge",
    "UD-03": "f426_fair_open__UD-03 main: pinned targets 12 bp under the fair start, to the close",
}
THIN = ("SH-02", "FI-13")
FORMS = {
    "NW-01": "f429_form_in_session__NW-01 main: ranks 1-1000, to the close",
    "NW-01 small": "f429_form_in_session__NW-01 ranks 1001-2000",
    "FI-02": "f430_second_audience__FI-02 main: closing auction to the next",
}
# looked at in 2022-2023 and left out: they count in ``everything``
OUTSIDE = {
    "RT-05": "f462_waited_for_the_bell__RT-05 nights without an item, weight by all tickets",
    "P5-01": "f303_night_list_twice__P5-01 main: night list, limit at the 15:40 price",
    "CR-01": "f460_noon_and_analysts__CR-01 main: household names with the rating, fund names against it",
    "S-01": "f304_noticed_yesterday__S-01 main: noticed, net bought and up, short share high",
    "S-03": "f303_night_list_twice__S-03 main: traded before the open, short share high",
    "SH-10": "f407_jumps_sold__SH-10 main: up 8% yesterday, 2% higher this morning, no item",
    "FI-07": "f451_quiet_filings__FI-07 main: evening form, no plan, from the open, 3 sessions",
    "UD-02": "f431_pinned_targets__UD-02 main: quiet deal morning, third close",
    "BG-02": "f426_fair_open__BG-02 main: silent giants, 2.5 deviations from fair, to 10:15",
    "BG-03": "f452_first_hour__BG-03 main: silent giants beside an overnight event, to 10:30",
    "FA-03": "f405_reopenings__FA-03 main: jump of 3% after a stop, faded, out after 30 minutes",
    "RG-02": "f410_moved_days__RG-02 main: SPY moved, next open",
    "FA-04": "f402_empty_news__FA-04 final: no item of any kind, one minute after the touch",
    "PX-06": "f404_locked_bid__PX-06 repair: from the touch of -8.5%, lock or not, to the close",
    "PF45": "f449_after_the_fall__PF45 day: five or more fallers before",
    "CO-01": "f445_night_doors__CO-01 main: the lift is with us, 15:41 to the open",
    "RG-01": "f447_both_sides__RG-01 main: index still, both sides",
    "AF-09": "f447_both_sides__AF-09 main: days 4 and 5 of the five, swollen on 1 and 2",
    "AF-03": "f439_last_half_hour__AF-03 main: pressure over the line, auction",
}


def price() -> None:
    """EV34 and EV129 on both windows, exactly as they were tested."""
    OUT.mkdir(parents=True, exist_ok=True)
    for k, (m, name) in SECOND.items():
        v = r3_confirm.variant(m, k, name)
        for w in ("ex", "cf"):
            tr = r3_run.trades(m, w, variants=[v])
            r = r3.run(tr[r3_run._key(v.fn)], v.spec, w, f"{k} {name} (combined book, same trades)", allow_cf=True)
            r.trades.select(B.KEEP).write_parquet(OUT / f"{k}__{w}.parquet")
            print(k, w, r, flush=True)


def trades(trade: str) -> pl.DataFrame:
    """The priced trades of 2012-2023; empty where a half is still missing."""
    line = {**NEW, **FORMS, **OUTSIDE}.get(trade)
    if line:
        f = re.sub("[^A-Za-z0-9_.-]+", "_", line) + ".parquet"
        fs = [JUDGED / f, CHECKED / f]
    else:
        fs = [(OUT if trade in SECOND else B.ROOT) / f"{trade.replace(' ', '_')}__{w}.parquet" for w in ("ex", "cf")]
    if not all(f.exists() for f in fs):
        return pl.DataFrame()
    x = pl.concat([pl.read_parquet(f, columns=B.KEEP) for f in fs], how="vertical_relaxed")
    return x.with_columns(trade=pl.lit(trade))


def load(names) -> pl.DataFrame:
    x = pl.concat([t for n in names if (t := trades(n)).height], how="vertical_relaxed")
    return x.sort("session", "t", "trade", "security_id", "side").with_row_index("i")


def daily(names, rules: B.Rules) -> tuple[pl.DataFrame, pl.DataFrame, pl.DataFrame]:
    """The sized trades, and gross and net profit by session and trade."""
    x = load(names)
    z = B.sizes(x, rules)
    p = B.pnl(z, B.marks(x))
    return z, B.wide(p, "gross"), B.wide(p, "net")


def total(w: pl.DataFrame) -> np.ndarray:
    return w.drop("date").to_numpy().sum(axis=1)


def everything(names) -> tuple[dict, pl.DataFrame]:
    """Sharpe (gross, net) before and after 2022 of all ``names`` at equal volatility, with no cap: scaled on 2012-2021."""
    x = load(names)
    x = x.with_columns(usd=B.UNIT * pl.col("frac") * pl.col("weight"))
    # in parts: a position held over night is crossed with the calendar
    p = pl.concat([B.pnl(y, B.marks(y)) for y in x.iter_slices(15_000)])
    p = p.group_by("date", "trade").agg(pl.col("gross", "cost", "net").sum()).sort("date", "trade")
    g, n = B.wide(p, "gross"), B.wide(p, "net")
    ex = (g["date"].dt.year() < 2022).to_numpy()
    c = [k for k in g.columns if k != "date"]
    s = {k: g[k].to_numpy()[ex].std() for k in c}
    out = {}
    for nm, w in (("gross", g), ("net", n)):
        r = sum(w[k].to_numpy() / s[k] for k in c)
        out[nm] = tuple(round(B.stats(r[q])["sharpe"], 2) for q in (ex, ~ex))
    return out, n


def report(only: str = "") -> None:
    main = (*OLD, *SECOND, *NEW)
    books = {
        "round 3 without EV122": (tuple(k for k in OLD), B.Rules()),
        "main": (main, B.Rules()),
        "main, positions up to 2x": (main, B.Rules(cap=2.0)),
        "main, positions up to 4x": (main, B.Rules(cap=4.0)),
        "main without the thin ones": (tuple(k for k in main if k not in THIN), B.Rules()),
        "NW-01 and FI-02 for EV110": (tuple(k for k in main if not k.startswith("EV110")) + tuple(FORMS), B.Rules()),
        "main, smaller in volatile stocks": (main, B.Rules(risk=True)),
        "main with PX-06": ((*main, "PX-06"), B.Rules()),
        "main without L-04": (tuple(k for k in main if k != "L-04"), B.Rules()),
        "main without ST-02, LD-12 (shares to borrow)": (tuple(k for k in main if k not in ("ST-02", "LD-12")), B.Rules()),
    }
    for name, (names, rules) in books.items():
        if only and only not in name:
            continue
        z, g, n = daily(names, rules)
        yr = g["date"].dt.year().to_numpy()
        gs, ns = total(g), total(n)
        print(B._line(name, gs, ns, yr), flush=True)
        if name not in ("main", "main, positions up to 2x"):
            continue
        usd = B.wide(z.group_by(pl.col("session").alias("date")).agg(pl.col("usd").sum(), trade=pl.lit("usd")), "usd")["usd"].to_numpy()  # fmt: skip
        for extra in (5, 10):
            print(B._line(f"  {extra} bp more per trade", gs, ns - usd * extra / 1e4, yr))
        print(f"  trades a session {z.filter(pl.col('usd') > 0).height / len(yr):.0f}, new positions ${usd.mean() / 1e3:.0f}k, "
              f"share of the orders cut by the cap {(z['scaled'] < 1).mean():.0%}")  # fmt: skip
        print("  by year, net:", " ".join(f"{y}: {B.stats(ns[yr == y])['ret']:.1%} ({B.stats(ns[yr == y])['sharpe']:.1f})" for y in np.unique(yr)))
        if name == "main":
            OUT.mkdir(parents=True, exist_ok=True)
            z.write_parquet(OUT / "main_trades.parquet")
            n.with_columns(gross=pl.Series(gs), net=pl.Series(ns)).write_parquet(OUT / "main_daily.parquet")
        for k in (c for c in n.columns if c != "date"):
            v = n[k].to_numpy()
            late = yr >= 2022
            print(f"  {k:10} net ${v.sum() / 12e3:6.1f}k a year, 2022-23 ${v[late].sum() / 2e3:6.1f}k, Sharpe {B.stats(v)['sharpe']:.2f}, "
                  f"2022-23 {B.stats(v[late])['sharpe']:.2f}, book without it {B.stats(ns - v)['sharpe']:.2f}")  # fmt: skip


def fair() -> None:
    main = (*OLD, *SECOND, *NEW)
    for name, names in (
        ("everything that was fixed before its look", (*OLD, *B.FAILED, *SECOND, *NEW, *FORMS, *OUTSIDE)),
        ("the book's trades", main),
        ("rounds 5 and 6 only, everything", (*NEW, *FORMS, *OUTSIDE)),
    ):
        s, n = everything(names)
        print(f"equal volatility, {name} ({len(n.columns) - 1} trades): Sharpe 2012-21 and 2022-23, {s}", flush=True)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    {"price": price, "fair": fair}.get(sys.argv[-1], report)()
