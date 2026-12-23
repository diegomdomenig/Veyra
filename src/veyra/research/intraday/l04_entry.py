"""L-04 without the opening auction (owner's question, 2026-12-23): ``python -m veyra.research.intraday.l04_entry price 2012 2013 ... | report``.

L-04 is a limit order in the opening auction. Here the same decisions of 09:25 enter by VWAP after it. Exit (closing auction), hedge and
cost model stay.

**The auction is taken out of the minutes.** The bar of the minute in which a stock opens holds its opening print, most of the volume of
09:30-09:32 (median 63 to 71%). ``Stripped`` removes its shares and dollars, so a VWAP is of trades after the print alone.

Two sets of names:

- ``same``: the names whose opening print was inside L-04's limit, so the trades L-04 makes. At 09:30 one sees the print, then buys. Only the
  price of entry differs. ``w0``: 09:30-09:32; ``w1``: 09:31-09:33, for whom needs a minute to see the print; ``w5``, ``w15``, ``w30``, ``w60``: two
  minutes from 5, 15, 30, 60 minutes after 09:30. They show how fast the edge goes;
- ``all``: every name ordered at 09:25, whatever its print (implied move of at least 0.25 daily volatilities), and ``big``: of at least 0.75.

``auction`` repeats L-04 itself. Runs in open mode on ``data/ho_book``; 2024-2026 is a look and is logged.

The reported strategy figures (2026-12-23) are of the 17 trades of that morning, with EV12 and E-01 up.
"""

from __future__ import annotations

import functools
import json
import sys

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3, r5_run
from veyra.research.intraday import r3_book as B
from veyra.research.intraday import r6_book as K
from veyra.research.intraday import r6_holdout as H
from veyra.research.intraday import strategy as ST

OUT = config.PROJECT_ROOT / "data" / "ho_book" / "research" / "intraday" / "l04_entry"
C = pl.col
LATER = (0, 1, 5, 15, 30, 60)
ROWS = r3._Rows


