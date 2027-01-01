"""The tests of ``sentiment``: prices of every decision, the variants, and change against level.

Each (time, exit) is priced once by the round-3 engine for all decisions bought and once for all sold
short (``priced``); a variant picks its rows from the two, so that the rules on fills, Rule 201, costs
and borrow are the engine's own. Only the hedge's cost depends on the whole batch: it is taken apart
and charged again on the variant's net exposure, as ``r3._finish`` does. Results go to
``sentiment/<window>/``; the round-3 ledger is left alone, the variants are counted in our own table.
"""

from __future__ import annotations

import logging
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import polars as pl

from veyra.research import ph
from veyra.research.intraday import events as E
from veyra.research.intraday import r3
from veyra.research.intraday import r3_ref as R
from veyra.research.intraday import sentiment as X

log = logging.getLogger(__name__)

WORKERS = 4
EXITS = {
    "open": {"10:30": r3.Spec(entry="moo", exit="minute", at=60), "close": r3.Spec(entry="moo"),
             "next open": r3.Spec(entry="moo", exit="open", days=1), "+1 close": r3.Spec(entry="moo", days=1),
             "+2 close": r3.Spec(entry="moo", days=2), "+5 close": r3.Spec(entry="moo", days=5),
             "+10 close": r3.Spec(entry="moo", days=10), "+20 close": r3.Spec(entry="moo", days=20)},
    "day": {"30 min": r3.Spec(exit="hold", hold=30), "60 min": r3.Spec(exit="hold", hold=60), "close": r3.Spec(),
            "next open": r3.Spec(exit="open", days=1), "+1 close": r3.Spec(days=1), "+5 close": r3.Spec(days=5)},
    "close": {"next open": r3.Spec(entry="moc", exit="open", days=1), "+1 close": r3.Spec(entry="moc", days=1),
              "+3 close": r3.Spec(entry="moc", days=3), "+5 close": r3.Spec(entry="moc", days=5),
              "+10 close": r3.Spec(entry="moc", days=10), "+20 close": r3.Spec(entry="moc", days=20)},
}  # fmt: skip
MAIN = {"open": "close", "day": "close", "close": "+1 close"}
SIGNALS = ("L0", "Lm", "C5", "C20", "C60", "CP", "M20", "M60", "Z60", "LS", "P60", "SLOW", "DIS")
KEEP = ["security_id", "session", "t", "side", "s", "rank", "tier", "hedge", "beta", "e_t", "px_e", "px_x", "frac", "weight",
        "ret", "hedge_ret", "gross", "gross_u", "net_u", "cost_u", "cost", "cost_100k", "cost_hedge", "x_flag", "etf"]  # fmt: skip


def years_of(window: str) -> list[int]:
    a, z = ph.window(window)
    return list(range(a.year, z.year + 1))


def outdir(window: str):
    d = X.ROOT / window
    d.mkdir(parents=True, exist_ok=True)
    return d


def decisions(window: str, when: str, wait: int = 5, **kw) -> pl.DataFrame:
    """Decisions of the window and of the year before it (for the cutoffs)."""
    ys = years_of(window)
    x = X.articles(list(range(ys[0] - 2, ys[-1] + 1)), **kw)
    return X.signals(x, when, X.sectors(list(range(ys[0] - 1, ys[-1] + 1))), wait)


def frame(e: pl.DataFrame, side) -> pl.DataFrame:
    """Engine rows: sector ETF as hedge, SPY where the name has none."""
    has = pl.col("sector").is_not_null() & pl.col("beta_sec").is_not_null()
    return e.select("security_id", "session", "t", side=side,
                    hedge=pl.when(has).then(pl.col("sector")).otherwise(pl.lit("SPY")),
                    beta=pl.when(has).then(pl.col("beta_sec")).otherwise(pl.col("beta").fill_null(1.0)))  # fmt: skip


def _price(args) -> tuple[str, str, pl.DataFrame, dict]:
    window, when, ex, spec, f = args
    a, _ = ph.window(window)
    out, drops = [], {}
    for v in (1, -1):
        r = r3.run(f.with_columns(side=pl.lit(v, pl.Int8)), spec, window, f"sentiment {when} {ex}", allow_cf=window == "cf")
        t = r.trades.select(KEEP)
        # cost of the hedge per unit of exposure, out of the all-one-way batch
        g = ["s", "e_t", "hedge"]
        net = (pl.col("frac") * pl.col("beta")).sum().over(g).abs() / pl.col("frac").sum().over(g)
        out.append(t.with_columns(hc=pl.when(net > 1e-9).then(pl.col("cost_hedge") / net).otherwise(0.0)))
        drops[v] = r.drops
    return when, ex, pl.concat(out), drops


