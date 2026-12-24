"""Daily-idea alphas from 13F ownership (docs/daily_ideas/market_relations.md, theme O).

O2 ``own_press_asym``: four pre-registered cuts of the holder-portfolio pressure signal
(parent ``rx_own_press_peer21_orth``), each with the parent's orthogonalisation (own w- and
5-session returns, SIC2 w-session return) and the grid w in {10, 21, 42} x {rank, z}:

- ``own_press_neg``: (a) the pressure from holders who are losing (negative w-session
  portfolio return) only; the deleveraging prediction says this part carries the effect.
- ``own_press_fastconc``: (b) holders weighted by concentration x turnover percentiles.
- ``own_press_liqbook``: (c) each holder's weight for a stock scaled by the stock's weight
  in its book times its liquidity percentile within the book (what is sold first).
- ``own_press_stress``: (d) the parent formula, traded only on sessions when the VIX (as
  known: the previous close) is above its trailing 252-session median; zero otherwise.

Builders in ``dx/_fl_own.py``.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research.alphas.base import price_tag
from veyra.research.alphas.dx import _fl_data as D
from veyra.research.alphas.dx import _fl_own as O

GRIDS: dict[str, dict] = {}
O2_WS = (10, 21, 42)


def press_orth(p, c, cut: str, w: int) -> np.ndarray:
    def f():
        from veyra.research.relations import cs_resid

        x = O.press(p, c, cut, w, O2_WS)
        xs = [ops.ts_sum(c.lr, w), ops.ts_sum(c.lr, 5), ops.ts_sum(c.ind_lr, w)]
        return cs_resid(x, xs, c.univ)

    return c.get(
        f"fl_press_orth_{cut}_{w}", lambda: D.cached(p, f"press_orth_{cut}_{w}_{price_tag(p)}", f)
    )


def vix_stress(p, c) -> np.ndarray:
    """(T,) bool: the VIX close known at t (the previous session's close) above the median
    of the known values over the previous 252 sessions."""

    def f():
        import polars as pl

        from veyra import config

        d = (pl.read_parquet(config.DATA_DIR / "clean" / "macro" / "cboe.parquet")
             .filter(pl.col("index") == "VIX").select("known", "close").sort("known")
             .unique("known", keep="last", maintain_order=True))  # fmt: skip
        kd = d["known"].to_numpy().astype("datetime64[D]")
        idx = np.searchsorted(kd, p.dates.astype("datetime64[D]"), side="right") - 1
        v = np.where(idx >= 0, d["close"].to_numpy()[np.clip(idx, 0, None)], np.nan)
        med = np.full(p.T, np.nan)
        for t in range(252, p.T):
            med[t] = np.nanmedian(v[t - 252 : t])
        return (v > med).astype(np.float64)

    return c.get("fl_vix_stress", f) > 0.5


def _cut(cut: str):
    def build(p, c, w):
        return press_orth(p, c, cut, w)

    return build


def _stress(p, c, w):
    x = press_orth(p, c, "all", w)
    s = vix_stress(p, c)
    return np.where(s[:, None], x, np.where(np.isfinite(x), 0.0, np.nan))


_DESC = {
    "neg": "Holder pressure from losing holders only: leave-one-out {w}-session return of "
    "the books of the stock's active 13F holders whose book fell, over all holders' "
    "ownership; orthogonalised to own and SIC2 returns",
    "fastconc": "Holder pressure, holders weighted by Herfindahl x turnover percentiles: "
    "leave-one-out {w}-session book return of active 13F holders; orthogonalised",
    "liqbook": "Holder pressure, each holder weighted by the stock's book weight x its "
    "liquidity percentile in the book: {w}-session book return; orthogonalised",
}
for _k, _txt in _DESC.items():
    GRIDS[f"own_press_{_k}"] = D.grid(
        f"own_press_{_k}", "O2", lambda w, t=_txt: t.format(w=w), _cut(_k), O2_WS, 21, "w",
        horizon="1-4w")  # fmt: skip

GRIDS["own_press_stress"] = D.grid(
    "own_press_stress", "O2",
    lambda w: f"Holder pressure (parent formula, {w}-session, orthogonalised) traded only when "
    "the known VIX is above its trailing 252-session median, zero otherwise",
    _stress, O2_WS, 21, "w", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- O1


def quarter_end_rows(p) -> np.ndarray:
    """Row index of the last session of each calendar quarter in the panel."""
    d = p.dates.astype("datetime64[D]")
    q = d.astype("datetime64[M]").astype(int) // 3  # quarter number
    last = np.flatnonzero(np.r_[q[1:] != q[:-1], False])
    return last


def _o1(p, c, k):
    def score():
        hf = O.hf_share(p)
        illiq = -c.rank(np.log(np.where(c.dv_mean(63) > 0, c.dv_mean(63), np.nan)))
        return np.where(np.isfinite(hf), hf, 0.0) * (illiq + 0.5)

    sc = c.get("fl_o1_score", score)
    out = np.where(np.isfinite(sc), 0.0, np.nan)
    for qe in quarter_end_rows(p):
        lo = max(qe - k, 0)
        out[lo:qe] = sc[lo:qe]
        out[qe : qe + k] = -sc[qe : qe + k]
    return out


GRIDS["hf_qend_mark"] = D.grid(
    "hf_qend_mark", "O1",
    lambda k: f"Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity "
    f"percentile, long over the last {k} session(s) of the quarter, short over the first {k} "
    "of the next; zero on other days",
    _o1, (1, 2, 4), 1, "k", horizon="1d (8x/yr)")  # fmt: skip


# --------------------------------------------------------------------------- O4


def _o4(p, c, age):
    return O.option_net(p, age, naked=True)


GRIDS["own_13f_options"] = D.grid(
    "own_13f_options", "O4",
    lambda a: "Disclosed 13F options of active filers: (call notional - naked put notional) "
    f"over market cap, used for {a} sessions after the quarter's snapshot",
    _o4, (32, 63, 126), 63, "age", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- O8


def _o8(p, c, n):
    def f():
        import polars as pl

        from veyra.links import ownership

        fl = O.with_mcap_q(O.fast_flow(p), ownership.quarter_mcaps()).sort("security_id", "period")
        fl = fl.with_columns(
            pl.col("flow").rolling_sum(n, min_samples=1).over("security_id").alias("fs")
        )
        fl = fl.with_columns((pl.col("fs") / pl.col("mcap")).alias("x"))
        return O.lay_quarters(p, fl, "x")

    return D.cached(p, f"o8_{n}", f)


GRIDS["short_term_inst_flow"] = D.grid(
    "short_term_inst_flow", "O8",
    lambda n: "Net buying by high-turnover 13F filers (top tercile of trailing 4-quarter "
    f"turnover, active), summed over the last {n} quarter change(s), over market cap",
    _o8, (1, 2, 4), 2, "n", horizon="1-6m")  # fmt: skip


# --------------------------------------------------------------------------- O6


def _o6(p, c, k):
    return D.cached(p, f"o6_{k}", lambda: O.lay_quarters(p, O.best_ideas(p, k), "score"))


GRIDS["best_ideas_conviction"] = D.grid(
    "best_ideas_conviction", "O6",
    lambda k: f"Best ideas: share of a stock's active 13F holders for which it is among their "
    f"top {k} volatility-scaled tilts (weight minus market-cap weight in their book)",
    _o6, (1, 3, 6), 3, "k", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- O5


def _o5(p, c, h):
    ev = O.filing_events(p)
    s = ops.ts_sum(ev, h, 1)
    return np.where(c.univ, s, np.nan)


GRIDS["filing_day_copycat"] = D.grid(
    "filing_day_copycat", "O5",
    lambda h: "13F filing-day copycat: new positions of active filers (value over market "
    f"cap x filer AUM percentile), summed over the {h} sessions since the filing became "
    "public",
    _o5, (3, 6, 12), 6, "h", horizon="3-10d")  # fmt: skip


# --------------------------------------------------------------------------- O13

STAKES = D.config.DATA_DIR / "clean" / "sec" / "stakes_filings.parquet"
ACTIVIST_FLAGS = ("flag_board", "flag_strategic", "flag_sale", "flag_buyback",
                  "flag_management", "flag_engagement")  # fmt: skip


def activist_events(p) -> np.ndarray:
    """(T, N) count of first-time 13D filings (the filer's first 13D on the security in the
    table, not an amendment) with an activist-intent flag and no deal flag, on their
    ``known`` session."""

    def f():
        import polars as pl

        s = pl.read_parquet(STAKES).filter(pl.col("security_id").is_not_null()
                                           & pl.col("known").is_not_null()
                                           & pl.col("filer_cik").is_not_null())  # fmt: skip
        d = s.filter(pl.col("schedule") == "13D").sort("known")
        first = d.group_by("filer_cik", "security_id").agg(pl.all().first())
        act = pl.any_horizontal([pl.col(c).fill_null(False) for c in ACTIVIST_FLAGS])
        ev = first.filter(~pl.col("amendment").fill_null(False) & act
                          & ~pl.col("flag_deal").fill_null(False))  # fmt: skip
        ev = ev.select("security_id", "known", pl.lit(1.0).alias("n"))
        a = D.lay(p, ev, ["n"], "known", agg="sum")["n"]
        return np.where(np.isfinite(a), a, 0.0)

    return D.cached(p, "o13_events", f)


def _o13(p, c, h):
    ev = activist_events(p)
    s = ops.decay_linear(ev, h) * h  # linearly decaying weight over h sessions
    return np.where(c.univ, np.nan_to_num(s), np.nan)


GRIDS["activist_13d_drift"] = D.grid(
    "activist_13d_drift", "O13",
    lambda h: "First-time activist 13D (board / strategy / sale / buyback / management / "
    f"engagement intent, no deal), linearly decaying score over {h} sessions from `known`",
    _o13, (63, 126, 252), 126, "h", horizon="3-12m")  # fmt: skip


# --------------------------------------------------------------------------- L5


def _l5(p, c, w):
    def f():
        from veyra.research import relations as R
        from veyra.research.alphas.rx import _own_build as b

        G = D.memo(p, "l5_block", lambda: R.from_edges(
            p, b.stake_edges(p, max_stakes=50), "fl_l5_block", k=10, max_age_days=45))  # fmt: skip
        x = R.peer_mean(G, ops.ts_sum(c.lr, w))
        xs = [ops.ts_sum(c.lr, w), ops.ts_sum(c.lr, 5), ops.ts_sum(c.ind_lr, w)]
        return R.cs_resid(x, xs, c.univ)

    return c.get(f"fl_l5_{w}", lambda: D.cached(p, f"l5_{w}_{price_tag(p)}", f))


GRIDS["common_blockholder"] = D.grid(
    "common_blockholder", "L5",
    lambda w: "Common 5% blockholder graph (13D/13G, holders with <= 50 live blocks, top 10): "
    f"peers' {w}-session return, orthogonalised to own w/5-session and SIC2 returns",
    _l5, (10, 21, 42), 21, "w", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- O3


def _o3(p, c, h):
    ev = O.reveal_events(p)
    s = ops.decay_linear(ev, h) * h
    return np.where(c.univ, np.nan_to_num(s), np.nan)


GRIDS["conf_reveal"] = D.grid(
    "conf_reveal", "O3",
    lambda h: "Positions revealed by late 13F NEW HOLDINGS amendments (filed > 90 days after "
    f"the quarter; confidential treatment ending): value over market cap, linearly decaying "
    f"over {h} sessions from `known` (XML era: 2013-Q2 filings on)",
    _o3, (63, 126, 252), 126, "h", horizon="3-6m")  # fmt: skip


# --------------------------------------------------------------------------- O9


def _o9(p, c, n):
    def f():
        import polars as pl

        from veyra.research.relations import cs_resid

        b = (
            O.breadth_change(p)
            .sort("security_id", "period")
            .with_columns(pl.col("db").rolling_sum(n, min_samples=1).over("security_id").alias("x"))
        )
        x = O.lay_quarters(p, b, "x")
        mom = ops.delay(ops.ts_sum(c.lr, 231), 21)  # 12-1 momentum
        return cs_resid(x, [mom], c.univ)

    return D.cached(p, f"o9_{n}", f)


GRIDS["breadth_change"] = D.grid(
    "breadth_change", "O9",
    lambda n: f"Change in 13F breadth (holders among filers present in both quarters) over the "
    f"last {n} quarter(s), residual on 12-1 momentum",
    _o9, (1, 2, 4), 2, "n", horizon="1-6m")  # fmt: skip


# --------------------------------------------------------------------------- O14


def stake_switch_events(p) -> tuple[np.ndarray, np.ndarray]:
    """(switch, exit) (T, N) counts on ``known``: 13G -> 13D switches; drops below 5% in a
    13D/A by a filer whose stake is a 13D."""
    import polars as pl

    def f():
        s = pl.read_parquet(STAKES).filter(pl.col("security_id").is_not_null()
                                           & pl.col("known").is_not_null())  # fmt: skip
        sw = s.filter(pl.col("switch") == "G_to_D")
        ex = s.filter((pl.col("schedule") == "13D") & pl.col("below5").fill_null(False))
        a = D.lay(p, sw.select("security_id", "known", pl.lit(1.0).alias("n")), ["n"], "known",
                  agg="sum")["n"]  # fmt: skip
        b = D.lay(p, ex.select("security_id", "known", pl.lit(1.0).alias("n")), ["n"], "known",
                  agg="sum")["n"]  # fmt: skip
        return np.stack([np.nan_to_num(a), np.nan_to_num(b)])

    arr = D.cached(p, "o14_events", f).reshape(2, p.T, p.N)
    return arr[0], arr[1]


def _o14(p, c, h):
    sw, ex = stake_switch_events(p)
    s = ops.ts_sum(sw, h, 1) - ops.ts_sum(ex, max(h // 3, 1), 1)
    return np.where(c.univ, s, np.nan)


GRIDS["stake_switch_exit"] = D.grid(
    "stake_switch_exit", "O14",
    lambda h: f"+1 for {h} sessions after a 13G -> 13D switch, -1 for {max(h // 3, 1)} sessions "
    "after a 13D holder drops below 5%",
    _o14, (63, 126, 252), 126, "h", horizon="1-6m")  # fmt: skip


# --------------------------------------------------------------------------- O10, O17


def _inst_share(p, c):
    def f():
        iv = O.inst_value(p)
        mc = c.fund("mcap")
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.where(mc > 0, np.clip(iv / mc, 0, 1.5), np.nan)

    return c.get("fl_inst_share", f)


def _o10(p, c, n):
    s = _inst_share(p, c)
    fast = s - ops.delay(s, 63)
    slow = ops.delay(s, 63) - ops.delay(s, 63 * (n + 1))
    return ops.cs_zscore(fast, c.univ, clip=3.0) - ops.cs_zscore(slow, c.univ, clip=3.0)


GRIDS["inst_persistence_flip"] = D.grid(
    "inst_persistence_flip", "O10",
    lambda n: "Institutional demand: z of the last quarter's change in 13F ownership share "
    f"minus z of the {n}-quarter change before it",
    _o10, (2, 4, 8), 4, "n", horizon="1-12m")  # fmt: skip


def _o17(p, c, n):
    from veyra.research.alphas.dx import fl_flow

    ps = c.get("fl_passive_share", lambda: fl_flow.passive_share(p))
    return -(ps - ops.delay(ps, 63 * n))


GRIDS["benchmark_intensity"] = D.grid(
    "benchmark_intensity", "O17",
    lambda n: f"Minus the {n}-quarter change in the share held by quasi-indexers (13F filers "
    "with more than 1,000 positions)",
    _o17, (2, 4, 8), 4, "n", horizon="3-12m")  # fmt: skip


# --------------------------------------------------------------------------- O12


def _o12(p, c, w):
    def crowd():
        hs = O.owner_share(p, "hiturn")
        mc = c.fund("mcap")
        with np.errstate(invalid="ignore", divide="ignore"):
            return hs * mc / c.dv_mean(21)

    cr = c.get("fl_o12_crowd", crowd)
    hold = O.press(p, c, "all", w, O2_WS)  # holders' w-session book return
    z = ops.cs_zscore(hold, c.univ, clip=3.0)
    s = vix_stress(p, c)
    x = -cr * np.maximum(0.0, -z)
    return np.where(s[:, None], x, np.where(np.isfinite(x), 0.0, np.nan))


GRIDS["hf_crowding_unwind"] = D.grid(
    "hf_crowding_unwind", "O12",
    lambda w: "Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F "
    f"holdings over 21-session dollar volume x holders' negative {w}-session book-return z, "
    "on high-VIX sessions only",
    _o12, (10, 21, 42), 10, "w", horizon="1-4w")  # fmt: skip


# --------------------------------------------------------------------------- O15


def g13_changes(p) -> np.ndarray:
    """(T, N) sum, on each filing's ``known`` session, of the change in percent held since the
    filer's previous 13G/13G-A for the stock, over filers with at most 50 stakes (not index
    giants); a first filing counts from 0, a drop below 5% to 0."""
    import polars as pl

    def f():
        s = (pl.read_parquet(STAKES, columns=["security_id", "known", "filer_cik", "schedule",
                                              "percent", "below5"])
             .filter(pl.col("security_id").is_not_null() & pl.col("filer_cik").is_not_null()
                     & pl.col("known").is_not_null() & (pl.col("schedule") == "13G"))
             .sort("known"))  # fmt: skip
        # point in time: the filer's number of distinct 13G subjects so far
        s = s.with_columns(pl.col("security_id").is_first_distinct().over("filer_cik")
                           .cast(pl.Int32).cum_sum().over("filer_cik").alias("ns"))  # fmt: skip
        s = s.filter(pl.col("ns") <= 50)
        s = s.with_columns(pl.when(pl.col("below5").fill_null(False)).then(0.0)
                           .otherwise(pl.col("percent")).alias("pct"))  # fmt: skip
        s = s.with_columns((pl.col("pct") - pl.col("pct").shift(1).over(
            ["filer_cik", "security_id"]).fill_null(0.0)).alias("d"))  # fmt: skip
        s = s.filter(pl.col("d").is_finite())
        a = D.lay(p, s.select("security_id", "known", "d"), ["d"], "known", agg="sum")["d"]
        return np.nan_to_num(a)

    return D.cached(p, "o15_events", f)


def _o15(p, c, h):
    return np.where(c.univ, ops.ts_sum(g13_changes(p), h, 1), np.nan)


GRIDS["feb_13g_dump"] = D.grid(
    "feb_13g_dump", "O15",
    lambda h: "13G stake changes: sum of percent-held changes (vs the filer's previous 13G, "
    f"filers with <= 50 distinct 13G subjects so far) filed in the last {h} sessions",
    _o15, (21, 42, 84), 42, "h", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- O7


# L at most 15 (was 20, 5 years; decision 12): 15 quarters of returns and the quarter the score
# is used for make about 1,008 sessions; quarters that still reach past it are left out by date
# (``O.skill_weighted``)
def _o7(p, c, L):
    return D.cached(p, f"o7_v2_{L}_{price_tag(p)}",
                    lambda: O.lay_quarters(p, O.skill_weighted(p, c.rel_lr, L), "score"))  # fmt: skip


GRIDS["skill_weighted_own"] = D.grid(
    "skill_weighted_own", "O7",
    lambda L: "Skill-weighted ownership: holdings-weighted mean skill of a stock's active 13F "
    f"holders (npos 10-500); skill = sum of the last <= {L} realised quarterly SIC2-relative "
    "returns of the filer's reported book (quarters within 4 years, 1,008 sessions, of the "
    "score) over (n + 4), at least 4 quarters",
    _o7, (6, 12, 15), 12, "L", horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- O11


def _o11(p, c, n):
    def f():
        import polars as pl

        d = O.flow_split(p).sort("security_id", "period")
        u = pl.sum_horizontal([pl.col("U").shift(i).over("security_id") for i in range(n)])
        fl = pl.sum_horizontal([pl.col("F").shift(i).over("security_id") for i in range(2, 7)])
        d = d.with_columns(u.alias("u"), fl.alias("fl")).drop_nulls(["u", "fl"])
        d = O.seen_by_then(d, p)  # z against the members by then, not those of later years
        seen = lambda e: e.filter(pl.col("seen"))  # noqa: E731
        z = lambda e: (e - seen(e).mean().over("period")) / seen(e).std().over("period")  # noqa: E731
        d = d.with_columns((z(pl.col("u")) - z(pl.col("fl"))).alias("score"))
        return O.lay_quarters(p, d, "score")

    return D.cached(p, f"o11_{n}", f)


GRIDS["flow_explained_return"] = D.grid(
    "flow_explained_return", "O11",
    lambda n: "Flow-explained return split (quarterly OLS of return on 13F net buying): "
    f"z of the unexplained part summed over the last {n} quarters minus z of the flow-"
    "explained part summed over quarters 2-6 back",
    _o11, (1, 2, 4), 2, "n", horizon="1-3m")  # fmt: skip
