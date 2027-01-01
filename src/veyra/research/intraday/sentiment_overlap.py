"""How much the analyst signals of ``sentiment_test`` overlap with the earlier rules (2012-2021 only).

    python -m veyra.research.intraday.sentiment_overlap rules    # trades of the earlier rules, a process a year and group
    python -m veyra.research.intraday.sentiment_overlap report   # section 10 of docs/alpha_research/sentiment/results.md

The rules in ``rules/`` are run as they are (nothing is written to the round-3 ledger); only their trades
are kept: name, session, side, minute. Two trades are the same when name, session and side agree. Rules
with an entry in the closing auction or on the session's minutes are left out, and so are F209, F210 and
F302: they need over 4 GB, and in 2016 none of their rules shared more than 2.4%."""

from __future__ import annotations

import argparse
import gc
import importlib
import logging
import subprocess
import sys

import numpy as np
import polars as pl

from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import sentiment as X
from veyra.research.intraday import sentiment_test as Q

log = logging.getLogger(__name__)

YEARS = range(2012, 2022)
K = ["security_id", "session"]
EX = ("close", "next open")
GROUPS = {
    "ratings": "f142_rating_changes f143_rating_vs_move f144_which_calls f145_price_targets f146_rating_peers f184_agreement "
               "f212_brokers f464_ratings_by_owner",
    "ratings2": "f220_brokers_next f460_noon_and_analysts",
    "news": "f101_news_confirmed f102_attention f103_premarket_news f107_legal f108_option_reports f109_rumors f110_short_reports "
            "f111_departures f112_fda f113_buybacks f114_dividends f116_acquirers f117_contracts f208_numbers f208_outlook "
            "f211_named f214_phrases f226_dollars f463_small_public",
    "results": "f02_gap f119_earnings_first30 f120_gap_vs_surprise f121_after_hours_path f124_guidance f185_no_surprise "
               "f205_evening_follow f207_call_session f207_no_call f212_event_open f212_event_score f226_release f227_expected_open",
    "results2": "f213_still_there",
}  # fmt: skip
SLOW = ("LK22", "LK27", "DO-04")  # trade other names, or later in the day
# the earlier rules shown one by one; * marks controls and rules that are only a part of another
RULES = {
    "F142 EV122 main: gap agrees, open to close": "EV122 rating change, gap agrees, ranks 1-1000",
    "F142 EV122 ranks 1001-2000": "EV122 the same, ranks 1001-2000",
    "F142 EV122 gap disagrees, open to close": "EV122 gap disagrees*",
    "F212 NE65 main: score over 10 bp, open to next close": "NE65 broker score",
    "F212 NE65 rating changes only (the kind behind EV122)": "NE65 rating changes only*",
    "F212 NE65 target changes over 10% only": "NE65 target changes only*",
    "F212 NE37 part alone: upgrades, opening auction": "NE37 upgrades",
    "F460 CR-01 every leg with the rating": "CR-01 every rating change*",
    "F184 EV157 one event alone (control)": "EV157 one event*",
    "F184 EV157 main: two that agree, 5 sessions": "EV157 two events agree",
    "F143 EV124 main: against the last 5 sessions, 3 sessions": "EV124 against the last 5 sessions",
    "F144 EV126 main: brokers whose calls stick, open, 3 sessions": "EV126 brokers whose calls stick",
    "F144 EV125 main: 3 brokers before the open, next close": "EV125 three brokers",
    "F144 EV129 main: 3 brokers or fewer, open, 3 sessions": "EV129 first coverage, few brokers",
    "F144 EV129 names with over 3 brokers, 3 sessions (control)": "EV129 first coverage, any name*",
    "F144 EV133 main: to sell, open, 5 sessions": "EV133 to sell",
    "F144 EV133 downgrades to hold, 5 sessions (control)": "EV133 downgrades to hold*",
    "F145 EV127 at the open, close": "EV127 target changes ranked",
    "F145 EV128 main: hidden changes, open, 3 sessions": "EV128 target crosses the price",
    "F220 LK24 main: first downgrade of an all-buy name, 5 sessions": "LK24 first downgrade of an all-buy name",
    "F220 LK24 opinion already split, 5 sessions (control)": "LK24 opinion already split*",
    "F220 LK26 main: buy repeated after a fall, 3 sessions": "LK26 buy repeated after a fall",
    "F220 LK25 before the open, open to close": "LK25 comment before the open",
    "F02 EV13 auction entry, news: follow to close": "EV13 gap with news, followed (news)",
    "F212 NE37 opening auction, own events point that way": "NE37 own events (news)",
    "F212 NE37 part alone: results beats, opening auction": "NE37 results beats (news)",
}  # fmt: skip