def sessions(window: str) -> np.ndarray:
    a, z = ph.window(window)
    return r3.calendar().filter(pl.col("date").is_between(a, z) & ~pl.col("early"))["date"].to_numpy()


def priced(window: str, which: dict[str, pl.DataFrame], exits=None, tag: str = "main") -> dict:
    """{(when, exit): priced rows of both sides}, kept in ``sentiment/<window>/<tag>/``."""
    E.open_window(window, window == "cf")
    d = outdir(window) / tag
    d.mkdir(exist_ok=True)
    a, _ = ph.window(window)
    out, todo = {}, []
    for when, e in which.items():
        f = frame(e.filter(pl.col("session") >= a), pl.lit(1, pl.Int8))
        for ex, spec in EXITS[when].items():
            if exits and ex not in exits:
                continue
            p = d / f"{when}_{ex.replace(' ', '_').replace(':', '').replace('+', 'd')}.parquet"
            if p.exists():
                out[when, ex] = pl.read_parquet(p)
            else:
                todo.append((window, when, ex, spec, f, p))
    if todo:
        with ProcessPoolExecutor(WORKERS) as pool:
            for (when, ex, t, drops), job in zip(pool.map(_price, [q[:5] for q in todo]), todo, strict=True):
                t.write_parquet(job[5])
                log.info("%s %s: %d rows, dropped %s", when, ex, t.height, drops)
                out[when, ex] = t
    return out


def pick(t: pl.DataFrame, e: pl.DataFrame, side: pl.Expr) -> pl.DataFrame:
    """The priced rows of a variant: ``side`` (+1, -1, 0 or null) from the columns of ``e``."""
    q = e.select("security_id", "session", "t", side=side.cast(pl.Int8)).filter(pl.col("side").is_in([1, -1]))
    x = t.join(q, on=["security_id", "session", "t", "side"], how="semi")
    g, w = ["s", "e_t", "hedge"], pl.col("frac")
    net = (w * pl.col("side") * pl.col("beta")).sum().over(g).abs() / w.sum().over(g)
    x = x.with_columns(new=net * pl.col("hc"))
    return x.with_columns(
        cost=pl.col("cost") - pl.col("cost_hedge") + pl.col("new"),
        cost_100k=pl.col("cost_100k") - pl.col("cost_hedge") + pl.col("new"),
    ).with_columns(net=pl.col("gross") - pl.col("cost")).drop("new", "hc", "cost_hedge")


def tails(e: pl.DataFrame, col: str, q: float = 0.2) -> pl.Expr:
    """+1 above last year's ``1 - q`` quantile of the signal, -1 below its ``q`` quantile."""
    c = X.cutoffs(e, col, q)
    y = pl.col("session").dt.year()
    lo = y.replace_strict(dict(zip(c["y"], c["lo"], strict=True)), default=None, return_dtype=pl.Float64)
    hi = y.replace_strict(dict(zip(c["y"], c["hi"], strict=True)), default=None, return_dtype=pl.Float64)
    return pl.when(pl.col(col) > hi).then(1).when(pl.col(col) < lo).then(-1).otherwise(0)


def variants(e: pl.DataFrame) -> dict[str, pl.Expr]:
    v = {s: tails(e, s) for s in SIGNALS}
    L, b = pl.col("L0"), pl.col("b20")
    v["L0 with history"] = pl.when(pl.col("C20").is_not_null()).then(v["L0"]).otherwise(0)
    up, dn = L > 0.25, L < -0.25
    v["turn"] = pl.when(up & (b < 0)).then(1).when(dn & (b > 0)).then(-1).otherwise(0)
    v["confirm"] = pl.when(up & (b > 0)).then(1).when(dn & (b < 0)).then(-1).otherwise(0)
    v["C20 much news"] = pl.when(pl.col("nv") >= 5).then(v["C20"]).otherwise(0)
    v["C20 little news"] = pl.when(pl.col("nv") < 5).then(v["C20"]).otherwise(0)
    return v


