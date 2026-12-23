"""What the filings family of round 6 (F429 to F433) reads besides ``Data``: insider purchases with the price paid,
owners at work or silent, and pinned deal targets.

``build()`` writes ``r6/tables/filings6_*.parquet`` for 2011 to 2023. Importing this module adds them to every
``Data`` loaded afterwards (``RD.MORE``), so that the look-ahead test cuts and scrambles them like the rest:

- events of kind ``buy6``: a Form 4 with open-market purchases (code P, Table I) of $50,000 or more by an officer or
  director. Left out: amendments and Form 5, 10b5-1 plans, swaps, forms more than five business days after the last
  trade, purchases priced over 2% outside the range of the days they name (offerings and private deals), and a
  second form for the same shares. ``value``: dollars, ``day``: the last trade date, ``paid``: the average price.
  ``t``: one minute after acceptance, as every event;
- ``pre["rest6"]``: the price the insider of the latest ``buy6`` paid, in the session's shares, on the five
  sessions from the filing on; ``pre["rest6_t"]``: the minute from which it is known that session (-600: before);
  ``pre["rest6_n"]``: which filing (its row number, int: -1 none);
- ``pre["own6"]``: a ten-percent owner who is no officer is at work: +1 buying, -1 selling, known at 09:00: trades on
  at least 4 of the last 10 sessions, the last 1-2 sessions ago. ``pre["stale6"]``: the same owner, last trade
  5-10 sessions ago. ``pre["seen6"]``: such an owner traded in the last 40 sessions (+1 / -1 by his last side);
- ``pre["act6"]`` / ``pre["sil6"]``: insiders (all) at work / silent, +1 buyers, -1 sellers. At work: at least 4 sale days
  (4-100% of a normal day) among the last 8 sessions, the last at most two sessions old, first such morning in 5
  sessions. Silent: at work on day L, and no trade of any size on L+1 and L+2, seen on the first morning after the form for
  L+2 was due (two business days of the SEC's calendar). ``sil6`` is 1 or -1 with a duty to report, 2 or -2 without
  one; ``plan6``: the days carry a 10b5-1 mark; ``left6``: the part of the main seller's shares that is left;
  ``was6``: the side of an owner at work within the last 250 sessions;
- ``pre["pin6"]``: ten-day volatility of a pinned cash target (daily, NaN: none; 0 in the first sessions after a quiet
  deal morning); ``pre["age6"]``: sessions since a quiet deal morning; ``pre["deal6"]``: 1 where any merger paper was filed in the last 400 days or a deal morning seen.

Every state is computed from rows known by 09:00 of its session; that code is outside the look-ahead test and has
been read twice."""

import logging
from datetime import date, timedelta
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.research.intraday import bars as B
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_ref as R

from . import _calx as X
from . import _events as E

log = logging.getLogger(__name__)
C = pl.col
OUT = R.ROOT.parent / "r6" / "tables"
SEC = config.DATA_DIR / "clean" / "sec"
YEARS = range(2011, config.RESEARCH_END.year + 1)
LAST = config.RESEARCH_END
ONE = timedelta(days=1)


# ------------------------------------------------------------------------------------- builders


def _bars(years) -> pl.DataFrame:
    """Daily bars of every name that was ever a member."""
    ids = pl.concat(
        [pl.scan_parquet(R.days_path(y)).filter("member").select("security_id") for y in YEARS]
    )
    ids = ids.unique().collect()["security_id"].implode()
    fs = [str(config.DATA_DIR / "clean" / "bars" / str(y) / "*.parquet") for y in years]
    cols = [
        "security_id",
        "date",
        "low",
        "high",
        "open",
        "close",
        "ret",
        "split_factor",
        "dollar_volume",
    ]
    x = pl.concat([pl.scan_parquet(f).select(cols).filter(C("security_id").is_in(ids)) for f in fs])
    return x.collect().unique(["security_id", "date"]).sort("security_id", "date")