@functools.lru_cache(maxsize=2)
def prints(year: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(D, N): the opening auction's price, shares, and the minute whose bar holds it (-1: unknown, the first bar that traded)."""
    m = r3._minutes(year)
    x = r3.days(year).filter(C("open_ok") & (C("open_vol") > 0)).select("date", "security_id", "open", "open_vol", "open_t")
    pos = pl.DataFrame({"security_id": np.asarray(m.ids).astype(str), "j": np.arange(len(m.ids))})
    x = x.join(pos, on="security_id")
    d, j = np.searchsorted(m.dates.astype("datetime64[D]"), x["date"].to_numpy().astype("datetime64[D]")), x["j"].to_numpy()
    shape = (len(m.dates), len(m.ids))
    px, vol, at = np.full(shape, np.nan), np.zeros(shape), np.full(shape, -1)
    px[d, j], vol[d, j] = x["open"].to_numpy(), x["open_vol"].to_numpy()
    at[d, j] = x["open_t"].fill_null(0).to_numpy() - 1
    return px, vol, at


class Stripped(ROWS):
    """The minutes without the opening print."""

    def __init__(self, year: int, d: np.ndarray, j: np.ndarray) -> None:
        super().__init__(year, d, j)
        raw_px, raw_v = ROWS.px.func(self), np.nan_to_num(np.asarray(self._m.volume[self._d, self._j], np.float64))
        raw_v = np.where(np.isfinite(raw_px), raw_v, 0.0)
        p, v, at = (a[self._d, self._j] for a in prints(year))
        first = np.where((raw_v > 0).any(axis=1), (raw_v > 0).argmax(axis=1), 0)
        at = np.where(at < 0, first, np.minimum(at, r3.NMIN - 1))
        n = np.arange(len(at))
        bar, bv = raw_px[n, at], raw_v[n, at]
        left = bv - v
        has = v > 0
        with np.errstate(invalid="ignore", divide="ignore"):
            q = (bar * bv - p * v) / left
        # what is left is under 0.1% of the bar, or priced outside the bar's range: nothing that can be used
        lo, hi = np.asarray(self._m.low[self._d, self._j])[n, at] * (1 - 1e-4), np.asarray(self._m.high[self._d, self._j])[n, at] * (1 + 1e-4)
        ok = (left > 1e-3 * bv) & np.isfinite(q) & (q >= lo) & (q <= hi)
        raw_px[n, at] = np.where(has, np.where(ok, q, np.nan), bar)
        raw_v[n, at] = np.where(has, np.where(ok, left, 0.0), bv)
        early = has[:, None] & (np.arange(r3.NMIN)[None, :] < at[:, None])  # trades before the listing exchange opened
        self.px, self.vol = np.where(early, np.nan, raw_px), np.where(early, 0.0, raw_v)


def price(year: int) -> None:
    H._open()
    v = H.plan()["f301_limit"]["L-04"]
    D = r5_run.RD.load(year)
    x = v.fn(D)
    del D
    w = "ex" if year < 2022 else "cf" if year < 2024 else "ho"
    ref = r3.days(year).select(C("date").alias("session"), "security_id", C("open").alias("_o"))
    x = x.join(ref, on=["session", "security_id"], how="left", maintain_order="left")
    inside = (C("side") * (C("limit") - C("_o")) > 0).fill_null(False)
    same, plain = x.filter(inside).drop("_o"), x.drop("_o", "limit")
    vwap = lambda k: r3.Spec(entry="vwap", width=2, delay=k)  # noqa: E731
    moo = r3.Spec(entry="moo")
    big = plain.filter(C("want").abs() >= 0.75)
    runs = {"auction": (same, v.spec)} | {f"same w{k}": (same.drop("limit"), vwap(k)) for k in LATER}
    runs |= {"all auction": (plain, moo), "all w0": (plain, vwap(0)), "big auction": (big, moo), "big w0": (big, vwap(0))}
    out = []
    for k, (t, spec) in runs.items():
        r3._Rows = ROWS if spec.entry != "vwap" else Stripped
        r = r3.run(t, spec, w, f"L-04 {k}", allow_cf=True)
        out.append(r.trades.select(B.KEEP).with_columns(run=pl.lit(k)))
        print(json.dumps({"year": year, "run": k, "orders": t.height, "trades": r.trades.height, "dropped": r.drops}, default=str), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    pl.concat(out, how="vertical_relaxed").write_parquet(OUT / f"{year}.parquet")


def report() -> None:
    x = pl.concat([pl.read_parquet(OUT / f"{y}.parquet") for y in ST.SPANS["all"]], how="vertical_relaxed").with_columns(tier=pl.lit("all"))
    cal = r3.calendar()["date"].to_numpy().astype("datetime64[D]")
    year = cal.astype("datetime64[Y]").astype(int) + 1970
    old = pl.concat([H._past("L-04"), pl.read_parquet(H._file("L-04"))], how="vertical_relaxed")
    a = x.filter(C("run") == "auction")
    print("the auction run repeats L-04:", a.height == old.height and bool(np.allclose(a["gross"].sum(), old["gross"].sum())), a.height, old.height)
    spans = {k: v for k, v in ST.SPANS.items() if k != "all"}
    late = (C("session") >= pl.date(2026, 7, 1))
    for (k,), t in x.group_by("run", maintain_order=True):
        q = [r5_run.describe(t, cal[np.isin(year, list(ys))], 0, ys) for ys in spans.values()]
        print(f"{k:12}", " | ".join(f"{s} {d['gross']:6} (t {d['t']:5}) cost {d['cost']:4} n {d['n']:6} size {d['size']}" for s, d in zip(spans, q, strict=True)),
              "| H2 2026", r5_run.mean(t.filter(late)))  # fmt: skip
    # the same trades on both sides, each at the auction trade's weight
    key = ["security_id", "session", "side"]
    for k in LATER:
        b = x.filter(C("run") == f"same w{k}").select(*key, g2="gross")
        j = a.join(b, on=key)
        print(f"paired w{k}: matched {j.height / a.height:.1%};", " | ".join(
            f"{s} auction {r5_run.mean(z)} vwap {r5_run.mean(z.with_columns(gross=C('g2')))}"
            for s, ys in spans.items() for z in [j.filter(C("session").dt.year().is_in(list(ys)))]))  # fmt: skip


def swap(run: str) -> None:
    """L-04 alone, and the strategy, with the entry ``run`` in L-04's place: sized by volatility, $1M."""
    x = pl.concat([pl.read_parquet(OUT / f"{y}.parquet").filter(C("run") == run) for y in ST.SPANS["all"]], how="vertical_relaxed")
    l04 = x.drop("run").with_columns(trade=pl.lit("L-04"))
    full = pl.concat([ST.load().drop("i").filter(C("trade") != "L-04"), l04.select([*B.KEEP, "trade"])], how="vertical_relaxed")
    for what, t in (("L-04 alone", l04), ("strategy", full)):
        t = t.sort("session", "t", "trade", "security_id", "side").with_row_index("i")
        p = B.pnl(B.sizes(t, ST.SIZINGS["vol"]), B.marks(t))
        g, n = B.wide(p, "gross"), B.wide(p, "net")
        yr = n["date"].dt.year().to_numpy()
        G, N = K.total(g), K.total(n)
        for s, ys in ST.SPANS.items():
            on = np.isin(yr, list(ys))
            e, f = B.stats(G[on]), B.stats(N[on])
            print(f"{run:9} {what:10} {s:3} gross {e['ret']:6.1%} net {f['ret']:6.1%} Sharpe {e['sharpe']:5.2f} / {f['sharpe']:5.2f} largest loss from a peak {f['dd']:.1%}", flush=True)
        pl.DataFrame({"date": n["date"], "gross": G, "net": N}).write_parquet(OUT / f"daily_{run.replace(' ', '_')}_{what.replace(' ', '_')}.parquet")


if __name__ == "__main__":
    if sys.argv[1] == "price":
        for y in sys.argv[2:]:
            price(int(y))
    elif sys.argv[1] == "report":
        report()
    else:
        swap(sys.argv[2])
