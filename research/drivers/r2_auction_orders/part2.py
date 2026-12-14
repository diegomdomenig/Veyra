# --------------------------------------------------------------------------- helpers


def robust_scale(x: np.ndarray, w: int = 60, min_obs: int = 40, chunk: int = 96) -> np.ndarray:
    """(T, N) 1.4826 x the median absolute deviation of ``x`` over rows d-w .. d-1 (row d
    itself excluded), NaN with fewer than ``min_obs`` finite values."""
    from numpy.lib.stride_tricks import sliding_window_view

    x = np.asarray(x, dtype=np.float32)
    T, N = x.shape
    xp = np.vstack([np.full((w, N), np.nan, np.float32), x])
    win = sliding_window_view(xp, w, axis=0)  # (T + 1, N, w): row d -> x[d - w .. d - 1]
    out = np.full((T, N), np.nan, np.float32)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for a in range(0, T, chunk):
            blk = np.asarray(win[a : min(a + chunk, T)])
            n = np.isfinite(blk).sum(axis=2)
            med = np.nanmedian(blk, axis=2)
            mad = np.nanmedian(np.abs(blk - med[..., None]), axis=2)
            out[a : a + blk.shape[0]] = np.where(n >= min_obs, 1.4826 * mad, np.nan)
    return out


def rolling_median(x: np.ndarray, w: int = 20, min_obs: int = 10) -> np.ndarray:
    """(T, N) median of rows d-w .. d-1 (row d excluded)."""
    from numpy.lib.stride_tricks import sliding_window_view

    x = np.asarray(x, dtype=np.float32)
    T, N = x.shape
    xp = np.vstack([np.full((w, N), np.nan, np.float32), x])
    win = sliding_window_view(xp, w, axis=0)
    out = np.full((T, N), np.nan, np.float32)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        for a in range(0, T, 128):
            blk = np.asarray(win[a : min(a + 128, T)])
            n = np.isfinite(blk).sum(axis=2)
            out[a : a + blk.shape[0]] = np.where(n >= min_obs, np.nanmedian(blk, axis=2), np.nan)
    return out


def _lead(x: np.ndarray, k: int = 1) -> np.ndarray:
    """Row d holds x[d + k] (NaN for the last k rows): the leg that ends in the next session."""
    out = np.full_like(x, np.nan, dtype=np.float64)
    out[:-k] = x[k:]
    return out


def cutoff_minutes(dates: np.ndarray, lx: np.ndarray, early: np.ndarray) -> np.ndarray:
    """(T, N) minute of day of the closing-imbalance publication (and MOC/LOC cut-off) of each
    name's listing exchange (``CUTOFF_SWITCH``); NaN for other exchanges and early closes."""
    out = np.full(lx.shape, np.nan, np.float32)
    for ex, (sw, before, after) in CUTOFF_SWITCH.items():
        m = np.where(dates >= np.datetime64(sw), after, before).astype(np.float32)
        out = np.where(lx == ex, m[:, None], out)
    out[np.asarray(early, bool)] = np.nan
    return out


def spike_table(md: MData, ad: AD.AData, lo: int = 10, hi: int = 29) -> pl.DataFrame:
    """Per session and listing exchange (NYSE, Nasdaq): the minute (15:30 + i, i in
    ``lo+1 .. hi-1``) whose mean per-name volume share jumps most against the previous minute,
    the size of that jump, and the minute with the largest mean absolute return."""
    rows = []
    member = np.asarray(ad.member) > 0
    for a in range(0, ad.T, 250):
        z = slice(a, min(a + 250, ad.T))
        v = np.asarray(md.v[z], dtype=np.float64)[:, :, lo:hi]
        p = np.asarray(md.p[z], dtype=np.float64)[:, :, lo - 1 : hi]
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            share = v / v.sum(axis=2, keepdims=True)
            ar = np.abs(np.diff(np.log(p), axis=2))
        lx = np.asarray(md.lx[z])
        for ex in (NYSE, NASDAQ):
            m = member[z] & (lx == ex)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                sh = np.nanmean(np.where(m[..., None], share, np.nan), axis=1)  # (D, K)
                mar = np.nanmean(np.where(m[..., None], ar, np.nan), axis=1)
                jump = sh[:, 1:] / sh[:, :-1]
            ok = np.isfinite(jump).any(axis=1)
            jj = np.where(ok, np.nanargmax(np.where(np.isfinite(jump), jump, -1), axis=1), -1)
            km = np.where(ok, np.nanargmax(np.where(np.isfinite(mar), mar, -1), axis=1), -1)
            for i, d in enumerate(range(z.start, z.stop)):
                if not ok[i] or ad.early[d]:
                    continue
                rows.append((ad.dates[d], ex, CL0 + lo + 1 + int(jj[i]), float(jump[i, jj[i]]),
                             CL0 + lo + int(km[i]), int(m[i].sum())))  # fmt: skip
    return pl.DataFrame(rows, schema=["session", "exchange", "spike_min", "jump", "maxret_min",
                                      "n"], orient="row").with_columns(
        pl.col("session").cast(pl.Date))  # fmt: skip


def news_table(lo: date = date(2011, 6, 1), hi: date = LAST) -> pl.DataFrame:
    """Benzinga articles naming at most two tickers: (security_id, ny) with ``ny`` the New York
    publication time (naive), through ``hi``."""
    return (
        pl.scan_parquet(AD.NEWS_TICKERS)
        .filter(pl.col("n_tickers") <= 2, pl.col("security_id").is_not_null())
        .with_columns(pl.col("published").dt.convert_time_zone("America/New_York")
                      .dt.replace_time_zone(None).alias("ny"))  # fmt: skip
        .filter(pl.col("ny").dt.date().is_between(lo, hi))
        .select("security_id", "ny")
        .collect()
    )