def _lines(codes=("P", "S")) -> pl.DataFrame:
    """Open-market lines of original Forms 4, joint filers once, for securities; ``m``: the first session whose
    morning (09:00) can use them."""
    from veyra.sec import insider as INS

    x = (
        pl.scan_parquet(INS.TRADES_PATH)
        .filter(C("code").is_in(list(codes)), ~C("derivative"), C("form") == "4", ~C("amendment"),
                C("accepted").is_not_null(), C("price") > 0, C("shares") > 0,
                ~C("equity_swap").fill_null(False), C("filed").is_between(date(2010, 12, 1), LAST),
                C("trans_date") <= C("filed"))
        .select("accn", "issuer_cik", "owner_cik", "accepted", "known", "filed", "trans_date", "code",
                "shares", "price", "shares_after", "ownership", "nature", "plan_fn", "is_director",
                "is_officer", "is_ten_pct", "line_sk")
        .collect()
    )  # fmt: skip
    k = ["issuer_cik", "trans_date", "code", "shares", "price", "shares_after"]
    role = [C(c).any().over([*k, "accn"]) for c in ("is_director", "is_officer", "is_ten_pct")]
    x = x.with_columns(*role).sort("accepted", "line_sk")
    # the same line on another owner's form; equal lines of one form are separate trades
    first = C("accn").first().over(k)
    x = x.filter(C("accn") == first)
    x = INS.with_security(x)
    x = RD._on_session(x.rename({"accepted": "ts"}))
    s = np.searchsorted(X.sessions(), x["session"].to_numpy().astype("datetime64[D]"))
    m = np.where(x["t"].to_numpy() <= -30, s, s + 1)
    return x.with_columns(m=pl.Series(m), usd=C("shares") * C("price"))


def _purchases(x: pl.DataFrame, bars: pl.DataFrame) -> pl.DataFrame:
    g = (
        x.filter(C("code") == "P").group_by("security_id", "accn", "owner_cik")
        .agg(C("usd").sum(), C("shares").sum(), C("trans_date").min().alias("d0"),
             C("trans_date").max().alias("d1"), C("filed").first(), C("session").first(), C("t").first(),
             C("plan_fn").fill_null(False).any(), C("is_director").any(), C("is_officer").any())
        .with_columns(paid=C("usd") / C("shares"))
    )  # fmt: skip
    n = {"forms": g.height}
    g = g.filter(C("is_director") | C("is_officer"), C("usd") >= 50e3)
    n["officers and directors over 50k"] = g.height
    g = g.filter(~C("plan_fn"))
    n["no plan"] = g.height
    lag = np.busday_count(g["d1"].to_numpy().astype("datetime64[D]"),
                          g["filed"].to_numpy().astype("datetime64[D]"))  # fmt: skip
    g = g.with_columns(lag=pl.Series(lag)).filter(C("lag") <= 5)
    n["in time"] = g.height
    # the days' range; a day not over when the form came is not looked at
    b = bars.select("security_id", "date", "low", "high")
    r = g.select("security_id", "accn", "owner_cik", "d0", "d1", "filed").join(b, on="security_id")
    r = r.filter(C("date").is_between(C("d0"), C("d1")) & (C("date") < C("filed")))
    r = r.group_by("security_id", "accn", "owner_cik").agg(C("low").min(), C("high").max())
    g = g.join(r, on=["security_id", "accn", "owner_cik"], how="left")
    g = g.filter((C("paid").is_between(C("low") * 0.98, C("high") * 1.02)).fill_null(True))
    n["at a market price"] = g.height
    g = g.sort("session", "t").unique(["security_id", "d1", "shares", "paid"], keep="first",
                                      maintain_order=True)  # fmt: skip
    n["once"] = g.height
    log.info("purchases %s", n)
    return g.select("security_id", "session", "t", "paid", "lag", value="usd", day="d1", ref="accn",
                    tag=pl.when("is_officer").then(pl.lit("officer")).otherwise(pl.lit("director")))  # fmt: skip


