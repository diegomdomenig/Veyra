"""F412 (round 6; BG-07, FA-02, MS-07): choose the names in which a fade can pay for its own spread.

A fade earns a share of the deviation and pays the spread. The deviation grows with the name's volatility, the
spread with its size and price. Three ways to use that.

**BG-07, volatility is free in the giants.** In ranks 1-200 the spread is set by the tick and competition, not by risk.
*Rule:* LL77 (``f98_resting_bands``: limits 2.5 of the name's own deviations from fair value, its cancels, target fair value,
the rest in the closing auction) in the fifth of ranks 1-200 with the highest daily ``sigma``, sorted each morning; and PF23's
13:00 tails in the same fifth. *Control:* the calmest fifth. *Forecast:* LL77 10 against 5 at 2.4; PF23 6.5 at 5; 3,000 trades a
year. As the band is in own deviations, gross grows by construction: judged by gross over own volatility too. **Dead** if that
falls from calm to wild by more than half, or if the wild fifth nets no more than all giants (7.1 at 2.2 for LL77).

**FA-02, the price list.** Every five minutes from 10:30 to 15:00 the first 5-minute close with a move since the open, less beta
times SPY, beyond 3.5% in ranks 1-200, 4.5% in 201-500, 8% in 501-1000; over $10; no news. Falls are bought, out in the closing
auction, sector ETF at beta; once a day per name. The practice critic's depths and start (10:00 is a state, at the morning's
spread), the truth critic's side (falls; rises are the variant). *Control:* one depth of 4.5% for all sizes: the list must beat
the single number. *Clock:* the list's depths looked at only at 11:00, 12:30 and 14:00, because first touches select local
extremes. *Shallow:* the thesis's 2.5 / 3.5 / 8%. *Forecast:* 12 at 7.5 (model) and 2-5 bp more, the model being too kind after a fall;
1,300 a year. **Dead** if the list doesn't lead the single depth by 2 bp net, or if it doesn't pay the model's cost plus 3.

**MS-07, one list.** 13:00, PF23's score over all of ranks 1-1000, no price band, no news. Expected gain = 5.6 x |score| / 2.9 x sigma / 125 bp;
cost = half the name's own effective spread at midday (median of its last three monthly quote samples, known the session after
the sample) + 2.2; traded when the gain is over 1.5 times the cost, out at the next open (the exit that earned more; the
closing auction beside it). *Control:* as many trades that day by |score| alone. The cost is judged at the *next* sample's spread, so
that luck in the measured one isn't booked as a saving. *Forecast:* 7 at 4. **Dead** if it doesn't beat |score| alone by 1 bp net.

``python -m veyra.research.intraday.rules.f412_own_yardstick`` writes the spreads (``r6/tables/fades_spread.parquet``).

**Result 2012-2017** (12 variants). *BG-07, resting:* 12.3 at 2.4 against 4.2 at 2.2, but 922 of the 14,936 wild fills (842 of 19,655 calm)
are at prices that the clean tape (``trade_buckets``, no late or average-price prints) never saw; they earn 119 (42). Without them and
without targets of that kind 4.2 (t 1.8) at 2.4 and 2.2 at 2.2, and the wild fifth loses in 2015, 2016 and 2017. Dead. *BG-07, 13:00:* 6.6 at 7.3
against 2.9 at 4.6: more gross, still under its cost. *FA-02:* 8.2 (t 2.2) at 10.3, one depth 8.7 at 12.2, fixed clock 6.1 (t 1.3): dead.
*MS-07:* 6.3 at 6.9, by |score| alone 7.6 at 6.2; at the next sample's spreads 0.3 net against 2.3: dead. No bar for 2018-2021."""

from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research.intraday import r3_ref as R

from . import Variant, ratio
from . import _fades6 as F
from . import _levels as L
from . import _r4night as N
from . import _r4score as S
from .f98_resting_bands import L as LIMIT
from .f98_resting_bands import bands