def folder():
    d = Q.outdir("ex") / "rules"
    d.mkdir(exist_ok=True)
    return d


# --------------------------------------------------------------------------- trades of the earlier rules


def _items_of_analysts(year: int) -> None:
    """The analyst items of ``rules._ratings`` up to 2021, built once: every year's process would read
    all headlines again."""
    from veyra.research.intraday.rules import _ratings as A

    p = Q.outdir("ex") / "analyst_items.parquet"
    if not p.exists():
        A._all().filter(pl.col("session").dt.year() <= YEARS[-1]).write_parquet(p)
    A._all = lambda: pl.read_parquet(p).filter(pl.col("session").dt.year().is_between(year - 4, year))


def one_year(year: int, group: str) -> None:
    from veyra.research.intraday.r3_run import _key

    _items_of_analysts(year)
    mods = {m: importlib.import_module(f"veyra.research.intraday.rules.{m}") for m in GROUPS[group].split()}
    D, parts = RD.load(year), []  # after the imports: some modules add to the year's data
    for m, mod in mods.items():
        seen = {}
        for v in mod.VARIANTS:
            if v.minutes or v.spec.entry == "moc" or (group == "ratings2" and v.thesis in SLOW):
                continue
            seen.setdefault(_key(v.fn), v)
        for v in seen.values():
            x = v.fn(D)
            if x.height:
                x = x.select(*K, pl.col("t").cast(pl.Int32), pl.col("side").cast(pl.Int8))
                parts.append(x.with_columns(rule=pl.lit(f"{m.split('_')[0].upper()} {v.thesis} {v.name}")))
        gc.collect()
    pl.concat(parts).write_parquet(folder() / f"{year}_{group}.parquet")


def run_rules() -> None:
    for g in GROUPS:
        for y in YEARS:
            if not (folder() / f"{y}_{g}.parquet").exists():
                subprocess.run([sys.executable, "-X", "utf8", "-m", __spec__.name, "rules", "--year", str(y), "--group", g], check=True)
                log.info("%s %d", g, y)


def rule_trades() -> pl.DataFrame:
    x = pl.concat([pl.read_parquet(folder() / f"{y}_{g}.parquet", columns=["rule", *K, "t", "side"]) for g in GROUPS for y in YEARS])
    return x.unique(["rule", *K, "side"])


# --------------------------------------------------------------------------- these trades and what else happened


def mine() -> pl.DataFrame:
    """Every analyst decision at the open with the signals, the item's type, results, guidance and the
    gap seen at 09:25 (``gz``, over a normal night)."""
    from veyra.research.intraday.rules import _events as EV

    p = Q.outdir("ex") / "mine_full.parquet"
    if p.exists():
        return pl.read_parquet(p)
    e = Q.items(Q.decisions("ex", "open", kinds=("rating",)))
    v, L = Q.turns(e), pl.col("L0")
    e = e.with_columns(
        strong=pl.when(L.abs() > 0.25).then(L.sign()).otherwise(0).cast(pl.Int8), first=v["first in 60 sessions"].cast(pl.Int8),
        notc=v["not confirmed"].cast(pl.Int8), conf=v["confirm"].cast(pl.Int8), turn=v["turn"].cast(pl.Int8),
    ).filter(pl.col("session").dt.year() >= YEARS[0])  # fmt: skip
    e = e.join(Q.before(e, "open"), on=["security_id", "session", "t"], how="left")
    past = X.articles(list(range(X.FIRST, YEARS[-1] + 1)), kinds=("rating",)).select("security_id", s0="s").unique()
    e = e.sort("s").join_asof(past.with_columns(s=pl.col("s0") + 1).sort("s"), on="s", by="security_id", strategy="backward",
                              check_sortedness=False).with_columns(since=pl.col("s") - pl.col("s0"))  # fmt: skip
    parts = []
    for y in YEARS:
        D = RD.load(y)
        z, r = EV.gap_seen(D)[1], EV.mask(D, D.events("release"))
        now, late = EV.mask(D, EV.releases(D)), EV.lately(r, 2)
        x = e.filter(pl.col("session").dt.year() == y).select(K)
        pos = {s: i for i, s in enumerate(D.ids)}
        d = np.searchsorted(D.dates, x["session"].to_numpy().astype(D.dates.dtype))
        j = np.array([pos[s] for s in x["security_id"]])
        parts.append(x.with_columns(gz=pl.Series(z[d, j]).fill_nan(None), rel=pl.Series(now[d, j]), rel2=pl.Series(late[d, j])))
        del D
        gc.collect()
    e = e.join(pl.concat(parts).unique(K), on=K, how="left")
    _items_of_analysts(YEARS[-1])
    it = pl.read_parquet(Q.outdir("ex") / "analyst_items.parquet").select("id", "action", "pt_dir").unique(
        "id", keep="first", maintain_order=True)  # fmt: skip
    e = e.join(it, on="id", how="left")
    st = X.articles(list(range(YEARS[0] - 1, YEARS[-1] + 1)), dup=True).filter(pl.col("t") <= X.LAST_OPEN)
    for n, topic in (("st_res", "earnings"), ("guid", "guidance")):
        q = st.filter(pl.col("topic") == topic).select(K).unique().with_columns(pl.lit(True).alias(n))
        e = e.join(q, on=K, how="left").with_columns(pl.col(n).fill_null(False))
    a, pt = pl.col("action"), pl.col("pt_dir")
    e = e.with_columns(
        results=pl.col("rel") | pl.col("st_res"),
        typ=pl.when(a == 1).then(pl.lit("upgrade")).when(a == -1).then(pl.lit("downgrade"))
        .when((a == 2) | (pl.col("act") == "start")).then(pl.lit("initiation")).when(pt == 1).then(pl.lit("target raised"))
        .when(pt == -1).then(pl.lit("target cut")).otherwise(pl.lit("other, unclear")),
    )  # fmt: skip
    e.write_parquet(p)
    return e