def news_in_window(ev: pl.DataFrame, news: pl.DataFrame) -> pl.Series:
    """For events (``security_id``, ``t_lo``, ``t_hi``: naive New York datetimes) whether an
    article was published in [t_lo, t_hi)."""
    e = ev.select("security_id", "t_lo", "t_hi").with_row_index("_i")
    hit = (
        e.join(news, on="security_id", how="inner")
        .filter(pl.col("ny") >= pl.col("t_lo"), pl.col("ny") < pl.col("t_hi"))
        .select("_i").unique()
    )  # fmt: skip
    return e.select(pl.col("_i").is_in(hit["_i"].implode()).alias("news"))["news"]


def _at(dates: np.ndarray, minute: np.ndarray) -> pl.Series:
    """Naive New York datetimes of ``dates`` (datetime64[D]) at ``minute`` after midnight."""
    ms = dates.astype("datetime64[ms]") + (np.asarray(minute, dtype=np.int64) * 60_000).astype(
        "timedelta64[ms]")  # fmt: skip
    return pl.Series(ms)


# --------------------------------------------------------------------------- context


class Ctx:
    """The auction family's ``View`` plus this module's minute arrays and derived fields."""

    def __init__(self, v: A.View | None = None, md: MData | None = None, root: Path = ROOT):
        self.v = v or A.View()
        self.ad = self.v.ad
        self.md = md or load(root)
        self.root = root
        self.dates = self.ad.dates
        self.T, self.N = self.ad.T, self.ad.N
        self.lx = np.asarray(self.md.lx)
        self.early = np.asarray(self.ad.early, bool)
        self.ca = np.asarray(self.ad.ca, dtype=np.float64)
        self.close = self.v.close
        self.oa = self.v.oa
        self.member = self.v.member & ~self.v.suspect
        self.earn = np.asarray(self.ad.earn) > 0
        self.nw_on = np.asarray(self.ad.nw_on) > 0
        self._c: dict = {}

    def get(self, key: str, fn):
        if key not in self._c:
            self._c[key] = fn()
        return self._c[key]

    # ---- closing-side fields
    @property
    def cut(self) -> np.ndarray:
        return self.get("cut", lambda: cutoff_minutes(self.dates, self.lx, self.early))

    def p_at(self, offset: int) -> np.ndarray:
        """(T, N) last trade at the end of the minute starting ``cut + offset`` (offset -2:
        the price known one minute before the cut-off)."""

        def f():
            out = np.full((self.T, self.N), np.nan)
            for c in np.unique(self.cut[np.isfinite(self.cut)]):
                i = int(c) - CL0 + offset
                m = self.cut == c
                out = np.where(m, np.asarray(self.md.p[:, :, i], dtype=np.float64), out)
            return out

        return self.get(f"p_at{offset}", f)

    def v_at(self, offset: int) -> np.ndarray:
        def f():
            out = np.full((self.T, self.N), np.nan)
            for c in np.unique(self.cut[np.isfinite(self.cut)]):
                i = int(c) - CL0 + offset
                m = self.cut == c
                out = np.where(m, np.asarray(self.md.v[:, :, i], dtype=np.float64), out)
            return out

        return self.get(f"v_at{offset}", f)

    def spy_p_at(self, ex: int, offset: int) -> np.ndarray:
        """(T,) SPY's last trade at the end of the minute starting ``ex``'s cut-off + offset."""
        sw, before, after = CUTOFF_SWITCH[ex]
        c = np.where(self.dates >= np.datetime64(sw), after, before)
        i = c - CL0 + offset
        return self.md.spy["p"][np.arange(self.T), i]

    @property
    def p0(self) -> np.ndarray:
        """P0 for the LOC ladder: the last trade one minute before the cut-off, NaN without a
        trade in the 10 minutes before the decision."""

        def f():
            fresh = sum(self.v_at(o) for o in range(-11, -1)) > 0
            return np.where(fresh, self.p_at(-2), np.nan)

        return self.get("p0", f)

    @property
    def close_ok(self) -> np.ndarray:
        """A closing print from the listing exchange's cross (auction-coded or official)."""
        src = np.asarray(self.md.csrc)
        return self.get("close_ok", lambda: ((src == 1) | (src == 2)) & np.isfinite(self.ca)
                        & (self.ca > 0))  # fmt: skip

    @property
    def x_close(self) -> np.ndarray:
        """(T, N) log(closing print / P0): known after the close of d."""

        def f():
            with np.errstate(invalid="ignore", divide="ignore"):
                return np.where(self.close_ok, np.log(self.ca / self.p0), np.nan)

        return self.get("x_close", f)

    @property
    def s_close(self) -> np.ndarray:
        """(T, N) the 60-session robust scale of ``x_close`` through d-1."""
        return self.get("s_close", lambda: robust_scale(self.x_close, 60, 40))

    # ---- opening-side fields
    @property
    def pm_p0(self) -> np.ndarray:
        """09:20-09:26 pre-market VWAP (known at 09:27), NaN under 500 shares."""
        pv = np.asarray(self.md.pm_vol)
        return self.get("pm_p0", lambda: np.where(pv >= 500, np.asarray(
            self.md.pm_vwap, dtype=np.float64), np.nan))  # fmt: skip

    @property
    def oa_ok(self) -> np.ndarray:
        return self.get("oa_ok", lambda: (np.asarray(self.ad.oa_ok) > 0) & np.isfinite(self.oa))

    @property
    def x_open(self) -> np.ndarray:
        def f():
            with np.errstate(invalid="ignore", divide="ignore"):
                return np.where(self.oa_ok, np.log(self.oa / self.pm_p0), np.nan)

        return self.get("x_open", f)

    @property
    def s_open(self) -> np.ndarray:
        return self.get("s_open", lambda: robust_scale(self.x_open, 60, 20))

    # ---- bars5-derived fields (VWAP exits, quote-calibrated half-spreads)
    def b5(self, key: str) -> np.ndarray:
        if key not in self._c:
            fp = self.root / f"b5_{key}.npy"
            if not fp.exists():
                build_b5(self)
            self._c[key] = np.load(fp)
        return self._c[key]

    def impact(self, cm: C.CostModel) -> np.ndarray:
        """(T, N) square-root impact (return units) with the 63-session volatility and 21-day
        ADV, both through d-1."""

        def f():
            adv = A._lag(A.ts_mean(np.asarray(self.ad.dv, dtype=np.float64), 21, 5))
            out = C.impact(self.v.sig_cc, adv, cm)
            return np.where(np.isfinite(out), out, 0.0)

        return self.get(f"impact{cm.impact_coef}_{cm.notional}", f)