def stats(x: pl.DataFrame, ses: np.ndarray, days: int) -> pl.DataFrame:
    return r3.cut_table(x, ses, 2 * days)


def table(window: str, which: dict[str, pl.DataFrame], tag: str = "main", exits=None, only=None) -> pl.DataFrame:
    """All variants x exits: the cuts of the engine's report in long form."""
    P, ses, out = priced(window, which, exits, tag), sessions(window), []
    for (when, ex), t in P.items():
        for name, side in variants(which[when]).items():
            if only and name not in only:
                continue
            c = stats(pick(t, which[when], side), ses, EXITS[when][ex].days)
            out.append(c.with_columns(when=pl.lit(when), exit=pl.lit(ex), variant=pl.lit(name), sample=pl.lit(tag)))
    c = pl.concat(out, how="diagonal_relaxed")
    c.write_parquet(outdir(window) / f"cuts_{tag}.parquet")
    return c


# --------------------------------------------------------------------------- other samples and settings

# what changes against the main sample; each has its own history, averages and cutoffs
SAMPLES = {
    "main": {}, "headline only": {"parts": "h"}, "body only": {"parts": "b"}, "one ticker": {"tickers": 1},
    "five tickers": {"tickers": 5}, "repeats too": {"dup": True}, "less usual for the topic": {"usual": True},
    "all kinds": {"kinds": X.T.KINDS}, "stories and ratings": {"kinds": ("story", "rating")}, "ratings only": {"kinds": ("rating",)},
}  # fmt: skip
FEW = ("L0", "L0 with history", "C20", "C60", "CP", "turn", "confirm")
SHORT = {"open": ("close", "next open", "+5 close"), "day": ("close", "next open"), "close": ("next open", "+1 close", "+5 close")}
WAITS = (0, 15, 30)


def more(e: pl.DataFrame) -> dict[str, pl.Expr]:
    """Cuts of the main sample: topics, thresholds, much news, what the price had done (``before``)."""
    res = pl.col("topic").is_in(["earnings", "guidance"])
    out = {}
    for c in ("L0", "C20", "CP"):
        m = tails(e, c)
        out[f"{c} results"] = pl.when(res).then(m).otherwise(0)
        out[f"{c} other topics"] = pl.when(~res).then(m).otherwise(0)
        out[f"{c} 10%"], out[f"{c} 30%"] = tails(e, c, 0.1), tails(e, c, 0.3)
        out[f"{c} much news"] = pl.when(pl.col("nv") >= 5).then(m).otherwise(0)
        # the price has not moved with it (less than half a daily deviation), or has
        z = pl.col("pre") / pl.col("sigma") * m
        out[f"{c} price not moved"] = pl.when(z.abs() < 0.5).then(m).otherwise(0)
        out[f"{c} price agrees"] = pl.when(z >= 0.5).then(m).otherwise(0)
        out[f"{c} price against"] = pl.when(z <= -0.5).then(m).otherwise(0)
    # the same level, sorted by change: only the company's own average differs
    hi, lo = tails(e, "L0") == 1, tails(e, "L0") == -1
    b = pl.col("b20")
    out["level tail, average against it"] = pl.when(hi & (b <= 0)).then(1).when(lo & (b > 0.3)).then(-1).otherwise(0)
    out["level tail, average with it"] = pl.when(hi & (b > 0.3)).then(1).when(lo & (b <= 0)).then(-1).otherwise(0)
    return out


