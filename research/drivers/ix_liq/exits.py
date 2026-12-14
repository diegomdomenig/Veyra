"""Exit horizon and stop / take-profit on stored paths (SPY-hedged, beta 1, VWAP fills)."""
from common import *
ev, PC, PV = load_moves(paths=True)
etf = {}
for y in range(2012, 2020):
    z = np.load(CACHE / f"etf_{y}.npz")
    for kk in ("close", "vwap", "dates"):
        etf.setdefault(kk, []).append(z[kk])
    etf["tickers"] = list(z["tickers"])
etf = {k: (np.concatenate(v) if k != "tickers" else v) for k, v in etf.items()}
R = ev.filter((pl.col("rec") | pl.col("cal")) & NONEWS)
c = pl.col
sets = {
  "C1 tot>=2&ret1>0&ret5>0": (c("tot_s") >= 2) & (c("ret1_zs") > 0) & (c("ret5_zs") > 0),
  "B cal no-news": c("cal"),
  "tot>=3&ret1>0": (c("tot_s") >= 3) & (c("ret1_zs") > 0),
}
for lab, f in sets.items():
    sub = liq.first_per_session(R.filter(f))
    rows_idx = sub["row"].to_numpy()
    pc, pv = PC[rows_idx], PV[rows_idx]
    hc, hv = liq.hedge_paths(sub, etf)
    side = sub["side"].to_numpy()
    move = sub["ab3"].abs().to_numpy()
    cost_i = sub["c_h12"].to_numpy()  # intraday round trip (approx. for any intraday exit)
    out = []
    # horizon: per trade and per hour held
    for h in (1, 3, 6, 12, 24, 36, 48):
        g, hz = liq.path_exit(pc, pv, side, hc, hv, h)
        m = np.isfinite(g)
        out.append({"exit": f"h{h}", "n": int(m.sum()), "gross": np.nanmean(g) * 1e4, "hold_h": np.mean(hz[m]) / 12,
                    "bp_per_hour": np.nanmean(g) * 1e4 / (h / 12), "net": np.nanmean(g - cost_i) * 1e4})
    gc = sub["g_close"].to_numpy()
    hold = (77 - sub["bucket"].to_numpy()) / 12
    out.append({"exit": "close", "n": int(np.isfinite(gc).sum()), "gross": np.nanmean(gc) * 1e4, "hold_h": hold.mean(), "bp_per_hour": np.nanmean(gc) * 1e4 / hold.mean(), "net": np.nanmean(gc - sub["c_close"].to_numpy()) * 1e4})
    # stop / target to the close (last bucket's VWAP when the trade is not stopped: horizon 77)
    for stop in (None, 1.0, 2.0):
        for tgt in (None, 0.5, 1.0):
            if stop is None and tgt is None:
                continue
            g, hz = liq.path_exit(pc, pv, side, hc, hv, 77, None if stop is None else 1, None if tgt is None else tgt * move)
            if stop is not None:  # stop in units of the move size
                g, hz = liq.path_exit(pc, pv, side, hc, hv, 77, None, None if tgt is None else tgt * move) if False else (g, hz)
            # re-run properly with a per-trade stop: implement via scaled marks
            s = side.astype(float)[:, None]
            mark = s * (pc - hc)
            fill = s * (pv - hv)
            trig = np.zeros(mark.shape, bool)
            if stop is not None:
                trig |= mark <= -(stop * move)[:, None]
            if tgt is not None:
                trig |= mark >= (tgt * move)[:, None]
            last = np.where(np.isfinite(fill), np.arange(78)[None, :], -1).max(1)
            trig &= np.arange(78)[None, :] < last[:, None]
            first = np.where(trig.any(1), trig.argmax(1) + 1, last)
            ex_early = trig.any(1)
            gg = np.where(ex_early, fill[np.arange(len(first)), first], gc)
            cc = np.where(ex_early, cost_i, sub["c_close"].to_numpy())
            out.append({"exit": f"close, stop {stop}x move, target {tgt}x move", "n": int(np.isfinite(gg).sum()), "gross": np.nanmean(gg) * 1e4,
                        "hold_h": np.mean(np.where(ex_early, first, 77 - sub['bucket'].to_numpy()) / 12), "bp_per_hour": np.nan, "net": np.nanmean(gg - cc) * 1e4,
                        "frac_early": ex_early.mean()})
    print(f"\n== {lab}: n {sub.height}"); show(out)
    from veyra.research.intraday import events as E
    E_log = liq.evaluate  # trials logged once per exit variant (approximate costs)
    for o in out:
        E.log_run(E.Result(f"{lab} exit {o['exit']}", E.Spec(), pl.DataFrame(), pl.DataFrame(), {"name": f"{lab} exit {o['exit']}", "n_trades": o["n"], "gross_bps": o["gross"], "net_bps": o["net"]}, pl.DataFrame()), "liq", "exit horizon / stop / target study on stored paths", {"set": lab, "exit": o["exit"]})