def build_b5(ctx: Ctx) -> None:
    """From the 5-minute panel (2011-2019): per session and name the 09:35-10:00 VWAP
    (buckets 1-5), the 10:00-10:05 VWAP (bucket 6), and the quote-calibrated effective
    half-spread (``costs.calibrated``, without the daily panel: liquidity rank from
    ``View.dv_rank``) for the half hours 09:30, 10:00 and 15:30; SPY's two VWAPs."""
    from veyra.research.intraday import bars as B

    T, N = ctx.T, ctx.N
    pos = {int(c): i for i, c in enumerate(ctx.ad.pcol)}
    out = {k: np.full((T, N), np.nan, np.float32) for k in ("vw1", "vw6", "hs0", "hs1", "hs12")}
    spy = {k: np.full(T, np.nan) for k in ("vw1", "vw6")}
    rank = ctx.v.dv_rank
    prev = None
    for y in range(2011, 2020):
        b = B.load_year(y)
        rr = np.searchsorted(ctx.dates, b.dates)
        cc = np.array([pos.get(int(c), -1) if c >= 0 else -1 for c in b.col])
        m = cc >= 0
        vol = np.asarray(b.volume[:, 1:7, :], dtype=np.float64)
        vw = np.asarray(b.vwap[:, 1:7, :], dtype=np.float64)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            pv = np.nansum(np.where(vol[:, :5] > 0, vw[:, :5] * vol[:, :5], 0), axis=1)
            vw1 = pv / np.where(vol[:, :5].sum(1) > 0, vol[:, :5].sum(1), np.nan)
            vw6 = np.where(vol[:, 5] > 0, vw[:, 5], np.nan)
            hs = C.half_spread(b, prev).astype(np.float64)
            fb = np.nanmedian(np.where(hs > 0, hs, np.nan), axis=2)
            fb = np.where(np.isfinite(fb), fb, 5e-4)
            floor = C.tick_floor(b)
            floor = np.where(np.isfinite(floor) & (floor > 0), floor, np.nanmedian(floor))
            est = np.where(np.isfinite(hs) & (hs > 0), hs, fb[:, :, None])
            est = np.fmax(est, floor[:, None, :])
        rk = np.full((b.D, b.N), 10**6, np.float64)
        rk[:, m] = np.nan_to_num(rank[rr][:, cc[m]], nan=10**6)
        for key, h in (("hs0", 0), ("hs1", 1), ("hs12", 12)):
            q = C.calibrated(est[:, h, :], floor, rk.astype(np.int64), np.full(rk.shape, h))
            out[key][np.ix_(rr, cc[m])] = q[:, m]
        out["vw1"][np.ix_(rr, cc[m])] = vw1[:, m]
        out["vw6"][np.ix_(rr, cc[m])] = vw6[:, m]
        h = b.etf["SPY"]
        spy["vw1"][rr] = vw1[:, h]
        spy["vw6"][rr] = vw6[:, h]
        prev = b
        log.info("b5 %d", y)
    for k, x in out.items():
        np.save(ctx.root / f"b5_{k}.npy", x)
    for k, x in spy.items():
        np.save(ctx.root / f"b5_spy_{k}.npy", x)


# --------------------------------------------------------------------------- book evaluator

SPY_HALF_SPREAD = C.Q_ETF_FIXED["SPY"]


def book(ctx: Ctx, d: np.ndarray, j: np.ndarray, side: np.ndarray, ret: np.ndarray,
         hedge_ret: np.ndarray | None, cost_stock: np.ndarray, hedge_unit_cost: float,
         cap_dv: np.ndarray, label_row: np.ndarray, name: str, idea: str = "",
         params: dict | None = None, log_it: bool = True, cm: C.CostModel | None = None,
         extra: dict | None = None) -> E.Result:  # fmt: skip
    """Trade log -> ``events.Result``. ``d`` / ``j``: decision row and column; ``label_row``:
    the session the trade is booked to (the session its exit is in, as in ``auction``);
    ``ret``: the stock's return; ``hedge_ret``: SPY over the same holding (None: unhedged);
    ``cost_stock``: round-trip cost of the stock (return units); ``hedge_unit_cost``: the
    round-trip cost of one unit of SPY hedge, shared by the session's trades in proportion
    to the batch's net exposure; ``cap_dv``: the dollar volume the $25k is compared with."""
    cm = cm or C.CostModel()
    a0, a1 = P.WINDOWS["is"]
    lab = ctx.dates[label_row]
    keep = (lab >= np.datetime64(a0)) & (lab <= np.datetime64(a1)) & np.isfinite(ret)
    if hedge_ret is not None:
        keep &= np.isfinite(hedge_ret)
    d, j, side, ret, cost_stock, cap_dv, label_row = (x[keep] for x in (
        d, j, side, ret, cost_stock, cap_dv, label_row))  # fmt: skip
    extra = {k: np.asarray(x)[keep] for k, x in (extra or {}).items()}
    side = side.astype(np.float64)
    rh = hedge_ret[keep] if hedge_ret is not None else np.zeros(d.size)
    cost_h = np.zeros(d.size)
    if hedge_ret is not None and d.size:
        _, inv, cnt = np.unique(label_row, return_inverse=True, return_counts=True)
        net = np.bincount(inv, weights=side)
        cost_h = np.abs(net)[inv] / cnt[inv] * hedge_unit_cost
    gross = side * (ret - rh)
    tot = cost_stock + cost_h
    capped = ~(cm.notional <= cm.max_participation * np.nan_to_num(cap_dv))
    tl = pl.DataFrame({
        "session": ctx.dates[label_row], "dec": ctx.dates[d], "col": j.astype(np.int32),
        "side": side.astype(np.int8), "ret": ret, "hedge_ret": rh, "gross": gross, "cost": tot,
        "cost_hedge": cost_h, "net": gross - tot, "capped": capped,
        "dv_rank": ctx.v.dv_rank[d, j], **extra,
    }).sort("session")  # fmt: skip
    sess = ctx.dates[(ctx.dates >= np.datetime64(a0)) & (ctx.dates <= np.datetime64(a1))]
    spec = E.Spec(exit=str((params or {}).get("exit", "")), entry="auction",
                  hedge="SPY" if hedge_ret is not None else None, cost=cm)  # fmt: skip
    res = E.summarise(name, spec, tl, sess, 0)
    if log_it:
        E.log_run(res, FAMILY, idea or name, params or {})
    return res