def samples(window: str, main: dict[str, pl.DataFrame]) -> tuple[pl.DataFrame, pl.DataFrame]:
    """The main variants in every sample and after other waits, the cuts of ``more``, and the weight of the
    own average next to the level in each."""
    D = {(n, w): main[w] if n == "main" else decisions(window, w, **kw) for n, kw in SAMPLES.items() for w in X.TIMES}
    D |= {(f"{k} minutes later", "day"): decisions(window, "day", wait=k) for k in WAITS}
    k = ["security_id", "session", "t", "sector", "beta", "beta_sec"]
    wide = {w: pl.concat([e.select(k) for (_, v), e in D.items() if v == w]).unique(k[:3]) for w in X.TIMES}
    ses, cuts, reg = sessions(window), [], []
    for w in X.TIMES:
        P = priced(window, {w: wide[w]}, SHORT[w], "wide")
        for (n, v), e in D.items():
            if v != w:
                continue
            todo = {c: q for c, q in variants(e).items() if c in FEW}
            if n == "main":
                todo = more(e)
            for (_, ex), t in P.items():
                for c, side in todo.items():
                    z = stats(pick(t, e, side), ses, EXITS[w][ex].days)
                    cuts.append(z.with_columns(when=pl.lit(w), exit=pl.lit(ex), variant=pl.lit(c), sample=pl.lit(n)))
                for base in ("b20", "b60", "prev"):
                    reg.append({"sample": n, **both(window, w, ex, e, t, base=base, clip=0.005)})
        del P
    cuts, reg = pl.concat(cuts, how="diagonal_relaxed"), pl.DataFrame(reg, infer_schema_length=None)
    cuts.write_parquet(outdir(window) / "cuts_samples.parquet")
    reg.write_parquet(outdir(window) / "both_samples.parquet")
    return cuts, reg


# --------------------------------------------------------------------------- analyst items


def items(e: pl.DataFrame) -> pl.DataFrame:
    """``act``: what the newest item is by the publisher's sections; ``res``: the company's results came in
    this session's window or the two sessions before."""
    from veyra.research.intraday import r3_events as EV

    a = pl.scan_parquet(X.BZ / "news.parquet").join(e.lazy().select("id").unique(), on="id", how="semi").select(
        "id", act=pl.when(EV._has(["upgrades", "downgrades"])).then(pl.lit("grade"))
        .when(EV._has(["initiation"])).then(pl.lit("start")).when(EV._has(["price target"])).then(pl.lit("target"))
        .otherwise(pl.lit("other"))).collect()  # fmt: skip
    r = pl.scan_parquet(EV.EVENTS).filter((pl.col("kind") == "release") & (pl.col("session") <= e["session"].max())).select(
        "security_id", "session", tr="t").collect().join(r3.calendar().select(pl.col("date").alias("session"), "s"), on="session")
    r = r.group_by("security_id", "s").agg(pl.col("tr").min())
    e = e.join(a, on="id", how="left", maintain_order="left")
    hit = pl.lit(False)
    for k in range(3):
        q = r.select("security_id", pl.col("s") + k, pl.col("tr").alias(f"_r{k}"))
        e = e.join(q, on=["security_id", "s"], how="left", maintain_order="left")
        known = pl.col(f"_r{k}").is_not_null() & ((pl.col(f"_r{k}") <= pl.col("t")) if k == 0 else pl.lit(True))
        hit = hit | known
    return e.with_columns(res=hit).drop("_r0", "_r1", "_r2")


def turns(e: pl.DataFrame) -> dict[str, pl.Expr]:
    """The turning point and its neighbours: other averages, other thresholds."""
    L = pl.col("L0")

    def turn(b, a=0.25, c=0.0, same=False):
        b = pl.col(b)
        up, dn = (b > c, b < -c) if same else (b < -c, b > c)
        return pl.when((a < L) & up).then(1).when((-a > L) & dn).then(-1).otherwise(0)

    return {
        "turn": turn("b20"), "turn, 5 sessions": turn("b5"), "turn, 60 sessions": turn("b60"), "turn, item before": turn("prev"),
        "turn, any tone": turn("b20", 0.0), "turn, clear tone": turn("b20", 0.5), "turn, clear average": turn("b20", 0.25, 0.25),
        "not confirmed": pl.when(L.abs() > 0.25).then(pl.when((L * pl.col("b20")).fill_null(-1.0) <= 0).then(L.sign()).otherwise(0)).otherwise(0),
        "first in 60 sessions": pl.when((L.abs() > 0.25) & (pl.col("n60") == 0)).then(L.sign()).otherwise(0),
        "confirm": turn("b20", same=True), "confirm, 60 sessions": turn("b60", same=True), "confirm, item before": turn("prev", same=True),
    }  # fmt: skip


