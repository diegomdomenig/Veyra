"""Round-2 alphas from the links_comovement catalogue (docs/alpha_research/ideas/links_comovement.md).

LC59 ``corr_without_link_revert``: two stocks that co-move strongly with no economic link
are tied by flows (same baskets, same owners), so a gap between them is noise and closes
within days.

Price-only pilot (2026-12-16): the link graphs the catalogue names (TNIC, SIM, COMP, TP,
news co-mentions) are being rebuilt (decision 6) and were out of scope, so "no link" is
read as "not in the stock's SIC2 industry", the one link available from the panel. The
contrast set is the correlated peers inside the SIC2.

Timing (decision 1): everything from daily bars is delayed one session (row t uses closes
to t-1); the ``_1530`` variants add the close-of-(t-1) -> 15:30 return of t from the
snapshot for the stock and its peers. The correlation graph is rebuilt every 21 sessions on
returns to t-1.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops, relations
from veyra.research.alphas.base import Ctx, alpha
from veyra.research.panel import Panel

EVERY = 21  # sessions between correlation-graph rebuilds
CAND = 20  # correlation candidates per stock
K = 10  # peers kept per set
MIN_PEERS = 3


def _beta(c: Ctx) -> np.ndarray:
    """Shrunk 252-session beta, known at the close of t (use delayed)."""
    return 0.7 * c.beta + 0.3


def _e(c: Ctx) -> np.ndarray:
    """Market-residual log return of session t (full day; use delayed). float32 to keep the
    evaluation process small (the shared panels already take most of the memory)."""
    return c.get("lc_e", lambda: (c.lr - _beta(c) * np.log1p(c.mkt)[:, None]).astype(np.float32))


def _sig(c: Ctx) -> np.ndarray:
    """63-session std of e to t-1 (row t)."""
    return c.get("lc_sig_d", lambda: ops.delay(ops.ts_std(_e(c), 63, 40), 1).astype(np.float32))


def _u(c: Ctx) -> np.ndarray:
    """Standardised residual return of t-1 at row t."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.clip(ops.delay(_e(c), 1) / _sig(c), -5, 5).astype(np.float32)

    return c.get("lc_u_d", f)