def resummarise(ctx: Ctx, res: E.Result, mask: pl.Expr, name: str, hedge_unit_cost: float,
                log_it: bool = False, idea: str = "", params: dict | None = None) -> E.Result:
    """A subset of a book's trades, with the shared hedge cost recomputed for the subset."""
    tl = res.trades.filter(mask)
    if tl.height and (tl["hedge_ret"] != 0).any():
        net = tl.group_by("session").agg(pl.col("side").cast(pl.Float64).sum().alias("_net"),
                                         pl.len().alias("_cnt"))  # fmt: skip
        tl = tl.join(net, on="session").with_columns(
            (pl.col("cost") - pl.col("cost_hedge")).alias("_cs"),
            (pl.col("_net").abs() / pl.col("_cnt") * hedge_unit_cost).alias("cost_hedge"),
        ).with_columns((pl.col("_cs") + pl.col("cost_hedge")).alias("cost")).with_columns(
            (pl.col("gross") - pl.col("cost")).alias("net")).drop("_net", "_cnt", "_cs")
    a0, a1 = P.WINDOWS["is"]
    sess = ctx.dates[(ctx.dates >= np.datetime64(a0)) & (ctx.dates <= np.datetime64(a1))]
    out = E.summarise(name, res.spec, tl, sess, 0)
    if log_it:
        E.log_run(out, FAMILY, idea or name, params or {})
    return out


def liq_table(res: E.Result) -> pl.DataFrame:
    return A.by_liquidity(res)


# --------------------------------------------------------------------------- M1: LOC ladder


def loc_fills(ctx: Ctx, k: float) -> dict[str, np.ndarray]:
    """LOC ladder orders and fills for every member-session.

    **Decision time:** one minute before the listing exchange's cut-off (``cut - 1``): P0 is
    the last trade at the end of the minute starting ``cut - 2``; the scale uses sessions
    d-60 .. d-1. The fill is decided by session d's closing print (``auction_fill``).
    Excluded at the decision: non-members, early closes, other exchanges, an earnings release
    due before the next open (the calendar is public in advance), a Benzinga article in the 30
    minutes before the decision (checked by the caller with ``news_in_window``).

    Returns arrays over the filled orders: ``d``, ``j``, ``side`` (+1 buy, -1 sell), ``limit``,
    ``p0``, ``s``, ``z`` (the print's distance from P0 in scales)."""
    p0, s = ctx.p0, ctx.s_close
    ok = ctx.member & np.isfinite(p0) & np.isfinite(s) & (s > 0) & np.isfinite(ctx.cut)
    ok &= ~np.vstack([ctx.earn[1:], np.zeros((1, ctx.N), bool)])  # earnings tonight
    lb = np.where(ok, limit_price(p0, k, s, +1), np.nan)
    ls = np.where(ok, limit_price(p0, k, s, -1), np.nan)
    fb = auction_fill(lb, +1, np.where(ctx.close_ok, ctx.ca, np.nan)) & ok
    fs = auction_fill(ls, -1, np.where(ctx.close_ok, ctx.ca, np.nan)) & ok
    d, j = np.nonzero(fb | fs)
    side = np.where(fb[d, j], 1, -1).astype(np.int8)
    with np.errstate(invalid="ignore", divide="ignore"):
        z = np.log(ctx.ca[d, j] / p0[d, j]) / s[d, j]
    return {"d": d, "j": j, "side": side, "limit": np.where(side > 0, lb[d, j], ls[d, j]),
            "p0": p0[d, j], "s": s[d, j], "z": z}  # fmt: skip


