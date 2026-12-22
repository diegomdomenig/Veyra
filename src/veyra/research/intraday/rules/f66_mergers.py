"""F66: a takeover target against the terms of its deal.

``merger_terms`` covers 2012-2021 and the old top 1,000. A deal needs both companies' 8-Ks, or a name that
matches the ticker table, to give a pair. The terms are known when the 8-K is accepted, often after
the press release: the first prints may have gone."""

import re
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config

from . import Spec, Variant, hold, partial
from . import _cross as X

WORDS = re.compile(r"\b(inc|incorporated|corp|corporation|company|co|ltd|limited|plc|the|llc|lp|nv|sa|"
                   r"class [a-c]|common stock|com|new|ordinary shares?)\b")  # fmt: skip


def plain(name):
    return " ".join(WORDS.sub(" ", re.sub(r"[^a-z0-9 ]", " ", (name or "").lower())).split())


@lru_cache(maxsize=1)
def deals() -> pl.DataFrame:
    """target, acquirer (null: not in the data), ratio, cash, session and minute from which the terms
    are known."""
    m = pl.read_parquet(X.SEC / "merger_terms.parquet").filter(pl.col("known") < X.END)
    names = pl.read_parquet(config.DATA_DIR / "clean" / "ticker_map.parquet").select(
        "security_id", "name", "start_date", "end_date")  # fmt: skip
    names = names.with_columns(pl.Series("key", [plain(s) for s in names["name"]])).filter(
        pl.col("key") != ""
    )

    def named(col):
        k = m.select("accn", "known", key=pl.Series([plain(s) for s in m[col]])).filter(
            pl.col("key") != ""
        )
        k = k.join(names, on="key").filter(
            pl.col("known").is_between(pl.col("start_date"), pl.col("end_date"))
        )
        return k.unique("accn", keep="first", maintain_order=True).select(
            "accn", pl.col("security_id").alias(col + "_id")
        )

    m = m.join(named("target"), on="accn", how="left").join(
        named("acquirer"), on="accn", how="left"
    )
    own = pl.col("security_id")
    m = m.with_columns(
        a=pl.when(pl.col("filer_role") == "target").then(own).otherwise(pl.col("target_id")),
        b=pl.when(pl.col("filer_role") == "acquirer").then(own).otherwise(pl.col("acquirer_id")),
    ).filter(pl.col("a").is_not_null())  # fmt: skip
    e = X.RD._on_session(m.select(ts="accepted", a="a", b="b", ratio="exchange_ratio", cash="cash_per_share",
                                  kind="consideration", fixed="ratio_fixed"))  # fmt: skip
    # a stock deal starts with the filing that shows who the buyer is, never earlier
    e = e.sort("session", "t").with_columns(pl.col("b").forward_fill().over("a", "ratio"))
    e = e.filter(pl.col("ratio").is_null() | pl.col("b").is_not_null())
    return e.unique(["a", "ratio", "cash"], keep="first", maintain_order=True)


@lru_cache(maxsize=1)
def ended() -> pl.DataFrame:
    """Days on which a company reported the end of a material agreement."""
    return pl.scan_parquet(X.SEC / "events.parquet").filter(
        (pl.col("event_type") == "8k_1.02") & (pl.col("known") < X.END)).select("security_id", "known").collect()  # fmt: skip


def live(D):
    """Deals with stock of a buyer on the grid: target, buyer, ratio, cash, first and last session (at most 300 later, or a
    termination)."""
    pos = {s: i for i, s in enumerate(D.ids)}
    out = []
    for r in (
        deals()
        .filter(pl.col("ratio").is_not_null() & pl.col("b").is_not_null())
        .iter_rows(named=True)
    ):
        if r["a"] not in pos or r["b"] not in pos or r["a"] == r["b"]:
            continue
        s = np.datetime64(r["session"])
        a = int(np.searchsorted(D.dates, s, side="right"))
        z = int(np.searchsorted(D.dates, s + np.timedelta64(430, "D")))
        q = ended().filter(
            pl.col("security_id").is_in([r["a"], r["b"]]) & (pl.col("known") > r["session"])
        )
        if q.height:
            z = min(z, int(np.searchsorted(D.dates, np.datetime64(q["known"].min()))))
        if a < z:
            out.append((pos[r["a"]], pos[r["b"]], r["ratio"], r["cash"] or 0.0, a, z))
    return out


