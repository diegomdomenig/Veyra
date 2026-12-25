"""Insider (Form 4) event tables for the EV insider alphas (``dx/ev_insider.py``).

Source: ``data/clean/sec/insider_trades.parquet`` (``veyra.sec.insider``). Only original
Form 4s (amendments re-report whole forms) and non-derivative lines are used. ``known`` is the
first session a 15:30 ET decision can use the filing (accepted before 15:30 ET: that day;
later: the next day; never before the filing date), so every signal here starts only after
the Form 4 is public. Issuers map to securities through the CIK history
(``insider.with_security``).
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np
import polars as pl

from veyra.research.alphas.dx import _ev_common as E
from veyra.research.panel import LOOKBACK_SESSIONS

# IN4 / IN5 history: an owner's past trades count while at most HIST sessions old, so that with
# the longest sum of event weights on top (w = 42 sessions) every score reads data within the
# 1,008-session (4-year) cap of decision 12
MAX_BOX = 42
HIST = LOOKBACK_SESSIONS - MAX_BOX

CXO = r"(?i)\b(CEO|CFO|chief\s+executive|chief\s+financial|principal\s+executive|principal\s+financial)"


def _path():
    from veyra.sec import insider as INS

    return INS.TRADES_PATH


@lru_cache(maxsize=4)
def lines(codes: tuple[str, ...], since_year: int = 2005) -> pl.DataFrame:
    """Original Form 4 non-derivative lines with the given transaction codes, one row per
    line, with ``value`` = shares x price."""
    return (
        pl.scan_parquet(_path())
        .filter(
            pl.col("code").is_in(list(codes)),
            ~pl.col("derivative"),
            pl.col("form") == "4",
            ~pl.col("amendment"),
            pl.col("known").dt.year() >= since_year,
        )  # fmt: skip
        .select(
            "accn",
            "issuer_cik",
            "owner_cik",
            "accepted",
            "known",
            "filed",
            "trans_date",
            "code",
            "shares",
            "price",
            "plan_fn",
            "is_director",
            "is_officer",
            "is_ten_pct",
            "officer_title",
            "ownership",
            "shares_after",
        )  # fmt: skip
        .with_columns((pl.col("shares") * pl.col("price")).fill_null(0.0).alias("value"))
        .collect()
    )


def buys(min_value: float = 250_000, min_cxo: float = 100_000) -> pl.DataFrame:
    """IN1 events: open-market purchases (code P) summed per (filing, owner); kept when worth
    >= ``min_value`` (>= ``min_cxo`` for a CEO or CFO), not flagged as a 10b5-1 plan, and not
    by a pure 10% holder (neither officer nor director). One row per (security, known)."""
    t = lines(("P",))
    g = t.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("known").first(), pl.col("value").sum(), pl.col("plan_fn").any(),
        pl.col("is_director").first(), pl.col("is_officer").first(),
        pl.col("is_ten_pct").first(), pl.col("officer_title").first(),
    )  # fmt: skip
    cxo = pl.col("officer_title").fill_null("").str.contains(CXO)
    keep = (
        ~pl.col("plan_fn")
        & ((pl.col("value") >= min_value) | (cxo & (pl.col("value") >= min_cxo)))
        & ~(pl.col("is_ten_pct") & ~pl.col("is_director") & ~pl.col("is_officer"))
    )
    g = g.filter(keep)
    g = E.with_security(g, "issuer_cik")
    return g.group_by("security_id", "known").agg(pl.col("value").sum(), pl.len().alias("n"))


def event_panel(p, ev: pl.DataFrame, col: str | None = None) -> np.ndarray:
    """(T, N) sum of ``col`` (or a count) of events at their ``known`` session."""
    r = E.rows(p, ev["known"].to_numpy())
    c = E.cols(p, ev["security_id"].to_list())
    v = 1.0 if col is None else ev[col].to_numpy().astype(np.float64)
    return E.scatter(p, r, c, v)


# --------------------------------------------------------------------------- IN3 silence


def _sessions(p) -> np.ndarray:
    return p.dates.astype("datetime64[D]")


def silence_events(
    p, check_session: int = 5, years: int = 3, active_days: int = 270
) -> pl.DataFrame:
    """IN3 events. A *routine seller* (buyer) of an issuer for calendar month M of year Y is
    an owner whose open-market sales (purchases) had a transaction date in month M in each of
    the ``years`` previous years, each on a form known by D. The check date D is the ``check_session``-th session of month
    M+1; the owner is *silent* when no such trade with a transaction date in month M of Y is
    known by D, and still active (some Form 4 line for the issuer known in the
    ``active_days`` days before D). Event weight at D: (silent routine sellers - silent routine
    buyers) / routine insiders due that month. Rows: (issuer_cik, known = D, w)."""
    t = lines(("S", "P"))
    t = t.with_columns(
        pl.col("trans_date").dt.year().alias("y"), pl.col("trans_date").dt.month().alias("m")
    )
    # owner-issuer-code-month-year presence, with the first date it was known
    om = t.group_by("issuer_cik", "owner_cik", "code", "y", "m").agg(pl.col("known").min())
    # routine for (y, m): present in y-1..y-years
    who = ["issuer_cik", "owner_cik", "code", "m"]
    cand = om.select(*who, (pl.col("y") + 1).alias("Y"), pl.col("known").alias("k_routine"))
    for k in range(2, years + 1):
        prev = om.select(*who, (pl.col("y") + k).alias("Y"), pl.col("known").alias("k_prev"))
        cand = cand.join(prev, on=[*who, "Y"], how="inner").select(
            *who, "Y", pl.max_horizontal("k_routine", "k_prev").alias("k_routine")
        )
    cand = cand.rename({"Y": "y"})
    # check date: the check_session-th session of the month after M
    ses = _sessions(p)
    sdf = pl.DataFrame({"d": ses}).with_columns(
        pl.col("d").dt.year().alias("yy"), pl.col("d").dt.month().alias("mm")
    )
    first = (sdf.with_columns(pl.int_range(pl.len()).over("yy", "mm").alias("k"))
             .filter(pl.col("k") == check_session - 1).select("yy", "mm", "d"))  # fmt: skip
    cand = cand.with_columns(
        pl.when(pl.col("m") == 12).then(pl.col("y") + 1).otherwise(pl.col("y")).alias("yy"),
        pl.when(pl.col("m") == 12).then(1).otherwise(pl.col("m") + 1).alias("mm"),
    ).join(first, on=["yy", "mm"], how="inner")
    cand = cand.filter(pl.col("k_routine") <= pl.col("d"))  # a form filed years late: not yet
    # did the trade happen (known by D)?
    cur = om.rename({"known": "k_cur"})
    cand = cand.join(cur, on=["issuer_cik", "owner_cik", "code", "y", "m"], how="left")
    cand = cand.with_columns(
        (pl.col("k_cur").is_null() | (pl.col("k_cur") > pl.col("d"))).alias("silent")
    )
    # still active: any Form 4 line for the issuer known in (D - active_days, D]
    act = (
        pl.scan_parquet(_path())
        .filter(pl.col("form") == "4", ~pl.col("amendment"))
        .select("issuer_cik", "owner_cik", "known")
        .unique()
        .collect()
        .sort("known")
    )
    chk = cand.select("issuer_cik", "owner_cik", "d").unique().sort("d")
    last = chk.join_asof(
        act.rename({"known": "last_known"}), left_on="d", right_on="last_known",
        by=["issuer_cik", "owner_cik"], strategy="backward",
    )  # fmt: skip
    # the latest line known by D must not be the routine trade itself only: use any line
    last = last.with_columns(
        ((pl.col("d") - pl.col("last_known")).dt.total_days() < active_days).alias("active")
    )
    cand = cand.join(last.select("issuer_cik", "owner_cik", "d", "active"),
                     on=["issuer_cik", "owner_cik", "d"], how="left")  # fmt: skip
    cand = cand.filter(pl.col("active").fill_null(False))
    sgn = pl.when(pl.col("code") == "S").then(1.0).otherwise(-1.0)
    ev = cand.group_by("issuer_cik", "d").agg(
        (sgn * pl.col("silent").cast(pl.Float64)).sum().alias("num"), pl.len().alias("n_routine")
    )
    ev = ev.with_columns((pl.col("num") / pl.col("n_routine")).alias("w"))
    return ev.filter(pl.col("w") != 0).rename({"d": "known"}).select("issuer_cik", "known", "w")


# --------------------------------------------------------------------------- IN5 trait


def trait_trades() -> pl.DataFrame:
    """Open-market purchases and sales (P, S) not flagged as plan trades, summed per (filing,
    owner): sign (+1 buy, -1 sell), value, transaction date, known."""
    t = lines(("P", "S")).filter(~pl.col("plan_fn"))
    sgn = pl.when(pl.col("code") == "P").then(1.0).otherwise(-1.0)
    t = t.with_columns((sgn * pl.col("value")).alias("sv"))
    g = t.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("known").first(), pl.col("trans_date").max(), pl.col("sv").sum()
    )
    g = g.filter(pl.col("sv") != 0).with_columns(pl.col("sv").sign().alias("sign"))
    return E.with_security(g, "issuer_cik")


def trait_panel(
    p, ea: np.ndarray, ar: np.ndarray, pre: int = 21, shrink: float = 3.0,
    max_lookback: int = HIST,
) -> np.ndarray:  # fmt: skip
    """IN5 event weights (T, N): at each trade's known session, sign x the owner's trait score
    known by the previous session. Trait score of an owner = sum over their past trades made
    in the ``pre`` sessions before an earnings announcement (``ea`` (T, N) 1/0 at the
    announcement's known session a) of sign x abnormal log return over sessions a and a+1,
    divided by (count + ``shrink``). A past trade's outcome counts from session
    max(a + 1, its known session) + 1, and only while its transaction date is at most
    ``max_lookback`` sessions (``HIST``, 966: the 4-year cap of decision 12 less the longest
    sum on top) before the scored session. Trades dated before the panel's first session
    (their announcement would be read from row 0) or after their own filing's known date
    (bad dates, such as year 14) are dropped."""
    tr = trait_trades()
    tdd = tr["trans_date"].to_numpy().astype("datetime64[D]")
    kd = tr["known"].to_numpy().astype("datetime64[D]")
    first = p.dates[0].astype("datetime64[D]")
    sane = (tdd >= first) & (tdd <= kd)  # NaT compares False: dropped too
    kr = E.rows(p, kd)
    td = E.rows(p, tdd)
    cc = E.cols(p, tr["security_id"].to_list())
    sign = tr["sign"].to_numpy()
    owner = tr["owner_cik"].to_list()
    ok = sane & (cc >= 0) & (kr < p.T) & (td < p.T)
    kr, td, cc, sign = kr[ok], td[ok], cc[ok], sign[ok]
    owner = [o for o, k in zip(owner, ok, strict=True) if k]
    T = p.T
    e = np.nan_to_num(ea) > 0
    # next announcement row strictly after the trade date row, per column
    nxt = np.full((T + 1, p.N), T, dtype=np.int64)
    for t in range(T - 1, -1, -1):
        nxt[t] = np.where(e[t], t, nxt[t + 1])
    a = nxt[np.minimum(td + 1, T), cc]
    has = (a < T - 1) & (a - td <= pre)
    ar2 = np.where(has, np.nan_to_num(ar[np.minimum(a, T - 1), cc])
                   + np.nan_to_num(ar[np.minimum(a + 1, T - 1), cc]), 0.0)  # fmt: skip
    out_t = np.maximum(a + 1, kr) + 1  # session from which the outcome is usable
    # ... until the trade date falls more than max_lookback sessions behind
    gone = td + max_lookback + 1
    df = pl.DataFrame({"owner": owner, "kr": kr, "col": cc, "sign": sign, "has": has,
                       "o": sign * ar2, "ot": out_t, "gone": gone})  # fmt: skip
    live = df.filter(pl.col("has") & (pl.col("ot") < pl.col("gone")))
    add = live.select("owner", pl.col("ot").alias("t"), "o", pl.lit(1).alias("n"))
    drop = live.select("owner", pl.col("gone").alias("t"), -pl.col("o"), pl.lit(-1).alias("n"))
    outs = (pl.concat([add, drop]).group_by("owner", "t").agg(pl.col("o").sum(), pl.col("n").sum())
            .sort("owner", "t")
            .with_columns(pl.col("o").cum_sum().over("owner").alias("so"),
                          pl.col("n").cum_sum().over("owner").alias("sn"))
            .sort("t"))  # fmt: skip
    q = df.select("owner", "kr", "col", "sign").with_columns(pl.col("kr").alias("t")).sort("t")
    j = q.join_asof(outs.select("owner", "t", "so", "sn"), on="t", by="owner",
                    strategy="backward")  # fmt: skip
    sn = j["sn"].fill_null(0).to_numpy()
    so = np.where(sn > 0, j["so"].fill_null(0.0).to_numpy(), 0.0)  # no float residue once empty
    score = so / (sn + shrink)
    w = j["sign"].to_numpy() * score
    return E.scatter(p, j["kr"].to_numpy(), j["col"].to_numpy(), w)


# --------------------------------------------------------------------------- IN2 / IN10


def opportunistic_trades(years: int = 3) -> pl.DataFrame:
    """IN2 (Cohen, Malloy & Pomorski): open-market P/S trades summed per (filing, owner),
    signed value ``sv``, with the owner's class for the calendar year Y of the trade, from
    their trades in Y-1 .. Y-``years``: ``routine`` (traded in one same calendar month in
    each of those years), ``opportunistic`` (traded in each of those years, never in one
    common month), else unclassified (dropped). The class counts the past trades whose forms
    were public by the filing's own ``known``: a form filed years late changes no class before
    it. Rows: issuer_cik, owner_cik, known,
    trans_date, sv, indirect (any line held indirectly), security_id."""
    t = lines(("P", "S"))
    sgn = pl.when(pl.col("code") == "P").then(1.0).otherwise(-1.0)
    t = t.with_columns((sgn * pl.col("value")).alias("sv"),
                       pl.col("trans_date").dt.year().alias("y"),
                       pl.col("trans_date").dt.month().alias("m"))  # fmt: skip
    om = t.group_by("owner_cik", "y", "m").agg(pl.col("known").min())
    oy = om.group_by("owner_cik", "y").agg(pl.col("known").min())

    def each_year(d: pl.DataFrame, keys: list[str], name: str) -> pl.DataFrame:
        """Keys present in each of Y-1..Y-years; ``name``: when the last of them was public."""
        out = d.select(*keys, (pl.col("y") + 1).alias("Y"), pl.col("known").alias(name))
        for k in range(2, years + 1):
            more = d.select(*keys, (pl.col("y") + k).alias("Y"), pl.col("known").alias("_k"))
            out = out.join(more, on=[*keys, "Y"], how="inner").select(
                *keys, "Y", pl.max_horizontal(name, "_k").alias(name)
            )
        return out

    active = each_year(oy, ["owner_cik"], "k_active")
    routine = each_year(om, ["owner_cik", "m"], "k_routine")
    routine = routine.group_by("owner_cik", "Y").agg(pl.col("k_routine").min())
    cls = active.join(routine, on=["owner_cik", "Y"], how="left")
    g = t.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("known").first(),
        pl.col("trans_date").max(),
        pl.col("sv").sum(),
        pl.col("plan_fn").any(),
        (pl.col("ownership") == "I").any().alias("indirect"),
    )
    g = g.with_columns(pl.col("trans_date").dt.year().alias("Y")).join(
        cls, on=["owner_cik", "Y"], how="inner"
    )
    is_routine = (pl.col("k_routine") <= pl.col("known")).fill_null(False)
    g = g.filter((pl.col("k_active") <= pl.col("known")) & ~is_routine)
    return E.with_security(g.drop("k_active", "k_routine"), "issuer_cik")


def indirect_trades() -> pl.DataFrame:
    """IN10: open-market P/S lines held indirectly (``ownership == "I"``), not plan-flagged,
    signed value summed per (filing, owner)."""
    t = lines(("P", "S")).filter((pl.col("ownership") == "I") & ~pl.col("plan_fn"))
    sgn = pl.when(pl.col("code") == "P").then(1.0).otherwise(-1.0)
    g = (
        t.with_columns((sgn * pl.col("value")).alias("sv"))
        .group_by("accn", "issuer_cik", "owner_cik")
        .agg(pl.col("known").first(), pl.col("sv").sum())
    )
    return E.with_security(g, "issuer_cik")


# --------------------------------------------------------------------------- IN8


def exercise_hold_events(window_days: int = 30, min_life_days: int = 365) -> pl.DataFrame:
    """IN8: option exercises (code M) of options with more than ``min_life_days`` to expiry,
    and the shares the owner still holds ``window_days`` later (exercised shares minus the
    same owner's S and F dispositions of the issuer's stock in the window, those public by
    then). Known at the later
    of the exercise filing's ``known`` and trans_date + ``window_days`` + 3 (a sale on the
    last day is public within two business days). Rows: issuer_cik, known, held_value,
    security_id."""
    src = pl.scan_parquet(_path()).filter(pl.col("form") == "4", ~pl.col("amendment"),
                                          pl.col("known").dt.year() >= 2005)  # fmt: skip
    der = (src.filter(pl.col("derivative") & (pl.col("code") == "M"))
           .select("accn", "owner_cik", "issuer_cik", "trans_date", "expiration_date")
           .collect())  # fmt: skip
    der = der.with_columns(
        (pl.col("expiration_date") - pl.col("trans_date")).dt.total_days().alias("life")
    )
    der = der.group_by("accn", "owner_cik").agg(pl.col("life").min())
    ex = (src.filter(~pl.col("derivative") & (pl.col("code") == "M")
                     & (pl.col("acq_disp") == "A"))
          .select("accn", "owner_cik", "issuer_cik", "trans_date", "known", "shares", "price")
          .collect())  # fmt: skip
    ex = ex.group_by("accn", "owner_cik", "issuer_cik").agg(
        pl.col("trans_date").min(),
        pl.col("known").first(),
        pl.col("shares").sum(),
        pl.col("price").mean(),
    )
    ex = ex.join(der, on=["accn", "owner_cik"], how="inner").filter(pl.col("life") > min_life_days)
    out = (src.filter(~pl.col("derivative") & pl.col("code").is_in(["S", "F"]))
           .select("owner_cik", "issuer_cik", pl.col("trans_date").alias("od"),
                   pl.col("shares").alias("os"), pl.col("known").alias("ok"))
           .collect())  # fmt: skip
    # dispositions in the window, summed per exercise (an exercise without any keeps 0: an
    # owner's sales outside the window must not drop the exercise)
    key = ["accn", "owner_cik", "issuer_cik"]
    due = pl.max_horizontal(pl.col("known"),
                            pl.col("trans_date") + pl.duration(days=window_days + 3))  # fmt: skip
    sold = (ex.select(*key, "trans_date", due.alias("k2")).join(out, on=["owner_cik", "issuer_cik"])
            .filter((pl.col("od") >= pl.col("trans_date")) & (pl.col("ok") <= pl.col("k2"))
                    & (pl.col("od") <= pl.col("trans_date") + pl.duration(days=window_days)))
            .group_by(key).agg(pl.col("os").sum()))  # fmt: skip
    g = ex.join(sold, on=key, how="left").with_columns(pl.col("os").fill_null(0.0))
    g = g.with_columns(
        ((pl.col("shares") - pl.col("os")).clip(0) * pl.col("price").fill_null(0.0))
        .alias("held_value"),
        due.alias("k2"),
    )  # fmt: skip
    g = g.filter(pl.col("held_value") > 0).drop("known").rename({"k2": "known"})
    return E.with_security(g.select("issuer_cik", "known", "held_value"), "issuer_cik")


# --------------------------------------------------------------------------- IN6 / IN9 / IN4


def sell_cluster_events(min_frac: float = 0.2) -> pl.DataFrame:
    """IN6: non-plan open-market sales (S) by officers or directors from direct holdings that
    dispose of at least ``min_frac`` of the holding (shares / (shares + shares after)), one row
    per (security, known, owner)."""
    t = lines(("S",)).filter(~pl.col("plan_fn") & (pl.col("ownership") == "D")
                             & (pl.col("is_officer") | pl.col("is_director")))  # fmt: skip
    g = t.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("known").first(), pl.col("shares").sum(), pl.col("shares_after").min()
    )
    g = g.with_columns((pl.col("shares") / (pl.col("shares") + pl.col("shares_after").fill_null(0)))
                       .alias("frac"))  # fmt: skip
    g = g.filter(pl.col("frac") >= min_frac)
    g = E.with_security(g, "issuer_cik")
    return g.unique(["security_id", "known", "owner_cik"])


def gift_events(p, min_value: float = 1e6, min_frac: float = 0.05) -> pl.DataFrame:
    """IN9: stock gifts (code G, disposed, non-derivative, Form 4 originals) by officers or
    directors worth at least ``min_value`` at the close before the filing's known session and
    at least ``min_frac`` of the holding. Rows: security_id, known."""
    t = (pl.scan_parquet(_path())
         .filter((pl.col("code") == "G") & ~pl.col("derivative") & (pl.col("form") == "4")
                 & ~pl.col("amendment") & (pl.col("acq_disp") == "D")
                 & (pl.col("is_officer") | pl.col("is_director")))
         .select("accn", "issuer_cik", "owner_cik", "known", "shares", "shares_after")
         .collect())  # fmt: skip
    g = t.group_by("accn", "issuer_cik", "owner_cik").agg(
        pl.col("known").first(), pl.col("shares").sum(), pl.col("shares_after").min()
    )
    g = g.with_columns((pl.col("shares") / (pl.col("shares") + pl.col("shares_after").fill_null(0)))
                       .alias("frac")).filter(pl.col("frac") >= min_frac)  # fmt: skip
    g = E.with_security(g, "issuer_cik")
    r = E.rows(p, g["known"].to_numpy())
    c = E.cols(p, g["security_id"].to_list())
    ok = (r >= 1) & (r < p.T) & (c >= 0)
    g, r, c = g.filter(pl.Series(ok)), r[ok], c[ok]
    val = g["shares"].to_numpy() * p.close.astype(np.float64)[r - 1, c]
    return g.filter(pl.Series(val >= min_value)).select("security_id", "known")


def horizon_panel(p, min_prev: int = 3, max_lookback: int = HIST) -> np.ndarray:
    """IN4: (T, N) at each non-plan open-market trade's known session: sign x (1 - the owner's
    horizon), horizon = |sum of signed past trade values| / sum of |past trade values| over the
    owner's earlier filings for the issuer known at most ``max_lookback`` sessions before
    (``HIST``, 966: the 4-year cap of decision 12 less the longest sum on top; at least
    ``min_prev`` of them). Filings known before the panel's first session are not used (the
    panel starts 4 years before the first evaluated session)."""
    t = lines(("P", "S")).filter(~pl.col("plan_fn"))
    sgn = pl.when(pl.col("code") == "P").then(1.0).otherwise(-1.0)
    g = (
        t.with_columns((sgn * pl.col("value")).alias("sv"))
        .group_by("accn", "issuer_cik", "owner_cik")
        .agg(pl.col("known").first(), pl.col("sv").sum())
    )
    g = g.filter(
        (pl.col("sv") != 0) & (pl.col("known") >= p.dates[0].astype("datetime64[D]").item())
    )
    g = g.sort("issuer_cik", "owner_cik", "known", "accn")
    g = g.with_columns(pl.Series("kr", E.rows(p, g["known"].to_numpy())))
    grp = ["issuer_cik", "owner_cik"]
    # running totals including the filing itself
    g = g.with_columns(
        pl.col("sv").cum_sum().over(grp).alias("csi"),
        pl.col("sv").abs().cum_sum().over(grp).alias("cai"),
        (pl.int_range(pl.len()).over(grp) + 1).alias("ni"),
    )  # fmt: skip
    # ... at the last filing known more than max_lookback sessions before each one
    old = g.select(*grp, pl.col("kr").alias("kr_old"), "csi", "cai", "ni").rename(
        {"csi": "csi_old", "cai": "cai_old", "ni": "ni_old"}
    )
    old = old.unique([*grp, "kr_old"], keep="last", maintain_order=True).sort("kr_old")
    g = g.with_columns((pl.col("kr") - max_lookback - 1).alias("lim")).sort("lim")
    g = g.join_asof(old, left_on="lim", right_on="kr_old", by=grp, strategy="backward")
    g = g.with_columns(
        (pl.col("csi") - pl.col("sv") - pl.col("csi_old").fill_null(0.0)).alias("cs"),
        (pl.col("cai") - pl.col("sv").abs() - pl.col("cai_old").fill_null(0.0)).alias("ca"),
        (pl.col("ni") - 1 - pl.col("ni_old").fill_null(0)).alias("n"),
    )  # fmt: skip
    g = g.filter((pl.col("n") >= min_prev) & (pl.col("ca") > 0)).with_columns(
        (pl.col("sv").sign() * (1 - pl.col("cs").abs() / pl.col("ca"))).alias("w")
    )
    g = E.with_security(g.drop_nulls("w"), "issuer_cik")
    return event_panel(p, g, "w")


# --------------------------------------------------------------------------- IN11 / IN12


def hedge_events() -> pl.DataFrame:
    """IN11: Form 4 originals with a line flagged as an equity swap or similar hedge
    (``equity_swap``), one row per (security, known, owner)."""
    t = (pl.scan_parquet(_path())
         .filter(pl.col("equity_swap") & (pl.col("form") == "4") & ~pl.col("amendment"))
         .select("issuer_cik", "owner_cik", "known").unique().collect())  # fmt: skip
    return E.with_security(t, "issuer_cik").unique(["security_id", "known", "owner_cik"])


def new_chief_buys(window_days: int = 183) -> pl.DataFrame:
    """IN12: the first open-market purchase (P) by a CEO/CFO-titled officer within
    ``window_days`` of their Form 3 (initial statement, i.e. a new insider). Rows:
    security_id, known (the purchase filing's)."""
    from veyra.sec import insider as INS

    h = (pl.scan_parquet(INS.TRADES_PATH.with_name("insider_holdings.parquet"))
         .filter((pl.col("form") == "3") & pl.col("is_officer")
                 & pl.col("officer_title").fill_null("").str.contains(CXO))
         .group_by("issuer_cik", "owner_cik").agg(pl.col("filed").min().alias("f3"))
         .collect())  # fmt: skip
    b = (
        lines(("P",))
        .group_by("accn", "issuer_cik", "owner_cik")
        .agg(pl.col("known").first(), pl.col("trans_date").min())
    )
    j = b.join(h, on=["issuer_cik", "owner_cik"], how="inner").filter(
        (pl.col("trans_date") >= pl.col("f3"))
        & (pl.col("trans_date") <= pl.col("f3") + pl.duration(days=window_days))
    )
    j = j.sort("known").unique(["issuer_cik", "owner_cik"], keep="first")
    return E.with_security(j.select("issuer_cik", "known"), "issuer_cik")