SPREADS = R.ROOT.parent / "r6" / "tables" / "fades_spread.parquet"
END = pl.date(2022, 1, 1)
LIST = ((0, 200, 0.035), (200, 500, 0.045), (500, 1000, 0.08))
SHALLOW = ((0, 200, 0.025), (200, 500, 0.035), (500, 1000, 0.08))
ONE = ((0, 1000, 0.045),)


def build() -> None:
    """Median effective half-spread 11:30-14:30 of every name and sample session, 2012-2021."""
    x = (
        pl.scan_parquet(config.DATA_DIR / "clean" / "intraday" / "quote_spreads_u2000.parquet")
        .filter(pl.col("session_date") < END, ~pl.col("is_etf"), pl.col("bucket").is_between(24, 59))
        .group_by("security_id", "session_date")
        .agg(hs=pl.col("eff_hs_bps").median(), n=pl.col("eff_hs_bps").count())
        .filter(pl.col("n") >= 6).sort("security_id", "session_date").collect()
    )  # fmt: skip
    SPREADS.parent.mkdir(parents=True, exist_ok=True)
    x.write_parquet(SPREADS)


@lru_cache(maxsize=1)
def _spreads() -> pl.DataFrame:
    x = pl.read_parquet(SPREADS).sort("security_id", "session_date")
    return x.with_columns(
        m=pl.col("hs").rolling_median(3, min_samples=1).over("security_id"),
    )


def spread(D):
    """(D, N) the name's own midday half-spread in bp: the median of the last three samples from sessions
    before this one, none older than 150 days."""
    if "_f6_spread" not in D.__dict__:
        x = _spreads()
        day = pl.DataFrame({"d": np.arange(D.D), "session": D.dates.astype("datetime64[D]")})
        day = day.with_columns(pl.col("session").cast(pl.Date))
        g = day.join(
            pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)}), how="cross"
        )
        x = x.with_columns(known=pl.col("session_date") + pl.duration(days=1)).sort("known")
        g = g.sort("session").join_asof(x.select("security_id", "known", "m"), left_on="session",
                                        right_on="known", by="security_id", tolerance="150d",
                                        check_sortedness=False)  # fmt: skip
        out = np.full((D.D, D.N), np.nan)
        out[g["d"].to_numpy(), g["j"].to_numpy()] = (
            g["m"].cast(pl.Float64).fill_null(np.nan).to_numpy()
        )
        D.__dict__["_f6_spread"] = out
    return D.__dict__["_f6_spread"]