# --------------------------------------------------------------------------- report


def say(x: pl.DataFrame, a: int = YEARS[0], z: int = YEARS[-1]) -> str:
    """Gross bp (t), trades."""
    x = x.filter(pl.col("session").dt.year().is_between(a, z))
    if x.height < 30:
        return f"- n {x.height}"
    s = Q.sessions("ex")
    s = s[(s >= np.datetime64(f"{a}-01-01")) & (s <= np.datetime64(f"{z}-12-31"))]
    q = Q.line(Q.stats(x, s, 1))
    return f"{q['gross']} ({q['t']}) n {q['trades']}"


def report() -> None:
    e, r = mine(), rule_trades()
    P = {x: t for (_, x), t in Q.priced("ex", {"open": e}, EX, "ratings").items()}
    at_open = r.filter(pl.col("rule").is_in(list(RULES)) & (pl.col("t") <= X.LAST_OPEN))
    w = at_open.select(K).unique().join(Q.r3.calendar().select("s", session="date"), on="session")
    w = w.join(X.sectors(list(YEARS)), on=["security_id", "s"], how="left").with_columns(t=pl.lit(X.LAST_OPEN, pl.Int32))
    R = {x: t for (_, x), t in Q.priced("ex", {"open": w}, EX, "rules").items()}
    key = [*K, "side"]

    def take(T, q):
        return Q.pick(T, q.with_columns(t=pl.lit(X.LAST_OPEN, pl.Int32)), pl.col("side"))

    def cond(c, q=None):
        q = e if q is None else e.filter(q)
        return q.filter(pl.col(c) != 0).select(*K, side=pl.col(c))

    M = {c: cond(c) for c in ("first", "notc", "conf")}
    names = r["rule"].unique().to_list()
    rating = [k for k, v in RULES.items() if "(news)" not in v]
    plain = [k for k in rating if not RULES[k].endswith("*")]
    gone = ("F142", "F143", "F144", "F145", "F146", "F184", "F212 NE65", "F220", "F460", "F464")
    news = [k for k in names if not k.startswith(gone) and "(control)" not in k and "upgrades" not in k]
    sets = [(v, [k]) for k, v in RULES.items()] + [
        ("any rating rule", plain), ("any rating rule, controls too", rating), ("any news or results rule", news),
        ("any of all", rating + news)]  # fmt: skip

    print("\nOVERLAP: share of these trades | gross shared / only these, to the close | the same to the next open")
    for name, ks in sets:
        q = r.filter(pl.col("rule").is_in(ks)).select(key).unique()
        for a, z in ((2012, 2021), (2018, 2021)):
            for c in ("first", "notc"):
                m = M[c].filter(pl.col("session").dt.year().is_between(a, z))
                y, n = m.join(q, on=key, how="semi"), m.join(q, on=key, how="anti")
                print(f"{name} | {a}-{z} {c} | {100 * y.height / m.height:.1f}% | "
                      + " | ".join(f"{say(take(P[x], y), a, z)} / {say(take(P[x], n), a, z)}" for x in EX))  # fmt: skip

    print("\nFILTER: the earlier rule's own trades: all | first | not confirmed | confirm | all but confirm")
    for k, v in RULES.items():
        q = at_open.filter(pl.col("rule") == k).select(key).unique()
        for a, z in ((2012, 2021), (2012, 2017), (2018, 2021)):
            for x in EX:
                part = [q, *(q.join(M[c], on=key, how="semi") for c in M), q.join(M["conf"], on=key, how="anti")]
                print(f"{v} | {a}-{z} {x} | " + " | ".join(say(take(R[x], o), a, z) for o in part))

    gz, si, rk = pl.col("gz"), pl.col("since").fill_null(9999), pl.col("rank")
    quiet = ~pl.col("results") & ~pl.col("guid") & ~pl.col("rel2")
    cuts = {
        "results": pl.col("results"), "guidance story": pl.col("guid"), "results in the 2 sessions before": ~pl.col("results") & pl.col("rel2"),
        "gap over 1.5 nights": gz.abs() > 1.5, "gap under 1.5": gz.abs() <= 1.5, "no pre-market trade": gz.is_null(),
        "no results, guidance or large gap": quiet & (gz.abs() <= 1.5).fill_null(True),
        **{t: pl.col("typ") == t for t in sorted(e["typ"].unique())},
        "ranks 1-500": rk <= 500, "ranks 501-1000": rk.is_between(501, 1000), "ranks 1001-2000": rk > 1000,
    }  # fmt: skip
    print("\nWHAT ELSE, TYPES, SIZE: first | not confirmed | confirm, each to the close, to the next open")
    for n, q in cuts.items():
        print(f"{n} | " + " | ".join(say(take(P[x], cond(c, q))) for c in M for x in EX))
    for c in M:
        for n, s in (("long", 1), ("short", -1)):
            print(f"{c} {n} | " + " | ".join(say(take(P[x], cond(c, pl.col(c) == s))) for x in EX))

    print("\nFIRST IN N SESSIONS: all | ranks 1-500 | 501-1000 | 1001-2000 | 2018-2021, next open")
    rows = [(f"first in {n}", si > n) for n in (5, 10, 20, 40, 60, 90, 120, 250)]
    rows += [(f"last item {a}-{z} sessions ago", si.is_between(a, z)) for a, z in
             ((1, 5), (6, 10), (11, 20), (21, 40), (41, 60), (61, 120), (121, 250), (251, 9999))]  # fmt: skip
    for n, q in rows:
        out = [say(take(P["next open"], cond("strong", q & g))) for g in (pl.lit(True), rk <= 500, rk.is_between(501, 1000), rk > 1000)]
        print(f"{n} | " + " | ".join(out) + " | " + say(take(P["next open"], cond("strong", q)), 2018))

    print("\nDAYS: all | without the best 1% of sessions | without the best and the worst 1%")
    for c in M:
        for x in EX:
            t = take(P[x], M[c])
            u = t.group_by("session").agg(p=(pl.col("gross") * pl.col("frac")).sum()).sort("p", descending=True)
            k = int(np.ceil(0.01 * u.height))
            print(f"{c} {x} | {say(t)} | {say(t.join(u.head(k), on='session', how='anti'))} | "
                  f"{say(t.join(pl.concat([u.head(k), u.tail(k)]), on='session', how='anti'))}")  # fmt: skip

    print("\nREGRESSION: not confirmed less confirm, and first in 60 on top (bp, t)")
    both = pl.concat([M["notc"], M["conf"]])
    for x in EX:
        t = take(P[x], both).join(e.select(*K, "first", "notc", "results", "guid", "rel2", "gz", "typ"), on=K)
        g = (pl.col("gz") * pl.col("side")).fill_null(0).clip(-5, 5)
        ty = sorted(t["typ"].unique())[1:]
        t = t.with_columns(
            n=pl.col("notc") != 0, f=pl.col("first") != 0, g=g, ga=g.abs(), no=pl.col("gz").is_null(), mid=rk.is_between(501, 1000),
            small=rk > 1000, short=pl.col("side") < 0, **{f"t{i}": pl.col("typ") == q for i, q in enumerate(ty)})  # fmt: skip
        y = t["gross"].to_numpy() * 1e4
        y = np.clip(y, *np.quantile(y, [0.005, 0.995]))
        more = ["results", "rel2", "guid", "g", "ga", "no"]
        for name, cs in (("alone", []), ("results, guidance, gap", more),
                         ("and type, size, side", [*more, "mid", "small", "short", *[f"t{i}" for i in range(len(ty))]])):  # fmt: skip
            Z = t.select(pl.col("n", "f", *cs).cast(pl.Float64)).to_numpy()
            b, tt = Q.ols(y, Z, t["session"].to_numpy(), t["frac"].to_numpy())
            print(f"{x} | {name} | {b[0]:.1f} ({tt[0]:.1f}) | {b[1]:.1f} ({tt[1]:.1f})")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["rules", "report"])
    ap.add_argument("--year", type=int)
    ap.add_argument("--group", choices=list(GROUPS))
    a = ap.parse_args()
    if a.cmd == "report":
        report()
    elif a.year:
        one_year(a.year, a.group)
    else:
        run_rules()


if __name__ == "__main__":
    main()