def overnight_legs(ctx: Ctx, d: np.ndarray, j: np.ndarray, exit: str, cm: C.CostModel
                   ) -> tuple[np.ndarray, np.ndarray, np.ndarray, float, np.ndarray]:
    """For a position taken at the closing print of session d: (stock return, SPY return,
    stock round-trip cost, SPY unit round-trip cost, capacity dollar volume) to ``exit``:
    "moo" (next opening auction), "vwap" (next session's 09:35-10:00 VWAP) or "moc" (next
    close)."""
    v, ad = ctx.v, ctx.ad
    n = ctx.T
    d1 = np.minimum(d + 1, n - 1)
    valid = d + 1 < n
    with np.errstate(invalid="ignore", divide="ignore"):
        adj = ctx.close[d, j] / ctx.ca[d, j]  # panel close -> print (normally 1)
        ca_dv = np.asarray(ad.ca_vol, dtype=np.float64)[d, j] * ctx.ca[d, j]
        spy_c = ad.spy["close"]
        if exit == "moo":
            r = (1 + v.r_on[d1, j]) * adj - 1
            rh = ad.spy["oa"][d1] / spy_c[d] - 1
            cost = np.full(d.size, 2 * cm.auction_bps / 1e4)
            hcost = 2 * cm.auction_bps / 1e4
            o_dv = np.asarray(ad.oa_vol, dtype=np.float64)[d1, j] * ctx.oa[d1, j]
            cap = np.fmin(ca_dv, o_dv)
        elif exit == "vwap":
            r = (1 + v.r_on[d1, j]) * ctx.b5("vw1")[d1, j] / ctx.oa[d1, j] * adj - 1
            rh = ctx.b5("spy_vw1")[d1] / spy_c[d] - 1
            cost = (cm.auction_bps / 1e4 + ctx.b5("hs0")[d1, j] + ctx.impact(cm)[d1, j]
                    + cm.fee_bps / 1e4)  # fmt: skip
            hcost = cm.auction_bps / 1e4 + SPY_HALF_SPREAD + cm.fee_bps / 1e4
            cap = ca_dv
        elif exit == "moc":
            r = (1 + v.ret[d1, j]) * adj - 1
            rh = spy_c[d1] / spy_c[d] - 1
            cost = np.full(d.size, 2 * cm.auction_bps / 1e4)
            hcost = 2 * cm.auction_bps / 1e4
            c_dv = np.asarray(ad.ca_vol, dtype=np.float64)[d1, j] * ctx.close[d1, j]
            cap = np.fmin(ca_dv, c_dv)
        else:
            raise ValueError(exit)
    r = np.where(valid & ctx.member[d1, j] | valid, r, np.nan)
    return r, rh, cost.astype(np.float64), hcost, cap


def run_loc(ctx: Ctx, k: float = 2.0, exit: str = "moo", news: pl.DataFrame | None = None,
            cm: C.CostModel | None = None, name: str | None = None, log_it: bool = True,
            fills: dict | None = None) -> E.Result:  # fmt: skip
    """M1: the LOC ladder at ``k`` scales, held to ``exit``, SPY-hedged."""
    cm = cm or C.CostModel()
    f = fills or loc_fills(ctx, k)
    d, j = f["d"], f["j"]
    keep = np.ones(d.size, bool)
    if news is not None:
        dec = ctx.cut[d, j] - 1
        ev = pl.DataFrame({"security_id": np.asarray(ctx.ad.ids)[j],
                           "t_lo": _at(ctx.dates[d], dec - 30), "t_hi": _at(ctx.dates[d], dec)})
        keep &= ~news_in_window(ev, news).to_numpy()
    f = {key: x[keep] for key, x in f.items()}
    d, j = f["d"], f["j"]
    r, rh, cost, hcost, cap = overnight_legs(ctx, d, j, exit, cm)
    lab = np.minimum(d + 1, ctx.T - 1)
    lab = np.where(d + 1 < ctx.T, lab, ctx.T - 1)
    r = np.where(d + 1 < ctx.T, r, np.nan)
    nm = name or f"M1 LOC ladder k={k:g} exit={exit}"
    return book(ctx, d, j, f["side"], r, rh, cost, hcost, cap, lab, nm, "M1_loc_ladder",
                {"k": k, "exit": exit, "news_filter": news is not None,
                 "auction_bps": cm.auction_bps}, log_it, cm,
                extra={"z": f["z"], "lx": ctx.lx[d, j], "p0": f["p0"], "limit": f["limit"],
                       "s": f["s"]})  # fmt: skip


def spy_late_z(ctx: Ctx) -> np.ndarray:
    """(T,) SPY's move from one minute before the NYSE cut-off to its close, in 60-session
    robust scales (through d-1). Known after the close only: a diagnostic, not a signal."""
    with np.errstate(invalid="ignore", divide="ignore"):
        x = np.log(ctx.ad.spy["close"] / ctx.spy_p_at(NYSE, -2))
    s = robust_scale(x[:, None], 60, 40)[:, 0]
    return x / s


# --------------------------------------------------------------------------- M2: LOO ladder


def loo_fills(ctx: Ctx, k: float) -> dict[str, np.ndarray]:
    """LOO ladder orders and fills.

    **Decision time:** 09:27 of session d (the LOO cut-off is 09:28 on NYSE and Nasdaq): P0 is
    the 09:20-09:26 pre-market VWAP (bars starting before 09:27, at least 500 shares), the
    scale uses sessions d-60 .. d-1 (log(opening print / P0), at least 20 observations).
    Excluded: non-members, an earnings release since the previous close (``earn``), a Benzinga
    article from 20 minutes before the previous close to 09:25 (``nw_on``). Filled iff the
    opening print is at least a tick beyond the limit."""
    p0, s = ctx.pm_p0, ctx.s_open
    ok = ctx.member & np.isfinite(p0) & np.isfinite(s) & (s > 0) & ~ctx.earn & ~ctx.nw_on
    ok &= np.isin(ctx.lx, (NYSE, NASDAQ))
    px = np.where(ctx.oa_ok, ctx.oa, np.nan)
    lb = np.where(ok, limit_price(p0, k, s, +1), np.nan)
    ls = np.where(ok, limit_price(p0, k, s, -1), np.nan)
    fb = auction_fill(lb, +1, px) & ok
    fs = auction_fill(ls, -1, px) & ok
    d, j = np.nonzero(fb | fs)
    side = np.where(fb[d, j], 1, -1).astype(np.int8)
    with np.errstate(invalid="ignore", divide="ignore"):
        z = np.log(ctx.oa[d, j] / p0[d, j]) / s[d, j]
    return {"d": d, "j": j, "side": side, "p0": p0[d, j], "s": s[d, j], "z": z}