def fifth(D, q=5, top=200):
    """(D, N) the fifth of ranks 1-``top`` by daily volatility, 0 the calmest; -1 elsewhere."""
    v = np.where(D.top(top) & (D.pre["sigma"] > 0), D.pre["sigma"], np.nan)
    n = np.isfinite(v).sum(axis=1, keepdims=True)
    r = np.argsort(np.argsort(np.where(np.isfinite(v), v, np.inf), axis=1, kind="stable"), axis=1)
    return np.where(np.isfinite(v), r * q // np.maximum(n, 1), -1)


def rest(D, k=4):
    """LL77's orders in ranks 1-200, fifth ``k`` of volatility."""
    if "_f6_bands" not in D.__dict__:
        D.__dict__["_f6_bands"] = bands(D, lo=0, top=200)
    x = D.__dict__["_f6_bands"]
    d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
    pos = {s: i for i, s in enumerate(D.ids)}
    j = np.array([pos[s] for s in x["security_id"].to_list()], np.int64)
    return x.filter(pl.Series(fifth(D)[d, j] == k))


def giants(D, k=4):
    x = F.base(D)
    return F.put(D, np.where(fifth(D) == k, x, 0))


def touch(D, depth=LIST, side=1, clock=None):
    """First time the residual on SPY since the open is beyond ``depth`` (share, by rank): bought after falls
    (``side`` 1) or sold after rises (-1). ``clock``: looked at only at these minutes."""
    lim = np.full((D.D, D.N), np.inf)
    for a, z, q in depth:
        lim[D.top(z, a)] = q
    done, out = np.zeros((D.D, D.N), bool), []
    for t in clock or range(60, 331, 5):
        r = D.resid(D.ret(0, t), "spy")
        with np.errstate(invalid="ignore"):
            hit = (-side * r > lim) & (D.pre["pc"] > 10) & ~D.early[:, None] & ~done
        d, j = np.nonzero(hit)
        done |= hit
        k = L.quiet(D, d, j, t)
        d, j = d[k], j[k]
        c = {"depth": r, "unit": F.unit(D, t, "spy")}
        c = {n: np.round(v[d, j], 4) for n, v in c.items()}
        out.append(D.frame(d, j, t, np.full(d.size, side), **c))
    return L.concat(D, out)


def listed(D, by="gain", factor=1.5):
    """PF23's score in ranks 1-1000: names whose expected gain is ``factor`` times their own cost
    (``gain``), or as many of the day's by |score| (``score``)."""
    s = S.score(D, F.T)
    s = np.where(D.top(1000) & ~N.news(D, F.T) & ~D.early[:, None] & (D.pre["pc"] >= 5), s, np.nan)
    z = ratio(s, np.nanstd(s, axis=1, keepdims=True))
    own = spread(D)
    gain, cost = 5.6 * np.abs(z) / 2.9 * D.pre["sigma"] / 0.0125, own + 2.2
    with np.errstate(invalid="ignore"):
        k = gain > factor * cost
    if by == "score":
        n = k.sum(axis=1, keepdims=True)
        v = np.where(np.isfinite(z) & np.isfinite(own), -np.abs(z), np.inf)
        r = np.argsort(np.argsort(v, axis=1, kind="stable"), axis=1)
        k = (r < n) & np.isfinite(v)
    return F.put(D, np.where(k, -np.sign(s), 0), own=np.round(own, 3), dev=np.round(z, 3))


VARIANTS = [
    Variant("BG-07", "main: resting bands, wildest fifth of the giants", F.night(rest, k=4), LIMIT),
    Variant("BG-07", "control: resting bands, calmest fifth", F.night(rest, k=0), LIMIT),
    Variant("BG-07", "13:00 score, wildest fifth, to the close", F.day(giants, k=4), F.DAY),
    Variant("BG-07", "control: 13:00 score, calmest fifth, to the close", F.day(giants, k=0), F.DAY),
    Variant("FA-02", "main: falls beyond the list's depth, to the close", F.day(touch, depth=LIST), F.DAY),
    Variant("FA-02", "control: one depth of 4.5% for all", F.day(touch, depth=ONE), F.DAY),
    Variant("FA-02", "the list at 11:00, 12:30 and 14:00", F.day(touch, depth=LIST, clock=(90, 180, 270)), F.DAY),
    Variant("FA-02", "shallow list, 2.5 / 3.5 / 8%", F.day(touch, depth=SHALLOW), F.DAY),
    Variant("FA-02", "rises beyond the list's depth, sold", F.day(touch, depth=LIST, side=-1), F.DAY),
    Variant("MS-07", "main: gain over 1.5 own costs, next open", F.night(listed, by="gain"), F.NIGHT),
    Variant("MS-07", "control: as many by score alone, next open", F.night(listed, by="score"), F.NIGHT),
    Variant("MS-07", "gain over 1.5 own costs, to the close", F.day(listed, by="gain"), F.DAY),
]  # fmt: skip
DIFFS = [
    ("BG-07 main: resting bands, wildest fifth of the giants", "BG-07 control: resting bands, calmest fifth"),
    ("FA-02 main: falls beyond the list's depth, to the close", "FA-02 control: one depth of 4.5% for all"),
    ("MS-07 main: gain over 1.5 own costs, next open", "MS-07 control: as many by score alone, next open"),
]  # fmt: skip

if __name__ == "__main__":
    build()