def _levels(b: pl.DataFrame, bars: pl.DataFrame, keep: int = 5) -> pl.DataFrame:
    """Per name and session the price paid by the latest filing of the last ``keep`` sessions."""
    s = X.sessions()
    cum = bars.with_columns(q=C("split_factor").fill_null(1.0).log().cum_sum().over("security_id"))
    cum = cum.select("security_id", "date", "q").sort("date")
    b = b.with_row_index("n").with_columns(
        s0=pl.Series(np.searchsorted(s, b["session"].to_numpy().astype("datetime64[D]")))
    )
    b = b.filter(C("t") < 390)
    b = b.sort("day").join_asof(cum.rename({"q": "qa"}), left_on="day", right_on="date",
                                by="security_id", strategy="backward", check_sortedness=False)  # fmt: skip
    rows = pl.concat([b.with_columns(k=pl.lit(k)) for k in range(keep)])
    rows = rows.with_columns(si=C("s0") + C("k")).filter(C("si") < len(s))
    rows = rows.with_columns(date=pl.Series(s[rows["si"].to_numpy()]).cast(pl.Date))
    rows = rows.join(cum, on=["security_id", "date"])  # a split is public before its first session
    rows = rows.with_columns(level=C("paid") * (C("qa") - C("q")).fill_null(0.0).exp(),
                             frm=pl.when(C("k") == 0).then(C("t").clip(-600, None)).otherwise(-600))  # fmt: skip
    # the latest filing known before the session, else the first that comes within it
    rows = rows.with_columns(within=C("frm") > -5)
    rows = rows.with_columns(o=pl.when("within").then(C("t")).otherwise(-10_000 * C("s0") - C("t")))
    rows = rows.sort("within", "o", "n")
    rows = rows.unique(["security_id", "date"], keep="first", maintain_order=True)
    return rows.select("security_id", "date", "level", "frm", C("n").cast(pl.Int32))


@lru_cache(maxsize=1)
def _federal() -> np.ndarray:
    """Federal holidays 2010 to 2024, as observed: EDGAR takes no filings, and they are no business days."""
    out = []
    for y in range(2010, config.RESEARCH_END.year + 2):
        for m, n in ((1, 3), (2, 3), (9, 1), (10, 2)):  # the n-th Monday
            out.append(np.busday_offset(f"{y}-{m:02d}", n - 1, roll="forward", weekmask="Mon"))
        out.append(np.busday_offset(f"{y}-06", -1, roll="forward", weekmask="Mon"))
        out.append(np.busday_offset(f"{y}-11", 3, roll="forward", weekmask="Thu"))
        fixed = ("01-01", "07-04", "11-11", "12-25", *(("06-19",) if y >= 2022 else ()))
        for md in fixed:
            d = date.fromisoformat(f"{y}-{md}")
            out.append(np.datetime64(d + timedelta(days={5: -1, 6: 1}.get(d.weekday(), 0)), "D"))
    return np.array(sorted(out), dtype="datetime64[D]")


def _due(day: np.datetime64) -> int:
    """The first session after the evening on which a form for a trade of ``day`` is due."""
    d = np.busday_offset(day, 2, roll="forward", holidays=_federal())
    return int(np.searchsorted(X.sessions(), d, side="right"))


