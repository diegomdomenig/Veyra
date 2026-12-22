"""F75: news on a well-known company moves a small one with a similar ticker or name; it comes back."""

import re
from datetime import date
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, partial, ratio
from . import _cross as X

GENERIC = {"american", "first", "united", "national", "general", "international", "global", "the", "new", "north",
           "south", "southern", "northern", "western", "eastern", "pacific", "atlantic", "central", "home", "advanced",
           "universal", "applied", "summit", "liberty", "capital", "community", "energy", "health", "federal"}  # fmt: skip
EPOCH = date(1970, 1, 1).toordinal()


@lru_cache(maxsize=1)
def _names() -> pl.DataFrame:
    x = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet").select(
        "security_id", "ticker", "name", "start_date", "end_date")  # fmt: skip
    word = [(re.findall(r"[a-z0-9]+", (s or "").lower()) or [""])[0] for s in x["name"]]
    return x.with_columns(pl.Series("word", word)).drop("name")


def alike(D, how="both"):
    """(a, b, first day, last day): names whose tickers of three letters or more differ by one letter changed, added or dropped,
    or whose names start with the same rare word (at most four names share it), and when both went by them."""
    pos = pl.DataFrame({"security_id": D.ids.astype(str), "j": np.arange(D.N)})
    y = _names().filter(
        (pl.col("start_date") <= D.dates[-1].astype(object))
        & (pl.col("end_date") >= D.dates[0].astype(object))
    )
    y = y.join(pos, on="security_id")
    rows = (
        y.sort("j", "ticker", "start_date")
        .select("j", "ticker", "word", "start_date", "end_date")
        .rows()
    )
    out = set()

    def add(v):
        for a in v:
            for b in v:
                if rows[a][0] != rows[b][0]:
                    s, e = max(rows[a][3], rows[b][3]), min(rows[a][4], rows[b][4])
                    if s <= e:
                        out.add(
                            (rows[a][0], rows[b][0], s.toordinal() - EPOCH, e.toordinal() - EPOCH)
                        )

    if how != "name":
        key = {}
        for j, s in (
            (n, x[1]) for n, x in enumerate(rows) if re.fullmatch("[A-Z]{3,5}", x[1] or "")
        ):
            for i in range(len(s)):  # one letter changed, or dropped against the full ticker
                key.setdefault((s[:i], "?", s[i + 1 :]), set()).add(j)
                key.setdefault(s[:i] + s[i + 1 :], set()).add(j)
            key.setdefault(s, set()).add(j)
        for k, v in key.items():
            if isinstance(k, tuple) or len(k) >= 3:
                add(v)
    if how != "ticker":
        words = {}
        for n, x in enumerate(rows):
            words.setdefault(x[2], []).append(n)
        for w, v in words.items():
            if len(w) >= 4 and w not in GENERIC and 2 <= len({rows[n][0] for n in v}) <= 4:
                add(v)
    if not out:
        return np.zeros((0, 4), np.int64)
    return np.array(sorted(out), np.int64)


def fade(D, how="both", z=4.0, vol=5.0, times=range(30, 331, 15), twin=True):
    """A name of ranks 1,001-2,000 without news, ``z`` normal moves from its previous close (less beta x SPY) on ``vol`` times its
    volume, while one of the 500 most traded, of another industry and with news, has moved as much the same way and
    is easily confused with it: faded, once a session. ``twin`` False: without such a company (control)."""
    p, sic = alike(D, how), D.pre["sic2"]
    done, out, day = (
        np.zeros((D.D, D.N), bool),
        [],
        D.dates.astype("datetime64[D]").astype(np.int64),
    )
    small, big = D.top(2000, 1000), D.top(500)
    for t in times:
        s = ratio(D.resid(D.ret(None, t), "SPY"), D.vol(None, t, resid=True))
        with np.errstate(invalid="ignore"):
            odd = small & (np.abs(s) >= z) & (D.rvol(0, t) >= vol) & ~done
        d, a = np.nonzero(odd)
        k = X.quiet(D, d, a, t)
        d, a = d[k], a[k]
        match = np.zeros(d.size, bool)
        for i in range(d.size):
            b = np.unique(p[(p[:, 0] == a[i]) & (p[:, 2] <= day[d[i]]) & (day[d[i]] <= p[:, 3]), 1])
            with np.errstate(invalid="ignore"):
                b = b[
                    big[d[i], b]
                    & (s[d[i], b] * np.sign(s[d[i], a[i]]) >= z)
                    & (sic[d[i], b] != sic[d[i], a[i]])
                ]
            match[i] = b.size > 0 and (D.news_count(np.full(b.size, d[i]), b, None, t) > 0).any()
        k = match == twin
        d, a = d[k], a[k]
        done[d, a] = True
        out.append(D.frame(d, a, t, -np.sign(s[d, a])))
    return X.join(D, out)


NC = Spec(exit="close", days=1)
VARIANTS = [
    Variant("LL48", "main: similar ticker or name, next close", fade, NC),
    Variant("LL48", "same close", fade, Spec()),
    Variant("LL48", "similar name only, next close", partial(fade, how="name"), NC),
    Variant(
        "LL48", "smaller moves (z2.5, volume 3x), next close", partial(fade, z=2.5, vol=3.0), NC
    ),
    Variant("LL48", "no confusable company, next close (control)", partial(fade, twin=False), NC),
]