def analyst(e: pl.DataFrame) -> dict[str, pl.Expr]:
    """Variants on analyst items (``items`` and ``before`` joined)."""
    v = turns(e) | {c: q for c, q in variants(e).items() if c in (*FEW, "C5", "Z60", "P60", "SLOW", "DIS")}
    t, z = v["turn"], pl.col("pre") * v["turn"] / pl.col("sigma")
    for name, cond in {
        "no results": ~pl.col("res"), "after results": pl.col("res"), "grades": pl.col("act") == "grade", "targets": pl.col("act") == "target",
        "starts and others": pl.col("act").is_in(["start", "other"]), "price not moved": z.abs() < 0.5, "price agrees": z >= 0.5,
        "price against": z <= -0.5, "after a move against": pl.col("r20") * t < 0, "after a move with it": pl.col("r20") * t > 0,
    }.items():  # fmt: skip
        out = pl.when(cond).then(t).otherwise(0)
        v[f"turn, {name}"] = out
    for name, cond in {"grades": pl.col("act") == "grade", "targets": pl.col("act") == "target", "no results": ~pl.col("res")}.items():
        v[f"confirm, {name}"] = pl.when(cond).then(v["confirm"]).otherwise(0)
    return v


def rated(window: str) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Section 5 of the results: change in the tone of analyst items."""
    a, _ = ph.window(window)
    k, ses, cuts, reg = ["security_id", "session", "t"], sessions(window), [], []
    D = {}
    for w in X.TIMES:
        e = items(decisions(window, w, kinds=("rating",)))
        D[w] = e.join(before(e.filter(pl.col("session") >= a), w), on=k, how="left")
    for (w, ex), t in priced(window, D, tag="ratings").items():
        for c, side in analyst(D[w]).items():
            z = stats(pick(t, D[w], side), ses, EXITS[w][ex].days)
            cuts.append(z.with_columns(when=pl.lit(w), exit=pl.lit(ex), variant=pl.lit(c), sample=pl.lit("ratings")))
        for base in ("b20", "b60", "prev"):
            for extra in ((), ("pre", "r5", "r20", "r60")):
                reg.append({"controls": bool(extra), **both(window, w, ex, D[w], t, base=base, extra=extra, clip=0.005)})
    cuts, reg = pl.concat(cuts, how="diagonal_relaxed"), pl.DataFrame(reg, infer_schema_length=None)
    cuts.write_parquet(outdir(window) / "cuts_ratings.parquet")
    reg.write_parquet(outdir(window) / "both_ratings.parquet")
    return cuts, reg


# --------------------------------------------------------------------------- change against level


PAST = (5, 20, 60)


def before(e: pl.DataFrame, when: str) -> pl.DataFrame:
    """What the price had done by the decision, less the hedge's: ``pre`` since the last close (for the
    opening auction: to the opening price) and ``r5``, ``r20``, ``r60`` over the sessions before."""
    parts = []
    for y in sorted(e["session"].dt.year().unique().to_list()):
        d = pl.read_parquet(R.days_path(y), columns=["security_id", "s", "j", "etf", "ref", "div", "split", "r_on", "rank", "sigma"])
        etf = {r[0]: r[1:] for r in d.filter(pl.col("etf").is_not_null()).select("etf", "security_id").unique().iter_rows()}
        x = e.filter(pl.col("session").dt.year() == y).with_row_index("_r")
        h = frame(x, pl.lit(1, pl.Int8))
        own = x.select("security_id", "s", "t").join(d, on=["security_id", "s"], how="left", maintain_order="left")
        hid = h["hedge"].replace_strict({k: v[0] for k, v in etf.items()}, default=etf["SPY"][0])
        hed = x.select("s").with_columns(security_id=hid).join(d, on=["security_id", "s"], how="left", maintain_order="left")

        # total return of the five sessions that end with the last close
        q = pl.concat([pl.read_parquet(R.days_path(z), columns=["security_id", "s", "tr"]) for z in (y - 1, y)])
        q = q.sort("security_id", "s").with_columns(
            *[(pl.col("tr").shift(1) / pl.col("tr").shift(k + 1) - 1).over("security_id").alias(f"r{k}") for k in PAST])

        def past(o: pl.DataFrame, k: int, q: pl.DataFrame = q) -> pl.Series:
            return o.select("security_id", "s").join(q, on=["security_id", "s"], how="left", maintain_order="left")[f"r{k}"]

        def move(o: pl.DataFrame, x: pl.DataFrame = x, y: int = y) -> np.ndarray:
            if when == "open":
                return o["r_on"].cast(pl.Float64).fill_null(np.nan).to_numpy()
            j = o["j"].fill_null(-1).to_numpy().astype(np.int64)
            s0 = o["s"].to_numpy().astype(np.int64) - r3._first_s(y)
            p, t = np.full(j.size, np.nan), x["t"].to_numpy().astype(np.int64)
            for a in range(0, j.size, 20_000):
                i = np.arange(a, min(a + 20_000, j.size))
                i = i[j[i] >= 0]
                p[i] = r3._Rows(y, s0[i], j[i]).last(t[i])
            ref, div, sp = (o[c].cast(pl.Float64).fill_null(np.nan).to_numpy() for c in ("ref", "div", "split"))
            return (p + np.nan_to_num(div) / sp) / ref - 1

        parts.append(x.select("security_id", "session", "t").with_columns(
            pl.Series("pre", move(own) - h["beta"].to_numpy() * move(hed)).clip(-0.5, 0.5),
            *[(past(own, k) - h["beta"] * past(hed, k)).clip(-0.5, 0.5).alias(f"r{k}") for k in PAST],
            rank=own["rank"], sigma=own["sigma"]))  # fmt: skip
    return pl.concat(parts)


def ols(y: np.ndarray, Z: np.ndarray, day: np.ndarray, w: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Coefficients and t-statistics clustered by session; a constant is added first. ``w``: weights."""
    Z = np.column_stack([np.ones(y.size), Z])
    if w is not None:
        y, Z = y * np.sqrt(w), Z * np.sqrt(w)[:, None]
    A = np.linalg.pinv(Z.T @ Z)
    b = A @ (Z.T @ y)
    u = Z * (y - Z @ b)[:, None]
    _, g = np.unique(day, return_inverse=True)
    S = np.column_stack([np.bincount(g, u[:, k]) for k in range(Z.shape[1])])
    n = S.shape[0]
    V = A @ (S.T @ S) @ A * n / (n - 1)
    return b[1:], b[1:] / np.sqrt(np.diag(V))[1:]