def _states(x: pl.DataFrame, days: pl.DataFrame) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(insiders at work or silent, ten-percent owners at work or stale), one row per name, session."""
    s = X.sessions()
    x = x.with_columns(
        d=pl.Series(np.searchsorted(s, x["trans_date"].to_numpy().astype("datetime64[D]")))
    ).filter(C("trans_date").is_in(pl.Series(s).cast(pl.Date).implode()))
    ref = days.select("security_id", trans_date="date", adv="adv", out=C("mcap") / C("pc"), dv="dv")
    x = x.join(ref, on=["security_id", "trans_date"])
    ins, own = [], []
    for (sec, code), h in x.sort("d", "m").group_by(["security_id", "code"], maintain_order=True):
        sd = 1 if code == "P" else -1
        ins += _insiders(sec, sd, h)
        o = h.filter(C("is_ten_pct") & ~C("is_officer"))
        if o.height:
            own += _owners(sec, sd, o)
    sch = {"security_id": pl.String, "s": pl.Int64, "side": pl.Int8, "kind": pl.String,
           "duty": pl.Boolean, "plan": pl.Boolean, "left": pl.Float64}  # fmt: skip
    a = pl.DataFrame(ins, schema=sch, orient="row")
    b = pl.DataFrame(
        own, schema={k: sch[k] for k in ("security_id", "s", "side", "kind")}, orient="row"
    )
    return a, b


def _insiders(sec, sd, h) -> list:
    s = X.sessions()
    d, m, usd = (h[c].to_numpy() for c in ("d", "m", "usd"))
    adv, plan = h["adv"].to_numpy(), h["plan_fn"].fill_null(False).to_numpy()
    out = []

    def at_work(day: int, morning: int) -> np.ndarray | None:
        """The lines of the sale days in the 8 sessions to ``day`` known on that morning, if at least 4."""
        k = (m <= morning) & (d > day - 8) & (d <= day)
        if not k.any():
            return None
        u, inv = np.unique(d[k], return_inverse=True)
        part = np.bincount(inv, usd[k]) / adv[k][np.searchsorted(d[k], u)]
        good = u[(part >= 0.04) & (part < 1)]
        return (
            np.flatnonzero(k & np.isin(d, good)) if good.size >= 4 and good[-1] == u[-1] else None
        )

    last = -99
    for a in np.unique(m[m < len(s)]):  # mornings on which something new is known
        for q in (int(a), int(a) + 1):
            k = m <= q
            top = int(d[k].max())
            if q >= len(s) or q - top > 2 or q <= last:
                continue
            i = at_work(top, q)
            if i is not None:
                if q - last > 5:
                    out.append((sec, q, sd, "work", None, bool(plan[i].any()), None))
                last = q
    for day in np.unique(d):
        if day + 2 >= len(s):
            continue
        q = _due(s[day + 2])
        k = m <= q
        if (
            q >= len(s) or not k.any() or int(d[k].max()) != day
        ):  # a later trade of any size is known
            continue
        i = at_work(int(day), q)
        if i is None:
            continue
        g = h[i.tolist()]
        big = g.group_by("owner_cik").agg(C("usd").sum()).sort("usd", "owner_cik")["owner_cik"][-1]
        o = g.filter(C("owner_cik") == big).sort("d", "line_sk")
        rest = o.group_by("ownership", "nature").agg(C("shares_after").last())["shares_after"].sum()
        sold = o["shares"].sum()
        owes = rest >= 0.10 * (o["out"][-1] or np.inf)  # shares outstanding unknown: no duty shown
        duty = bool((o["is_director"] | o["is_officer"]).any()) or bool(owes)
        out.append((sec, q, sd, "silent", duty, bool(plan[i].any()), rest / (rest + sold)))
    return out


def _owners(sec, sd, h) -> list:
    n = len(X.sessions())
    g = h.group_by("d").agg(C("usd").sum(), C("m").max(), C("dv").first()).sort("d")
    g = g.filter(C("usd") < 0.5 * C("dv"))  # a block is not a man at work
    if not g.height:
        return []
    d, m, out = g["d"].to_numpy(), g["m"].to_numpy(), []
    dm, mm = h["d"].to_numpy(), h["m"].to_numpy()  # for the last trade any size counts
    for q in range(int(m.min()), min(int(m.max()) + 41, n)):
        know = mm <= q
        top = int(dm[know].max()) if know.any() else -99
        age = q - top
        if age > 40:
            continue
        out.append((sec, q, sd, "seen"))
        run = ((m <= q) & (d <= top) & (d > top - 10)).sum()
        if age <= 2 and ((m <= q) & (d >= q - 10)).sum() >= 4:
            out.append((sec, q, sd, "work"))
        elif 5 <= age <= 10 and run >= 4:
            out.append((sec, q, sd, "stale"))
    return out


def _pinned(bars: pl.DataFrame) -> pl.DataFrame:
    """Cash targets whose price stands still. By the tape: opened 10% up over $5, range of 10:00-10:30 under 0.6%; from
    the next session to the first daily range over 2.5% (that day is still in). By paper: merger proxy, 14D-9 or a
    third party's tender in the last 200 days. Volatility: the last ten returns to yesterday, since the deal."""
    rg = []
    for y in YEARS:
        b = B.load_year(y, fields=("high", "low"))
        with np.errstate(all="ignore"):
            r = np.nanmax(np.asarray(b.high[:, 6:12]), axis=1) / np.nanmin(
                np.asarray(b.low[:, 6:12]), axis=1
            )
        d, j = np.nonzero(np.isfinite(r))
        ids, dd = np.array(b.ids, dtype=object), np.asarray(b.dates).astype("datetime64[D]")
        rg.append(pl.DataFrame({"security_id": ids[j].astype(str), "date": dd[d], "rg": r[d, j] - 1})
                  .with_columns(C("date").cast(pl.Date)))  # fmt: skip
    x = bars.join(pl.concat(rg), on=["security_id", "date"], how="left").sort("security_id", "date")
    ev = pl.read_parquet(SEC / "events.parquet").filter(
        C("event_type").is_in(["merger_proxy", "tender_offer_response"])
        | ((C("event_type") == "tender_offer_third_party") & (C("role") == "subject")),
        C("accepted").is_not_null() & C("security_id").is_not_null(),
    )
    # ``known`` is by 15:30 of its day: usable from the next session on
    ev = ev.select("security_id", k=C("known") + ONE).unique().sort("k").with_columns(paper_d="k")
    mt = pl.read_parquet(SEC / "merger_terms.parquet").filter(C("filer_role") == "target")
    mt = mt.select("security_id", "consideration", mk=C("known") + ONE).drop_nulls().sort("mk")
    x = x.with_columns(
        gap=(1 + C("ret")) * C("open") / C("close") - 1, day_rg=C("high") / C("low") - 1
    )
    det = (C("gap") >= 0.10) & (C("open") > 5) & (C("rg") < 0.006)
    x = x.with_columns(det=det.fill_null(False))
    # only names that ever were a target; the others have no state
    some = pl.concat([x.filter("det").select("security_id"), ev.select("security_id")]).unique()
    x = x.join(some, on="security_id", how="semi").sort("security_id", "date")
    # state of each session from the sessions before it
    sec, dt, wide, ret = (x[c].to_numpy() for c in ("security_id", "det", "day_rg", "ret"))
    live, age, vol = (
        np.zeros(x.height, bool),
        np.zeros(x.height, np.int64),
        np.full(x.height, np.nan),
    )
    on, since, start = False, 10**6, 0
    for i in range(x.height):
        if i == 0 or sec[i] != sec[i - 1]:
            on, since, start = False, 10**6, i
        since += 1
        live[i], age[i] = on, since
        a = max(start, i - min(10, since - 1))
        r = ret[a:i]
        r = r[np.isfinite(r)]
        vol[i] = r.std(ddof=1) if r.size >= 5 else (0.0 if on else np.nan)
        if on and wide[i] > 0.025:
            on = False
        if dt[i]:
            on, since = True, 0
    x = x.with_columns(live=pl.Series(live), age=pl.Series(age), vol=pl.Series(vol)).sort("date")
    x = x.join_asof(ev, left_on="date", right_on="k", by="security_id", check_sortedness=False)
    x = x.join_asof(mt, left_on="date", right_on="mk", by="security_id", check_sortedness=False)
    since_paper = (C("date") - C("paper_d")).dt.total_days()
    stock = C("consideration").is_in(["stock", "mixed", "other"]) & (
        (C("date") - C("mk")).dt.total_days() <= 400
    )
    x = x.with_columns(paper=(since_paper <= 200).fill_null(False), stock=stock.fill_null(False),
                       deal=((since_paper <= 400).fill_null(False) | (C("age") <= 250)))  # fmt: skip
    pin = (C("live") | (C("paper") & (C("vol") < 0.005))) & ~C("stock")
    x = x.with_columns(pin=pin).filter(C("deal") | C("pin"))
    return x.select("security_id", "date", "live", "paper", "age", "deal",
                    vol=pl.when("pin").then("vol"))  # fmt: skip