def run_loo(ctx: Ctx, k: float = 2.0, exit: str = "moc", cm: C.CostModel | None = None,
            subset: np.ndarray | None = None, name: str | None = None,
            log_it: bool = True) -> E.Result:  # fmt: skip
    """M2: the LOO ladder at ``k``, held from the opening print to ``exit`` ("moc" or "vwap6",
    the 10:00-10:05 VWAP), SPY-hedged (SPY from its opening print). ``subset``: an optional
    (T, N) bool mask of eligible name-sessions (e.g. third Fridays)."""
    cm = cm or C.CostModel()
    f = loo_fills(ctx, k)
    d, j = f["d"], f["j"]
    if subset is not None:
        m = subset[d, j]
        f = {key: x[m] for key, x in f.items()}
        d, j = f["d"], f["j"]
    ad = ctx.ad
    o_dv = np.asarray(ad.oa_vol, dtype=np.float64)[d, j] * ctx.oa[d, j]
    with np.errstate(invalid="ignore", divide="ignore"):
        if exit == "moc":
            r = ctx.close[d, j] / ctx.oa[d, j] - 1
            rh = ad.spy["close"][d] / ad.spy["oa"][d] - 1
            cost = np.full(d.size, 2 * cm.auction_bps / 1e4)
            hcost = 2 * cm.auction_bps / 1e4
            c_dv = np.asarray(ad.ca_vol, dtype=np.float64)[d, j] * ctx.close[d, j]
            cap = np.fmin(o_dv, c_dv)
        elif exit == "vwap6":
            r = ctx.b5("vw6")[d, j] / ctx.oa[d, j] - 1
            rh = ctx.b5("spy_vw6")[d] / ad.spy["oa"][d] - 1
            cost = (cm.auction_bps / 1e4 + ctx.b5("hs1")[d, j] + ctx.impact(cm)[d, j]
                    + cm.fee_bps / 1e4)  # fmt: skip
            hcost = cm.auction_bps / 1e4 + SPY_HALF_SPREAD + cm.fee_bps / 1e4
            cap = o_dv
        else:
            raise ValueError(exit)
    nm = name or f"M2 LOO ladder k={k:g} exit={exit}"
    return book(ctx, d, j, f["side"], r, rh, cost, hcost, cap, d, nm, "M2_loo_ladder",
                {"k": k, "exit": exit, "subset": subset is not None,
                 "auction_bps": cm.auction_bps}, log_it, cm,
                extra={"z": f["z"], "lx": ctx.lx[d, j], "s": f["s"]})  # fmt: skip


def third_fridays(dates: np.ndarray) -> np.ndarray:
    """(T,) monthly option expiry sessions (``eod.calendar_flags``)."""
    from veyra.research.intraday.alphas import eod

    cal = eod.calendar_flags(pl.Series(dates.astype("datetime64[D]").astype(object)))
    ex = set(cal.filter(pl.col("opex"))["session"].to_list())
    return np.array([d in ex for d in dates.astype(object)])


# --------------------------------------------------------------------------- M3: footprint


def footprint(ctx: Ctx) -> dict[str, np.ndarray]:
    """(T, N) fields of the imbalance-publication footprint.

    ``J``: the stock's log return over the minute starting at the publication t0 (= the
    cut-off minute; last trade at the end of minute t0 over the last trade at its start)
    minus beta x SPY's over the same minute (beta: 252 sessions through d-1); ``zJ``: J over
    its 60-session robust scale (through d-1); ``vr``: the minute's volume over its median at
    the same relative minute over sessions d-20 .. d-1. All are known at t0 + 1; trades start
    at t0 + 2 at the earliest."""

    def f():
        p1, p0 = ctx.p_at(0), ctx.p_at(-1)
        vol = ctx.v_at(0)
        spy_r = np.full((ctx.T, ctx.N), np.nan)
        for ex in (NYSE, NASDAQ):
            with np.errstate(invalid="ignore", divide="ignore"):
                rs = np.log(ctx.spy_p_at(ex, 0) / ctx.spy_p_at(ex, -1))
            spy_r = np.where(ctx.lx == ex, rs[:, None], spy_r)
        with np.errstate(invalid="ignore", divide="ignore"):
            J = np.log(p1 / p0) - np.nan_to_num(ctx.v.beta, nan=1.0) * spy_r
        traded = vol > 0
        J = np.where(traded & np.isfinite(ctx.cut), J, np.nan)
        s = robust_scale(J, 60, 40)
        med = rolling_median(np.where(np.isfinite(ctx.cut), vol, np.nan), 20, 10)
        with np.errstate(invalid="ignore", divide="ignore"):
            return {"J": J, "zJ": J / s, "vr": vol / med}

    return ctx.get("footprint", f)


