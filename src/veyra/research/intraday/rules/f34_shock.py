"""F34: a stock leaves its sector within the hour. Without news it comes back; with news, or a
crowd of trades, it goes on."""

import numpy as np
import polars as pl

from . import MAD, Spec, Variant, partial, sector

FIRST, LAST = 60, 330  # decisions 10:30-15:00: the 30-minute window starts after 10:00


def shocks(D, w=30, floor=2.5, first=FIRST) -> pl.DataFrame:
    """Every 5 minutes, the names whose residual (to the sector) return over the last ``w``
    minutes is beyond ``floor`` of its normal volatility: z, relative volume, last price, and the
    news items in the window, in the last two hours and since the previous close."""
    key = f"_shocks_{w}_{floor}_{first}"
    if key in D.__dict__:
        return D.__dict__[key]
    ok = D.pre["member"] & (D.pre["rank"] >= 0)
    out = []
    for t in range(first, LAST + 1, 5):
        with np.errstate(invalid="ignore", divide="ignore"):
            z = D.resid(D.ret(t - w, t)) / D.vol(t - w, t, resid=True)
            d, j = np.nonzero(ok & (np.abs(z) >= floor))
            r = D.ret(t - w, t) / D.vol(t - w, t)
            m = r[:, D.etf["SPY"]]
        if d.size:
            v, p = D.rvol(t - w, t)[d, j], D.price(t)[d, j]
            out.append(pl.DataFrame({
                "d": d, "j": j, "t": np.full(d.size, t), "z": z[d, j], "rvol": v, "last": p,
                "rtr": D.rtrades(t - w, t)[d, j], "mkt": np.abs(m[d]),
                "n_win": D.news_count(d, j, t - w, t), "n_2h": D.news_count(d, j, t - 120, t),
                "n_day": D.news_count(d, j, None, t), "rank_": D.pre["rank"][d, j],
            }))  # fmt: skip
    x = pl.concat(out).sort("d", "j", "t") if out else pl.DataFrame()
    D.__dict__[key] = x
    return x


def pick(D, side, where, w=30, first=True, wait=0, limit=False, every=5, top=1000, start=FIRST,
         floor=2.5, last=LAST):  # fmt: skip
    """Trades from ``shocks``: rows that satisfy ``where`` (a polars expression), the first a name
    has that session (``first``), decided ``wait`` minutes later if no item of news came since
    (``wait`` > 0). ``limit``: rest at the last price for 15 minutes instead of paying the spread."""
    x = shocks(D, w, floor, start)
    if not x.height:
        return D.frame([], [], 0, [])
    x = x.filter(
        where & (pl.col("rank_") < top) & (pl.col("t") <= last) & (pl.col("t") % every == 0)
    )
    if first:
        x = x.unique(["d", "j"], keep="first", maintain_order=True)
    d, j, t, z = (x[c].to_numpy() for c in ("d", "j", "t", "z"))
    p = x["last"].to_numpy()
    if wait:
        no = D.news_count(d, j, t, t + wait) == 0
        d, j, t, z, p = (a[no] for a in (d, j, t, z, p))
        t = t + wait
    cols = {"z": z}
    if limit:
        cols |= {"limit": p, "expire": t + 15}
    return D.frame(d, j, t, side * np.sign(z), **cols)


Z, R = pl.col("z").abs(), pl.col("rvol")
quiet = pl.col("n_day") == 0
base = sector(partial(pick, side=-1, where=(Z >= 3.5) & (R < 3) & quiet))
follow = sector(partial(pick, side=1, where=(Z >= 3.5) & (pl.col("n_win") > 0)))
novel = sector(partial(pick, side=1, where=(Z >= 3.5) & (pl.col("n_win") > 0)
                       & (pl.col("n_day") == pl.col("n_win"))))  # fmt: skip
stale = sector(partial(pick, side=1, where=(Z >= 3.5) & (pl.col("n_win") > 0)
                       & (pl.col("n_day") > pl.col("n_win"))))  # fmt: skip
half = sector(partial(pick, side=-1, where=(Z >= 2.5 * MAD) & (pl.col("n_2h") == 0), first=False,
                      every=30, floor=2.5 * MAD, last=300))  # fmt: skip
burst = partial(pick, side=1, where=(Z >= 3 * MAD) & (R > 8) & (pl.col("rtr") > 5) & (pl.col("n_2h") == 0)
                & (pl.col("mkt") < MAD), w=15, top=2000, floor=3 * MAD)  # fmt: skip
ev6 = sector(partial(pick, side=-1, where=(Z >= 4) & (R >= 3) & quiet, wait=5))


def h(m):
    return Spec(exit="hold", hold=m)


VARIANTS = [
    Variant("LL51", "main: z3.5 no news light volume, close", base, Spec()),
    Variant("LL51", "30 minutes", base, h(30)),
    Variant("LL51", "60 minutes", base, h(60)),
    Variant("LL51", "next close", base, Spec(exit="close", days=1)),
    Variant("LL51", "z5", sector(partial(pick, side=-1, where=(Z >= 5) & (R < 3) & quiet)), Spec()),
    Variant("LL51", "limit at the last price, close",
            sector(partial(pick, side=-1, where=(Z >= 3.5) & (R < 3) & quiet, limit=True)), Spec(entry="limit")),
    Variant("LL51", "all 2000, close", sector(partial(pick, side=-1, where=(Z >= 3.5) & (R < 3) & quiet, top=2000)), Spec()),
    Variant("LL51", "stop at 2% against", base, Spec(stop_bps=200)),
    Variant("TS46", "main: 2.5 units half-hourly, 60 minutes", half, h(60)),
    Variant("TS46", "30 minutes", half, h(30)),
    Variant("TS46", "120 minutes", half, h(120)),
    Variant("TS46", "60 minutes, entered 5 minutes later", half, Spec(exit="hold", hold=60, delay=5),
            "a reversal that vanishes here was only the bid-ask bounce"),
    Variant("EV6", "main: z4 heavy volume, 5-minute wait, 60 minutes", ev6, h(60)),
    Variant("EV6", "15-minute wait, 60 minutes",
            sector(partial(pick, side=-1, where=(Z >= 4) & (R >= 3) & quiet, wait=15)), h(60)),
    Variant("EV6", "5-minute wait, close", ev6, Spec()),
    Variant("LL52", "main: z3.5 with news, follow to close", follow, Spec()),
    Variant("LL52", "first news of the day, close", novel, Spec()),
    Variant("LL52", "earlier news too, close", stale, Spec(), "repeat news: should be weaker"),
    Variant("LL52", "60 minutes", follow, h(60)),
    Variant("LL52", "next close", follow, Spec(exit="close", days=1)),
    Variant("TS45", "main: volume over 8x, follow to close", burst, Spec()),
    Variant("TS45", "next open", burst, Spec(exit="open", days=1)),
    Variant("TS45", "three sessions", burst, Spec(exit="close", days=3)),
]  # fmt: skip