def _write(x: pl.DataFrame, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    write_parquet_atomic(x, OUT / f"filings6_{name}.parquet")
    log.info("%s: %d rows", name, x.height)


def build() -> None:
    """All tables. The first two are quick; the states loop over names."""
    bars = _bars(range(2010, YEARS[-1] + 1))
    x = _lines()
    b = _purchases(x, bars)
    _write(b, "buys")
    _write(_levels(b, bars), "levels")
    days = pl.concat([pl.read_parquet(R.days_path(y), columns=["security_id", "date", "adv", "mcap", "pc"])
                      for y in YEARS])  # fmt: skip
    days = days.join(
        bars.select("security_id", "date", dv="dollar_volume"), on=["security_id", "date"]
    )
    a, o = _states(x, days)
    _write(a, "insiders")
    _write(o, "owners")
    _write(_pinned(bars), "pinned")


# -------------------------------------------------------------------------------- into ``Data``


@lru_cache(maxsize=8)
def table(name: str) -> pl.DataFrame:
    return pl.read_parquet(OUT / f"filings6_{name}.parquet")


def _grid(D, x: pl.DataFrame, value, empty, dtype) -> np.ndarray:
    """(D, N) from rows with ``security_id`` and ``date`` or session number ``s``."""
    pos = X.ids(D)
    j = np.array([pos.get(q, -1) for q in x["security_id"]], np.int64)
    if "s" in x.columns:
        d = x["s"].to_numpy() - int(X.where(D)[0])
    else:
        day = x["date"].to_numpy().astype("datetime64[D]")
        d = np.searchsorted(D.dates, day)
        d = np.where(D.dates[np.minimum(d, D.D - 1)] == day, d, -1)
    k = (j >= 0) & (d >= 0) & (d < D.D)
    out = np.full((D.D, D.N), empty, dtype)
    out[d[k], j[k]] = np.asarray(value)[k]
    return out


def _was(D, w: pl.DataFrame, span: int = 250) -> np.ndarray:
    """(D, N) the side of the last session on which an owner was at work, 1 to ``span`` sessions ago (0: none)."""
    pos, a = X.ids(D), int(X.where(D)[0])
    w = w.sort("s")
    last = np.full((D.D, D.N), -(10**6), np.int64)
    side = np.zeros((D.D, D.N), np.int32)
    j = np.array([pos.get(q, -1) for q in w["security_id"]], np.int64)
    for s, c, sd in zip(w["s"].to_numpy(), j, w["side"].to_numpy(), strict=True):
        if c >= 0 and s < a + D.D - 1:
            i = max(int(s) + 1 - a, 0)
            last[i:, c], side[i:, c] = s, sd
    return np.where(np.arange(D.D)[:, None] + a - last <= span, side, 0)


def _add(D) -> None:
    b = table("buys").filter(C("session").dt.year() == D.year)
    pos = X.ids(D)
    j = np.array([pos.get(q, -1) for q in b["security_id"]], np.int64)
    d = np.searchsorted(D.dates, b["session"].to_numpy().astype("datetime64[D]"))
    e = b.with_columns(d=pl.Series(d), j=pl.Series(j), kind=pl.lit("buy6"), flag=pl.lit(False),
                       side=pl.lit(1, pl.Int8)).filter(C("j") >= 0)  # fmt: skip
    e = e.drop("security_id", "session")
    e = e.with_columns([C(c).cast(t) for c, t in D.ev.schema.items() if c in e.columns])
    D.ev = pl.concat([D.ev, e], how="diagonal").sort("d", "t", "j", "kind", "ref")
    y = C("date").dt.year() == D.year
    v = table("levels").filter(y)
    D.pre["rest6"] = _grid(D, v, v["level"].to_numpy(), np.nan, np.float64)
    D.pre["rest6_t"] = _grid(D, v, v["frm"].to_numpy(), 10_000, np.int32)
    D.pre["rest6_n"] = _grid(D, v, v["n"].to_numpy(), -1, np.int32)
    o = table("owners")
    for name, kind in (("own6", "work"), ("stale6", "stale"), ("seen6", "seen")):
        k = o.filter(C("kind") == kind)
        two = k.group_by("security_id", "s").agg(C("side").sum())  # both sides at once: none
        D.pre[name] = _grid(D, two, two["side"].to_numpy(), 0, np.int32)
    D.pre["was6"] = _was(D, o.filter(C("kind") == "work"))
    a = table("insiders")
    k = a.filter(C("kind") == "work").group_by("security_id", "s").agg(C("side").sum())
    D.pre["act6"] = _grid(D, k, k["side"].to_numpy(), 0, np.int32)
    k = a.filter(C("kind") == "silent").unique(
        ["security_id", "s"], keep="none", maintain_order=True
    )
    D.pre["sil6"] = _grid(D, k, k["side"].to_numpy() * np.where(k["duty"], 1, 2), 0, np.int32)
    D.pre["plan6"] = _grid(D, k, k["plan"].to_numpy(), False, bool)
    D.pre["left6"] = _grid(D, k, k["left"].to_numpy(), np.nan, np.float64)
    p = table("pinned").filter(y)
    D.pre["pin6"] = _grid(
        D, p, p["vol"].cast(pl.Float64).fill_null(np.nan).to_numpy(), np.nan, np.float64
    )
    p = p.filter("live")
    D.pre["age6"] = _grid(
        D, p, p["age"].to_numpy(), -1, np.int32
    )  # sessions since the deal morning
    p = table("pinned").filter(y)
    D.pre["deal6"] = _grid(D, p, p["deal"].fill_null(False).to_numpy(), False, bool)


RD.MORE.append(_add)


# ---------------------------------------------------------------------------- shared by the rules


def moved(D, t: int) -> np.ndarray:
    """(D, N) residual return of the five sessions before and of today up to minute ``t``."""
    r5 = D.trailing("ret", 5, "sum", 5)
    spy = r5[:, [D.etf["SPY"]]]
    return r5 - np.nan_to_num(D.pre["beta"], nan=1.0) * spy + D.resid(D.ret(None, t), "spy")


def twins(D, d, j, t: int, ban: np.ndarray, k: int = 3):
    """For rows (d, j) the ``k`` members of about the same rank (a tenth of the list) with the nearest :func:`moved`
    up to ``t``, not banned: (d, column) of each."""
    x, rk = moved(D, t), D.pre["rank"]
    ok = D.top(2000) & ~ban & np.isfinite(x)
    out = []
    for a, b in zip(d, j, strict=True):
        if not np.isfinite(x[a, b]):
            continue
        c = np.flatnonzero(ok[a] & (np.abs(rk[a] - rk[a, b]) <= 100))
        c = c[c != b]
        c = c[np.lexsort((c, np.abs(x[a, c] - x[a, b])))][:k]
        out += [(a, q) for q in c]
    z = np.array(sorted(set(out)), np.int64).reshape(-1, 2)
    return z[:, 0], z[:, 1]


def recent(D, kinds=("buy6", "insider"), n: int = 21) -> np.ndarray:
    """(D, N) an event of these kinds in the last ``n`` sessions or before 15:40 today."""
    m = E.mask(D, D.events(*kinds).filter(C("t") <= 370))
    return m | E.lately(m, n)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    build()