def _u1530_raw(c: Ctx) -> np.ndarray:
    """``_u1530`` before the clip."""

    def f():
        x = np.log1p(c.r_1530)
        m = np.where(c.univ & np.isfinite(x), x, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            mk = np.nanmean(m, axis=1)
            e = x - ops.delay(_beta(c), 1) * mk[:, None]
            return (e / _sig(c)).astype(np.float32)

    return c.get("lc_u1530_raw", f)


def _u1530(c: Ctx) -> np.ndarray:
    """Standardised residual return from the close of t-1 to 15:30 of t (row t)."""
    return np.clip(_u1530_raw(c), -5, 5)


def _S(c: Ctx, w: int) -> np.ndarray:
    """Sum of u over the w sessions ending at t-1."""
    return ops.ts_sum(_u(c), w, max(1, w - 1))  # cheap: not cached


def _graphs(p: Panel, c: Ctx) -> dict[str, relations.Graph]:
    """Correlation candidates (top 20 on residual returns to t-1, rebuilt every 21
    sessions), split into twins outside the SIC2 and correlated peers inside it."""
    key = "lc_graphs"
    if key not in c._cache:
        ed = ops.delay(_e(c), 1)
        start = max(c.start_row - 1, 0)
        G = relations.corr_graph(p, ed, window=252, k=CAND, every=EVERY, min_obs=200,
                                 start_row=start, name="lc_corr20")  # fmt: skip
        sic = c.sic
        twins = relations.topk_graph(relations.same_group(G, sic, same=False), K, "lc_twins")
        linked = relations.topk_graph(relations.same_group(G, sic, same=True), K, "lc_linked")
        allk = relations.topk_graph(G, K, "lc_all10")
        c._cache[key] = {"twins": twins, "linked": linked, "all": allk}
    return c._cache[key]


def _pm(p: Panel, c: Ctx, g: str, X: np.ndarray, tag: str = "") -> np.ndarray:
    """Peer mean over graph ``g`` (not cached: a peer mean takes seconds, a cached (T, N)
    array stays in memory for the whole evaluation run)."""
    return relations.peer_mean(_graphs(p, c)[g], X, min_peers=MIN_PEERS)


def _gap(p: Panel, c: Ctx, g: str, w: int, with1530: bool = False) -> np.ndarray:
    """Minus (own move - peer move) over w sessions to t-1, optionally plus today's partial."""
    own = _S(c, w)
    tag = f"S{w}"
    if with1530:
        own = own + _u1530(c)
        tag += "_1530"
        X = own
    else:
        X = own
    return -(own - _pm(p, c, g, X, tag))


def _shock_recent(c: Ctx) -> np.ndarray:
    """True where the stock had its own SHOCK (|e| > 3 sigma and dollar volume > 2x its
    63-session mean) in one of the 5 sessions to t-1."""

    def f():
        e = _e(c)
        sig = ops.ts_std(e, 63, 40)
        adv = ops.delay(c.dv_mean(63), 1)
        with np.errstate(invalid="ignore"):
            sh = (np.abs(e) > 3 * sig) & (c.p.dv > 2 * adv)
        sh = ops.delay(sh.astype(np.float64), 1)
        return ops.ts_sum(np.nan_to_num(sh), 5, 1) > 0

    return f()


H = "1w"
D = "LC59"


# ---- the thesis: pure-flow twins (correlated peers outside the SIC2)
@alpha("r2_lc59_flow_twin_rev__w3", "LC", D,
       "Minus own 3-session residual move vs its non-SIC2 correlation twins, bars to t-1",
       horizon=H)  # fmt: skip
def flow_twin_w3(p, c):
    return _gap(p, c, "twins", 3)


@alpha("r2_lc59_flow_twin_rev__w1", "LC", D,
       "Minus own 1-session residual move vs its non-SIC2 correlation twins, bars to t-1",
       horizon="1d")  # fmt: skip
def flow_twin_w1(p, c):
    return _gap(p, c, "twins", 1)


@alpha("r2_lc59_flow_twin_rev__w5", "LC", D,
       "Minus own 5-session residual move vs its non-SIC2 correlation twins, bars to t-1",
       horizon=H)  # fmt: skip
def flow_twin_w5(p, c):
    return _gap(p, c, "twins", 5)


@alpha("r2_lc59_flow_twin_rev__w3_1530", "LC", D,
       "As w3, plus today's close(t-1)->15:30 residual move for the stock and its twins",
       horizon=H)  # fmt: skip
def flow_twin_w3_1530(p, c):
    return _gap(p, c, "twins", 3, with1530=True)


@alpha(
    "r2_lc59_flow_twin_rev__d1530",
    "LC",
    D,
    "Minus today's close(t-1)->15:30 residual move vs the twins' same move",
    horizon="1d",
)
def flow_twin_d1530(p, c):
    x = _u1530(c)
    return -(x - _pm(p, c, "twins", x, "u1530"))


@alpha("r2_lc59_flow_twin_rev__w3_exj", "LC", D,
       "As w3, NaN for 5 sessions after the stock's own volume-confirmed 3-sigma shock",
       horizon=H)  # fmt: skip
def flow_twin_w3_exj(p, c):
    s = _gap(p, c, "twins", 3)
    return np.where(_shock_recent(c), np.nan, s)


@alpha("r2_lc59_flow_twin_catchup__w3", "LC", D,
       "Twins' 3-session move orthogonalised on own 3-session move (the peer half only)",
       horizon=H)  # fmt: skip
def flow_twin_catchup_w3(p, c):
    pm = _pm(p, c, "twins", _S(c, 3), "S3")
    return relations.cs_resid(pm, [_S(c, 3)], c.univ)


# ---- contrasts
@alpha("r2_lc59_linked_corr_rev__w3", "LC", D,
       "Contrast: minus own 3-session residual move vs correlated peers inside its SIC2",
       horizon=H)  # fmt: skip
def linked_corr_w3(p, c):
    return _gap(p, c, "linked", 3)


@alpha("r2_lc59_own_rev_ctrl__w3", "LC", D,
       "Control: minus own 3-session standardised residual move (no peers), same timing",
       horizon=H)  # fmt: skip
def own_rev_ctrl_w3(p, c):
    return -_S(c, 3)


# =========================================================================== LC11
# LC11 ``news_passenger_rev``: when an article about a peer's big move also names the stock,
# readers trade the stock on the peer's story; with no article of its own, the passenger's
# sympathetic move is attention, and it reverts. Report:
# docs/alpha_research/reports/links_comovement/LC11.md.
#
# Data: Benzinga article x ticker links (``clean/benzinga/news_tickers.parquet``), placed at
# their ``known`` session (published before 15:30 ET: that session, else the next).
# Timing (decision 1), two forms:
# - [D]: articles known on d = t-1 and the full-day standardised residual move of d; the
#   passenger panel is built in "event rows" (row d reads data through d) and the score is
#   delayed one session.
# - [1530]: articles known on t and the close(t-1) -> 15:30 move of t (``_u1530``); no delay.
# The own-news test (no single-ticker article) covers the event session and the one before.
# Most names have no event: they score 0 (no view), and the evaluator's industry
# neutralisation trades each passenger against the rest of its SIC2 (see the report for why
# the gated form, which neutralises passengers among themselves, is a contrast only).

D11 = "LC11"
NT_PATH_11 = "clean/benzinga/news_tickers.parquet"
HOLD5 = (1.0, 0.6, 0.4, 0.3, 0.2)  # catalogue variant (a): weights of sessions t, t-1, ...


def _links11(c: Ctx):
    """Article x security links with 1-5 tickers on the panel grid: polars frame ``id``,
    ``row`` (the article's known session), ``col``, ``n`` (tickers on the article). Only
    articles known within the panel's dates (so never after its end)."""
    import polars as pl

    from veyra import config

    key = "lc11_links"
    if key not in c._cache:
        p = c.p
        dts = p.dates.astype("datetime64[D]")
        d0, d1 = dts[0].item(), dts[-1].item()
        nt = (
            pl.scan_parquet(config.DATA_DIR / NT_PATH_11)
            .filter((pl.col("n_tickers") <= 5) & pl.col("security_id").is_not_null()
                    & (pl.col("known") >= d0) & (pl.col("known") <= d1))
            .select("id", "security_id", "known", "n_tickers")
            .unique(["id", "security_id"])
            .collect()
        )  # fmt: skip
        pos = {s: i for i, s in enumerate(p.ids)}
        col = np.array([pos.get(s, -1) for s in nt["security_id"].to_list()], dtype=np.int64)
        row = np.searchsorted(dts, nt["known"].to_numpy().astype("datetime64[D]"), side="left")
        df = pl.DataFrame({"id": nt["id"], "row": row.astype(np.int64), "col": col,
                           "n": nt["n_tickers"].cast(pl.Int64)})  # fmt: skip
        c._cache[key] = df.filter((pl.col("col") >= 0) & (pl.col("row") < p.T))
    return c._cache[key]


def _nc1(c: Ctx) -> np.ndarray:
    """(T, N) number of single-ticker articles naming the stock known at row t."""

    def f():
        import polars as pl

        L = _links11(c).filter(pl.col("n") == 1)
        out = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(out, (L["row"].to_numpy(), L["col"].to_numpy()), 1.0)
        return out

    return c.get("lc11_nc1", f)


def _z_full_raw(c: Ctx) -> np.ndarray:
    """``_z_full`` before the clip."""

    def f():
        e = _e(c)
        with np.errstate(invalid="ignore", divide="ignore"):
            return (e / ops.ts_std(e, 63, 40)).astype(np.float32)

    return c.get("lc11_zD_raw", f)


def _z_full(c: Ctx) -> np.ndarray:
    """Standardised market-residual move of session d at row d (full day; event rows only:
    any score built on it is delayed one session). sigma: 63 sessions of e to d."""
    return np.clip(_z_full_raw(c), -5, 5)


def _av_full(c: Ctx) -> np.ndarray:
    """ln(dollar volume of d / its mean over the 63 sessions to d-1), at row d (event rows)."""

    def f():
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.log(c.p.dv / ops.delay(c.dv_mean(63), 1)).astype(np.float32)

    return c.get("lc11_avD", f)


def _passengers(c: Ctx, mode: str, thr: float = 2.0, max_n: int = 5, peer: str = "any",
                art: str = "d"):  # fmt: skip
    """Passenger events in event rows: polars frame ``row``, ``col``, ``zi`` (own move),
    ``zj`` (the largest co-named mover's move), ``own`` (a single-ticker article naming the
    stock known on the event session or the one before).

    A stock is a passenger at row r if an article known at r with 2..``max_n`` tickers names
    it and another company j, a member of the universe then (different CIK; ``peer`` "x": j in
    another SIC2, "same": in the same SIC2) with |z_j| > ``thr`` and |z_j| > |z_i|. ``mode``
    "D": z is the full-day move of r (``_z_full``); "1530": the close(r-1) -> 15:30 move of r
    (``_u1530``). z is clipped at 5, so movers often tie: the largest is the one with the
    largest unclipped move, then the lowest column.

    ``art`` (mode "D" only) picks the articles matched with the moves of session r: "d" those
    known at r (the catalogue); "next" those known at r+1, i.e. on t, the decision session
    (published from 15:30 of r to 15:30 of t: the evening and morning write-ups of r's
    moves); "both" either. With "next" and "both" the own-news test also covers r+1 (= t)."""
    import polars as pl

    key = f"lc11_ev_{mode}_{thr}_{max_n}_{peer}_{art}"
    if key in c._cache:
        return c._cache[key]
    Z = _z_full_raw(c) if mode == "D" else _u1530_raw(c)
    L0 = _links11(c).filter((pl.col("n") >= 2) & (pl.col("n") <= max_n))
    nxt = L0.with_columns(pl.col("row") - 1).filter(pl.col("row") >= 0)
    L = {"d": L0, "next": nxt, "both": pl.concat([L0, nxt])}[art]
    r, k = L["row"].to_numpy(), L["col"].to_numpy()
    from veyra.research.panel import company_at

    raw = Z[r, k].astype(np.float64)
    L = L.with_columns(
        pl.Series("z", np.clip(raw, -5, 5)),
        pl.Series("az", np.abs(raw)),
        pl.Series("s", c.sic[r, k].astype(np.int64)),
        pl.Series("k", company_at(c.p, r, k)),  # the company on the event row
    ).filter(pl.col("z").is_not_nan())
    # join on the row too: with "both" an article appears at two event rows
    # the mover must be a member then: which stocks join the universe later is not known yet
    J = L.filter(pl.Series(c.p.member[L["row"].to_numpy(), L["col"].to_numpy()]))
    P = L.join(J.select("id", "row", "col", "z", "az", "s", "k"), on=["id", "row"], suffix="_j").filter(
        (pl.col("col") != pl.col("col_j")) & (pl.col("k") != pl.col("k_j"))
    )
    if peer == "x":
        P = P.filter((pl.col("s") != pl.col("s_j")) | (pl.col("s") < 0))
    elif peer == "same":
        P = P.filter((pl.col("s") == pl.col("s_j")) & (pl.col("s") >= 0))
    best = (
        P.sort("az_j", "col_j", descending=[True, False])
        .group_by("row", "col")
        .agg(pl.col("z").first().alias("zi"), pl.col("z_j").first().alias("zj"))
        .filter((pl.col("zj").abs() > thr) & (pl.col("zj").abs() > pl.col("zi").abs()))
    )
    nc1 = _nc1(c)
    br, bc = best["row"].to_numpy(), best["col"].to_numpy()
    own = (nc1[br, bc] > 0) | (nc1[np.maximum(br - 1, 0), bc] > 0)
    if art != "d":  # row r+1 is the decision session t (event rows are delayed one session)
        own |= nc1[np.minimum(br + 1, c.p.T - 1), bc] > 0
    out = best.with_columns(pl.Series("own", own)).sort("row", "col")
    c._cache[key] = out
    return out


def _lay11(c: Ctx, ev, val: np.ndarray) -> np.ndarray:
    out = np.zeros(c.p.ret.shape, dtype=np.float32)
    ok = np.isfinite(val)
    out[ev["row"].to_numpy()[ok], ev["col"].to_numpy()[ok]] = val[ok]
    return out


def _hold11(x: np.ndarray, w: tuple[float, ...]) -> np.ndarray:
    """sum_k w[k] * x[t-k] (x already 0 where no event)."""
    out = x * np.float32(w[0])
    for k, wk in enumerate(w[1:], start=1):
        out[k:] += np.float32(wk) * x[:-k]
    return out


def _lc11(c: Ctx, mode: str = "D", *, thr: float = 2.0, max_n: int = 5, peer: str = "any",
          sign: str = "same", own_ok: bool = False, hold: tuple[float, ...] = (1.0,),
          av_min: float | None = None, mask_only: bool = False, art: str = "d",
          ) -> np.ndarray:  # fmt: skip
    """Minus the passenger's sympathetic move, on passenger days, 0 elsewhere.

    ``sign`` "same": the own move where it has the mover's sign (the catalogue), else 0;
    "pos": only positive sympathy (both up); "neg": only both down; "any": minus the own move
    whatever its sign. ``own_ok``: keep passengers with their own single-ticker article.
    ``av_min`` (D only): only when ln(dv / 63-session mean) of the event session exceeds it.
    ``mask_only``: 1 on qualifying passenger days (for a gate), not a score."""
    ev = _passengers(c, mode, thr, max_n, peer, art)
    zi, zj = ev["zi"].to_numpy(), ev["zj"].to_numpy()
    keep = np.ones(len(zi), dtype=bool) if own_ok else ~ev["own"].to_numpy()
    agree = np.sign(zi) == np.sign(zj)
    if sign == "same":
        keep &= agree
    elif sign == "pos":
        keep &= agree & (zj > 0)
    elif sign == "neg":
        keep &= agree & (zj < 0)
    if av_min is not None:
        av = _av_full(c)[ev["row"].to_numpy(), ev["col"].to_numpy()]
        keep &= av > av_min
    val = np.where(keep, 1.0 if mask_only else -zi, np.nan)
    x = _lay11(c, ev, val)
    if mode == "D":
        x = ops.delay(x, 1)
        x[0] = 0.0
    return _hold11(x, hold) if len(hold) > 1 else x


H11 = "1d"


def _reg11(suffix: str, desc: str, horizon: str = H11, **kw):
    name = "r2_lc11_passenger_rev" + (f"__{suffix}" if suffix else "")
    transform = kw.pop("transform", "z")
    scale = kw.pop("scale", "rank")

    def f(p, c):
        return _lc11(c, **kw)

    alpha(name, "LC", D11, desc, horizon=horizon, transform=transform, scale=scale)(f)


_reg11("", "Minus the passenger's same-sign standardised residual move of t-1, when an article "
       "known on t-1 (2-5 tickers) names it with a bigger |z|>2 mover and it has no own "
       "single-ticker article on t-1 or t-2; 0 elsewhere [D]")  # fmt: skip
_reg11("hold5", "As the main [D] score, held 5 sessions with weights 1, .6, .4, .3, .2",
       horizon="1w", hold=HOLD5)  # fmt: skip
_reg11("1530", "[1530]: articles known on t, moves close(t-1)->15:30 of t, own-news test on "
       "t and t-1; minus the same-sign passenger move", mode="1530")  # fmt: skip
_reg11("1530_hold5", "[1530] held 5 sessions with weights 1, .6, .4, .3, .2", horizon="1w",
       mode="1530", hold=HOLD5)  # fmt: skip
_reg11("xsic", "[D], movers in another SIC2 than the passenger only", peer="x")
_reg11("samesic", "[D], movers in the passenger's SIC2 only (contrast to xsic)", peer="same")
_reg11("pos", "[D], positive sympathy only (mover and passenger both up)", sign="pos")
_reg11("neg", "[D], negative sympathy only (mover and passenger both down)", sign="neg")
_reg11("anysign", "[D], minus the passenger's own move whatever its sign", sign="any")
_reg11("ownok", "[D], passengers with their own single-ticker article kept", own_ok=True)
_reg11("av", "[D], only when ln(dv/63-session mean dv) of t-1 > ln 1.5", av_min=float(np.log(1.5)))
_reg11("thr15", "[D], mover threshold |z_j| > 1.5", thr=1.5)
_reg11("n3", "[D], articles with 2-3 tickers only", max_n=3)
_reg11("rank", "Main [D] score with the rank transform", transform="rank")


# ---- round 2 (after the first batch): only ~4 passengers a day, because most write-ups of a
# day's big moves are published after the close and are known the next session. Match the
# moves of t-1 with the articles known on t as well (all public by 15:30 of t).
_reg11("late", "[D] moves of t-1 matched with articles known on t (the after-close and "
       "morning write-ups), own-news test t-2..t", art="next")  # fmt: skip
_reg11("both", "[D] moves of t-1 matched with articles known on t-1 or t, own-news test "
       "t-2..t", art="both")  # fmt: skip
_reg11("both_hold5", "As both, held 5 sessions with weights 1, .6, .4, .3, .2", horizon="1w",
       art="both", hold=HOLD5)  # fmt: skip
_reg11("both_pos", "As both, positive sympathy only", art="both", sign="pos")
_reg11("both_n3", "As both, articles with 2-3 tickers only", art="both", max_n=3)
_reg11("both_xsic", "As both, movers in another SIC2 only", art="both", peer="x")
_reg11("both_ownok", "As both, passengers with own single-ticker news kept", art="both",
       own_ok=True)  # fmt: skip

# ---- round 3: the event study (scratch) found no reversal at the event level and only 3-7
# passengers a day; widen the definition of a mover to see whether a dense version of the
# borrowed move reverts, and show the gated form as a contrast.
_reg11("both_thr1", "As both, mover threshold |z_j| > 1 (and above the passenger's |z|)",
       art="both", thr=1.0)  # fmt: skip
_reg11("both_thr0", "As both, any co-named company that moved more than the passenger (no "
       "threshold): the dense borrowed move", art="both", thr=0.0)  # fmt: skip
_reg11("both_thr1_hold5", "As both_thr1, held 5 sessions with weights 1, .6, .4, .3, .2",
       horizon="1w", art="both", thr=1.0, hold=HOLD5)  # fmt: skip
_reg11("1530_thr1", "[1530] with mover threshold |z_j| > 1", mode="1530", thr=1.0)


@alpha("r2_lc11_passenger_rev__both_gated", "LC", D11,
       "Contrast: as both, gated to the passengers (held 5 sessions at their last score), so "
       "the evaluator neutralises passengers among themselves",
       horizon="1w", transform="z", gated=True)  # fmt: skip
def lc11_both_gated(p, c):
    s = _lc11(c, art="both")
    m = _lc11(c, art="both", mask_only=True) > 0
    return ops.gate(s, m, hold=5)


# ---- controls: plain reversal at the same timing (does the passenger flag add anything?)
@alpha("r2_lc11_ctrl_rev1", "LC", D11,
       "Control: minus every stock's standardised residual move of t-1 (1-day reversal, [D])",
       horizon=H11, transform="z")  # fmt: skip
def lc11_ctrl_rev1(p, c):
    return -_u(c)


@alpha("r2_lc11_ctrl_rev1_nonews", "LC", D11,
       "Control: minus the residual move of t-1 for stocks named in no article (1-5 tickers) "
       "known on t-1 or t-2, |z| in [0.5, 5]; 0 elsewhere [D]",
       horizon=H11, transform="z")  # fmt: skip
def lc11_ctrl_rev1_nonews(p, c):
    def f():
        L = _links11(c)
        n = np.zeros(c.p.ret.shape, dtype=np.float32)
        np.add.at(n, (L["row"].to_numpy(), L["col"].to_numpy()), 1.0)
        return n

    na = c.get("lc11_nall", f)
    z = _z_full(c)
    quiet = (na == 0) & (ops.delay(na, 1) == 0) & (np.abs(z) >= 0.5)
    x = np.where(quiet, -z, 0.0).astype(np.float32)
    x = ops.delay(x, 1)
    x[0] = 0.0
    return x