def run_footprint(ctx: Ctx, leg: str = "B", zmin: float = 3.0, vmin: float = 3.0,
                  cm: C.CostModel | None = None, name: str | None = None,
                  log_it: bool = True, mask: np.ndarray | None = None) -> E.Result:  # fmt: skip
    """M3. Trigger: |zJ| >= ``zmin`` and ``vr`` >= ``vmin`` at a member on a normal session.

    - leg "B": fade (side -sign J) from the closing print to the next opening auction, SPY
      hedged; an imbalance-offsetting closing order (allowed after the cut-off).
    - leg "A": ride (side sign J) from the last trade at t0 + 2 (the end of the minute starting
      t0 + 1) to the closing print; entry pays the quote-calibrated 15:30-16:00 half-spread,
      impact and fees, exit 1 bp.
    - leg "B_moc": the fade from the print to the next close."""
    cm = cm or C.CostModel()
    fp = footprint(ctx)
    with np.errstate(invalid="ignore"):
        trig = ctx.member & (np.abs(fp["zJ"]) >= zmin) & (fp["vr"] >= vmin) & ctx.close_ok
    if mask is not None:
        trig &= mask
    d, j = np.nonzero(trig)
    sgn = np.sign(fp["J"][d, j]).astype(np.int8)
    if leg in ("B", "B_moc"):
        side = -sgn
        r, rh, cost, hcost, cap = overnight_legs(ctx, d, j, "moo" if leg == "B" else "moc", cm)
        lab = np.minimum(d + 1, ctx.T - 1)
        r = np.where(d + 1 < ctx.T, r, np.nan)
    elif leg == "A":
        side = sgn
        pe = ctx.p_at(1)[d, j]
        spy_e = np.full(d.size, np.nan)
        for ex in (NYSE, NASDAQ):
            m = ctx.lx[d, j] == ex
            spy_e[m] = ctx.spy_p_at(ex, 1)[d[m]]
        with np.errstate(invalid="ignore", divide="ignore"):
            r = ctx.ca[d, j] / pe - 1
            rh = ctx.ad.spy["close"][d] / spy_e - 1
        cost = (ctx.b5("hs12")[d, j] + ctx.impact(cm)[d, j] + cm.fee_bps / 1e4
                + cm.auction_bps / 1e4)  # fmt: skip
        hcost = SPY_HALF_SPREAD + cm.fee_bps / 1e4 + cm.auction_bps / 1e4
        cap = np.asarray(ctx.ad.ca_vol, dtype=np.float64)[d, j] * ctx.ca[d, j]
        lab = d
    else:
        raise ValueError(leg)
    nm = name or f"M3 footprint leg {leg} z>={zmin:g} vr>={vmin:g}"
    return book(ctx, d, j, side, r, rh, cost, hcost, cap, lab, nm, "M3_footprint",
                {"leg": leg, "zmin": zmin, "vmin": vmin, "masked": mask is not None,
                 "auction_bps": cm.auction_bps}, log_it, cm,
                extra={"z": fp["zJ"][d, j], "vr": fp["vr"][d, j], "lx": ctx.lx[d, j]})  # fmt: skip


# --------------------------------------------------------------------------- M4: delayed opens


def open_events(ctx: Ctx, news: pl.DataFrame, gmin: float = 1.0) -> pl.DataFrame:
    """NYSE-listed member-sessions with a residual opening gap of at least ``gmin`` overnight
    volatilities (opening print over the previous close, minus SPY's, over the 63-session
    overnight volatility through d-1), with the print minute, the entry (the volume-weighted
    average price of the two minutes starting print + 1 and print + 2) and the news state.

    **Decision time:** the end of the print minute + 1 (the gap and the print time are known
    at the print; entry trades start the minute after). News: Benzinga articles from 20
    minutes before the previous close to 09:25 (``nw_on``) or from 09:25 to the print."""
    v = ctx.v
    with np.errstate(invalid="ignore", divide="ignore"):
        g = (v.r_on - v.spy_on[:, None]) / v.sig_on
    ot = np.asarray(ctx.md.otime, dtype=np.float64)
    ok = ctx.member & (ctx.lx == NYSE) & ctx.oa_ok & np.isfinite(g) & (np.abs(g) >= gmin)
    ok &= np.isfinite(ot) & (ot >= OP0) & (ot < OP0 + NOP - 3)
    d, j = np.nonzero(ok)
    pm = np.floor(ot[d, j]).astype(np.int64)  # print minute
    i1 = pm - OP0 + 1
    o = np.asarray(ctx.md.o[d], dtype=np.float64)  # (n, N, 21) -> pick columns
    o = o[np.arange(d.size), j]
    ov = np.asarray(ctx.md.ov[d], dtype=np.float64)[np.arange(d.size), j]
    a = np.arange(d.size)
    p1, p2 = o[a, i1], o[a, i1 + 1]
    v1, v2 = ov[a, i1], ov[a, i1 + 1]
    with np.errstate(invalid="ignore", divide="ignore"):
        num = np.where(np.isfinite(p1) & (v1 > 0), p1 * v1, 0) + np.where(
            np.isfinite(p2) & (v2 > 0), p2 * v2, 0)  # fmt: skip
        den = np.where(np.isfinite(p1) & (v1 > 0), v1, 0) + np.where(
            np.isfinite(p2) & (v2 > 0), v2, 0)  # fmt: skip
        entry = np.where(den > 0, num / den, np.nan)
    so = ctx.md.spy["o"]
    with np.errstate(invalid="ignore"):
        spy_e = np.nanmean(np.stack([so[d, i1], so[d, i1 + 1]]), axis=0)
    ev = pl.DataFrame({
        "d": d, "j": j, "security_id": np.asarray(ctx.ad.ids)[j], "g": g[d, j],
        "otime": ot[d, j], "entry": entry, "spy_entry": spy_e,
        "t_lo": _at(ctx.dates[d], np.full(d.size, 9 * 60 + 25)),
        "t_hi": _at(ctx.dates[d], pm + 1),
    })  # fmt: skip
    late_news = news_in_window(ev, news).to_numpy()
    return ev.with_columns(
        pl.Series("news", ctx.nw_on[d, j] | late_news),
        pl.Series("earn", ctx.earn[d, j]),
        pl.Series("delayed", ot[d, j] >= 9 * 60 + 32),
        pl.Series("year", ctx.dates[d].astype("datetime64[Y]").astype(int) + 1970),
    )