def both(window: str, when: str, ex: str, e: pl.DataFrame, t: pl.DataFrame, base: str = "b20", level: str = "L0",
         extra: tuple[str, ...] = (), clip: float = 0.0, filled: bool = False) -> dict:  # fmt: skip
    """Hedged return (bp) on the level and the company's own average, each in standard deviations: change adds
    to level only through a negative weight of the average. ``extra``: more columns of ``e``; ``filled``: trades
    count by their filled share, as in the tables, else all alike."""
    k = ["security_id", "session", "t"]
    z = t.filter(pl.col("side") == 1).select(*k, "gross", "frac").join(e.select(*k, level, base, *extra), on=k)
    z = z.drop_nulls().filter(pl.all_horizontal(pl.col(level, base, "gross", *extra).is_finite()))
    y = z["gross"].to_numpy() * 1e4
    if clip:
        y = np.clip(y, *np.quantile(y, [clip, 1 - clip]))
    Z = z.select(level, base, *extra).to_numpy().astype(np.float64)
    Z = (Z - Z.mean(0)) / Z.std(0)
    w = z["frac"].to_numpy() if filled else None
    b, tt = ols(y, Z, z["session"].to_numpy(), w)
    b1, t1 = ols(y, (z[level] - z[base]).to_numpy()[:, None] / (z[level] - z[base]).std(), z["session"].to_numpy(), w)
    b0, t0 = ols(y, Z[:, :1], z["session"].to_numpy(), w)
    out = {"when": when, "exit": ex, "base": base, "level_col": level, "filled": filled, "n": y.size, "level alone": b0[0], "t_la": t0[0],
           "change alone": b1[0], "t_ca": t1[0], "level": b[0], "t_level": tt[0], "average": b[1], "t_average": tt[1]}  # fmt: skip
    for i, c in enumerate(extra):
        out[c], out["t_" + c] = b[2 + i], tt[2 + i]
    return out


# --------------------------------------------------------------------------- the one look at 2022-2023

# written down after 2012-2021 and before any later return: two samples, eight variants, seven exits
FINAL = {"open": ("close", "next open", "+5 close"), "day": ("close", "next open"), "close": ("next open", "+1 close")}
FINAL_V = ("L0", "L0 with history", "C20", "CP", "turn", "confirm", "not confirmed", "first in 60 sessions")