def lag(D, z=3.0, dev=2.5, led=True, side=-1):
    """The target's price over the terms' value against its mean over the previous 5 sessions, beyond ``dev``
    of its deviations, after a 15-minute move of the buyer beyond ``z`` (``led``), no news on
    either in the last hour: the target back, the buyer against it."""
    parts = []
    for a, b, q, cash, d0, d1 in live(D):
        with np.errstate(invalid="ignore", divide="ignore"):
            v = D.px[:, :, a].astype(float) / (q * D.px[:, :, b].astype(float) + cash) - 1
        for d in range(max(d0, 5), d1):
            h = v[d - 5 : d]
            h = h[np.isfinite(h)]
            if h.size < 200 or D.early[d] or not D.pre["member"][d, [a, b]].all():
                continue
            m, sd = h.mean(), max(h.std(), 3e-4)
            if not -0.25 < m < 0.10:  # not this deal's terms
                continue
            free = 0
            for k in np.flatnonzero(np.abs(np.nan_to_num(v[d] - m)) >= dev * sd):
                t = 5 * (k + 1)
                if t < 30 or t > 325 or t < free:
                    continue
                if led:
                    r = D.px[d, k, b] / D.px[d, k - 3, b] - 1
                    if not abs(r) >= z * np.sqrt(3 * D.rv[d, k // 6, b]):
                        continue
                if D.news_count([d, d], [a, b], t - 60, t).sum():
                    continue
                g = side * np.sign(v[d, k] - m)
                w = q * D.px[d, k, b] / D.px[d, k, a]
                parts += [(d, a, t, g, 1.0), (d, b, t, -g, w)]
                free = t + 60
    if not parts:
        return X.none(D)
    d, j, t, g, w = np.array(parts, float).T
    return D.frame(d.astype(int), j.astype(int), t.astype(int), g, weight=w)


def settle(D, lo=0.02, hi=0.08, stock=False, wait=30):
    """Half an hour after the first regular trading that follows the terms: the target where they are worth
    ``lo`` to ``hi`` more than its price. All-cash deals; ``stock``: with stock, the buyer against it."""
    pos = {s: i for i, s in enumerate(D.ids)}
    parts = []
    for r in deals().iter_rows(named=True):
        cash, q = r["cash"] or 0.0, r["ratio"]
        if r["a"] not in pos or (q is None) == stock or (stock and r["b"] not in pos) or (not stock and not (cash and r["kind"] == "cash")):  # fmt: skip
            continue
        d = int(np.searchsorted(D.dates, np.datetime64(r["session"])))
        if d >= D.D or D.dates[d] != np.datetime64(r["session"]):
            continue
        t = wait if r["t"] <= 0 else int(-(-(r["t"] + wait) // 5) * 5)
        if t > 330:
            d, t = d + 1, wait
        if d >= D.D:
            continue
        a = pos[r["a"]]
        p, w = float(D.px[d, t // 5 - 1, a]), 0.0
        if stock:
            b = pos[r["b"]]
            w = q * float(D.px[d, t // 5 - 1, b]) / p
        s = cash / p + w - 1
        if lo <= s <= hi:
            parts.append((d, a, t, 1, 1.0))
            if stock:
                parts.append((d, b, t, -1, w))
    if not parts:
        return X.none(D)
    d, j, t, g, w = np.array(parts, float).T
    return D.frame(d.astype(int), j.astype(int), t.astype(int), g, weight=w)


def C(n, **kw):
    return Spec(exit="close", days=n, **kw)


N = {"hedge": None}
VARIANTS = [
    Variant("LL47", "main: the buyer moved, the target follows, 60 minutes", lag, hold(60, **N), "each leg counts as a trade"),
    Variant("LL47", "30 minutes", lag, hold(30, **N)),
    Variant("LL47", "to the close", lag, Spec(**N)),
    Variant("LL47", "any deviation, 60 minutes", partial(lag, led=False), hold(60, **N)),
    Variant("EV105", "main: cash deals, 2-8% under the price, 5 sessions", settle, C(5, **N)),
    Variant("EV105", "10 sessions", settle, C(10, **N)),
    Variant("EV105", "3-6% under", partial(settle, lo=0.03, hi=0.06), C(5, **N)),
    Variant("EV105", "0-2% under (control)", partial(settle, lo=0.0, hi=0.02), C(5, **N)),
    Variant("EV105", "trading over the price", partial(settle, lo=-0.10, hi=-0.001), C(5, **N)),
    Variant("EV105", "stock deals, 2-8%, against the buyer", partial(settle, stock=True), C(5, **N)),
]  # fmt: skip