def run_open_events(ctx: Ctx, ev: pl.DataFrame, mode: str, name: str,
                    cm: C.CostModel | None = None, log_it: bool = True,
                    params: dict | None = None) -> E.Result:  # fmt: skip
    """Trade the events from the entry (2-minute VWAP after the print) to the close, SPY
    hedged from the same two minutes; ``mode`` "fade" (side -sign g) or "follow". Entry pays
    the quote-calibrated 09:30-10:00 half-spread, impact and fees; exit 1 bp."""
    cm = cm or C.CostModel()
    d, j = ev["d"].to_numpy(), ev["j"].to_numpy()
    sgn = np.sign(ev["g"].to_numpy())
    side = (-sgn if mode == "fade" else sgn).astype(np.int8)
    with np.errstate(invalid="ignore", divide="ignore"):
        r = ctx.close[d, j] / ev["entry"].to_numpy() - 1
        rh = ctx.ad.spy["close"][d] / ev["spy_entry"].to_numpy() - 1
    cost = ctx.b5("hs0")[d, j] + ctx.impact(cm)[d, j] + cm.fee_bps / 1e4 + cm.auction_bps / 1e4
    hcost = SPY_HALF_SPREAD + cm.fee_bps / 1e4 + cm.auction_bps / 1e4
    cap = np.asarray(ctx.ad.ca_vol, dtype=np.float64)[d, j] * ctx.close[d, j]
    return book(ctx, d, j, side, r, rh, cost.astype(np.float64), hcost, cap, d, name,
                "M4_delayed_open", {"mode": mode, **(params or {})}, log_it, cm,
                extra={"g": ev["g"].to_numpy(), "otime": ev["otime"].to_numpy()})  # fmt: skip


GAP_BINS = (1.0, 1.5, 2.0, 3.0, 5.0, np.inf)


def matched_excess(delayed: E.Result, ontime: E.Result) -> dict:
    """Excess of the delayed-open trades over on-time opens matched on session, gap bin and
    side (falling back to year, gap bin and side): per trade, gross minus the mean gross of
    its matched controls; day-clustered t of the excess."""

    def prep(tl: pl.DataFrame) -> pl.DataFrame:
        return tl.with_columns(
            pl.col("g").abs().cut(list(GAP_BINS[1:-1]), labels=[str(i) for i in range(
                len(GAP_BINS) - 1)]).alias("bin"),  # fmt: skip
            pl.col("session").dt.year().alias("year"),
        )

    dl, on = prep(delayed.trades), prep(ontime.trades)
    m1 = on.group_by("session", "bin", "side").agg(pl.col("gross").mean().alias("c1"))
    m2 = on.group_by("year", "bin", "side").agg(pl.col("gross").mean().alias("c2"))
    x = dl.join(m1, on=["session", "bin", "side"], how="left").join(
        m2, on=["year", "bin", "side"], how="left")  # fmt: skip
    x = x.with_columns(pl.coalesce("c1", "c2").alias("ctrl")).with_columns(
        (pl.col("gross") - pl.col("ctrl")).alias("excess"))  # fmt: skip
    x = x.filter(pl.col("excess").is_finite())
    dm = x.group_by("session").agg(pl.col("excess").mean())["excess"].to_numpy()
    t = float(dm.mean() / (dm.std(ddof=1) / np.sqrt(dm.size))) if dm.size > 2 else float("nan")
    return {"n": x.height, "delayed_bps": float(x["gross"].mean() * 1e4),
            "control_bps": float(x["ctrl"].mean() * 1e4),
            "excess_bps": float(x["excess"].mean() * 1e4), "t_excess": t,
            "same_session_share": float(x["c1"].is_not_null().mean())}  # fmt: skip


# --------------------------------------------------------------------------- reporting


def by_year_table(res: E.Result) -> dict[int, float]:
    return dict(zip(res.by_year["year"].to_list(), res.by_year["gross_bps"].to_list(),
                    strict=True))  # fmt: skip


def calendar_split(ctx: Ctx, res: E.Result, col: str = "dec") -> pl.DataFrame:
    """Gross bp by special day (of the decision session): quad witching, monthly expiry, MSCI,
    Russell, other."""
    from veyra.research.intraday.alphas import eod

    cal = eod.calendar_flags(pl.Series(ctx.dates.astype(object))).with_columns(
        pl.col("session").cast(pl.Date))  # fmt: skip
    kind = (pl.when(pl.col("quad")).then(pl.lit("quad witching"))
            .when(pl.col("russell")).then(pl.lit("russell"))
            .when(pl.col("msci")).then(pl.lit("msci"))
            .when(pl.col("opex")).then(pl.lit("monthly expiry"))
            .otherwise(pl.lit("other")))  # fmt: skip
    tl = res.trades.with_columns(pl.col(col).cast(pl.Date).alias("_s")).join(
        cal.select(pl.col("session").alias("_s"), kind.alias("day")), on="_s", how="left")
    return tl.group_by("day").agg(pl.len().alias("n"), pl.col("session").n_unique().alias(
        "days"), (pl.col("gross").mean() * 1e4).alias("gross_bps")).sort("day")  # fmt: skip


def daily_corr(a: E.Result, b: E.Result) -> float:
    """Correlation of two books' daily gross P&L (sessions where either trades)."""
    x = a.daily.select("session", pl.col("gross").alias("a")).join(
        b.daily.select("session", pl.col("gross").alias("b")), on="session", how="inner")
    x = x.filter((pl.col("a") != 0) | (pl.col("b") != 0))
    if x.height < 10:
        return float("nan")
    return float(np.corrcoef(x["a"].to_numpy(), x["b"].to_numpy())[0, 1])


def name_overlap(a: E.Result, b: E.Result) -> float:
    """Share of ``a``'s trades whose (session, name) is also traded by ``b``."""
    ka = a.trades.select("session", "col")
    kb = b.trades.select("session", "col").unique()
    if not ka.height:
        return float("nan")
    return ka.join(kb, on=["session", "col"], how="inner").height / ka.height


def summary_row(res: E.Result) -> dict:
    s = res.summary
    return {"name": res.name, "trades_day": s["trades_per_day"], "gross": s["gross_bps"],
            "t": s["t_gross"], "cost": s["cost_bps"], "net": s["net_bps"], "hit": s["hit_rate"],
            "sh_g": s["sharpe_gross"], "sh_n": s["sharpe_net"],
            "yrs": int((res.by_year["gross_bps"] > 0).sum()), "top5": s["top5pct_days_share"],
            "capped": s["capped_share"]}  # fmt: skip