def line(c: pl.DataFrame) -> dict:
    """One printed row out of the cuts of a variant."""
    h = c.filter(pl.col("value") == "hedged")
    one = {(r["cut"], r["key"]): r for r in h.iter_rows(named=True)}
    a, yr = one["all", ""], [r["bps"] for (k, _), r in one.items() if k == "year" and r["bps"] is not None]
    get = lambda *k: round(one[k]["bps"], 1) if k in one else None  # noqa: E731
    return {"trades": a["n"], "a day": round(a["per_day"], 1), "gross": round(a["bps"], 1), "t": round(a["t"], 1),
            "net": round(a["net_bps"], 1), "years up": f"{sum(v > 0 for v in yr)}/{len(yr)}", "long": get("side", "long"),
            "short": get("side", "short"), "1-500": get("tier", "1-500"), "501-1000": get("tier", "501-1000"),
            "1001-2000": get("tier", "1001-2000")}  # fmt: skip


def final(window: str) -> tuple[pl.DataFrame, pl.DataFrame]:
    """The fixed list on stories and on analyst items, and the weight of the own average next to the level."""
    a, _ = ph.window(window)
    k, ses, cuts, rows, reg = ["security_id", "session", "t"], sessions(window), [], [], []
    for sample, kinds, tag in (("stories", ("story",), "main"), ("ratings", ("rating",), "ratings")):
        for w in X.TIMES:
            e = decisions(window, w, kinds=kinds)
            e = e.join(before(e.filter(pl.col("session") >= a), w), on=k, how="left")
            todo = {c: q for c, q in (variants(e) | turns(e)).items() if c in FINAL_V}
            P = priced(window, {w: e}, FINAL[w], tag)
            for ex in FINAL[w]:
                name = {"sample": sample, "when": w, "exit": ex}
                for c in FINAL_V:
                    x = pick(P[w, ex], e, todo[c])
                    z = stats(x, ses, EXITS[w][ex].days).with_columns(variant=pl.lit(c), **{q: pl.lit(v) for q, v in name.items()})
                    cuts.append(z)
                    rows.append({**name, "variant": c, **line(z), "each alike": round(x["gross"].mean() * 1e4, 1)})
                for filled in (False, True):
                    for extra in ((), ("pre", "r5", "r20", "r60")):
                        b = both(window, w, ex, e, P[w, ex], extra=extra, clip=0.005, filled=filled)
                        reg.append({"sample": sample, "controls": bool(extra), **b})
    pl.concat(cuts, how="diagonal_relaxed").write_parquet(outdir(window) / "cuts_final.parquet")
    rows, reg = pl.DataFrame(rows, infer_schema_length=None), pl.DataFrame(reg, infer_schema_length=None)
    rows.write_parquet(outdir(window) / "final.parquet")
    reg.write_parquet(outdir(window) / "both_final.parquet")
    return rows, reg


def show(rows: pl.DataFrame, reg: pl.DataFrame) -> None:
    with pl.Config(tbl_rows=-1, tbl_cols=-1, tbl_width_chars=220, tbl_hide_dataframe_shape=True, tbl_hide_column_data_types=True):
        print("Gross and net in bp per dollar traded, sector hedged; t by session; 'each alike': all trades equal")
        print(rows)
        print("bp per standard deviation, level and own average (20 sessions) together: change adds if 'average' is negative")
        print(reg.select("sample", "when", "exit", "filled", "controls", "n", pl.col("level", "t_level", "average", "t_average").round(1)))


def explore() -> None:
    """Every variant of sections 3 to 5 of the results, 2012-2021."""
    a, _ = ph.window("ex")
    D = {}
    for w in X.TIMES:
        e = decisions("ex", w)
        D[w] = e.join(before(e.filter(pl.col("session") >= a), w), on=["security_id", "session", "t"], how="left")
    table("ex", D)
    ses, out = sessions("ex"), []
    for (w, ex), t in priced("ex", D).items():
        for c, side in turns(D[w]).items():
            z = stats(pick(t, D[w], side), ses, EXITS[w][ex].days)
            out.append(z.with_columns(when=pl.lit(w), exit=pl.lit(ex), variant=pl.lit(c), sample=pl.lit("stories")))
    pl.concat(out, how="diagonal_relaxed").write_parquet(outdir("ex") / "cuts_turns.parquet")
    samples("ex", D)
    rated("ex")
