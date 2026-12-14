import pickle, numpy as np, polars as pl
from pathlib import Path
from veyra.research.intraday import events as E, costs as C
from veyra.research.intraday.alphas import r2_sharpen as R, auction as AU, liq
pl.Config(tbl_rows=60, tbl_cols=30, tbl_width_chars=250)
CACHE = Path(r"C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\cache")
SESS = liq.sessions(CACHE)
v = AU.View(); ad = v.ad
e2e = pickle.load(open(R.ROOT / "i4_e2e.pkl", "rb"))
spec = E.Spec(exit="close", cost=C.CostModel(spread_model="quote"))
dts = v.dates.astype("datetime64[D]"); spyc = ad.spy["close"]
rows, logs, grow = [], {}, []
refs = pickle.load(open("refs.pkl", "rb"))
for base, lab in (("C1 (liq) close, quote costs", "liq"), ("C1 Jev no-news (a2) + no 8-K, close, quote costs", "I4")):
    t = e2e[base][2].with_columns(pl.col("session").cast(pl.Date))
    t = R.attach(t, v, {"sig": v.sig_cc, "dv_rank": v.dv_rank})
    for c2 in (False, True):
        s = t.filter(pl.col("sig") >= 0.018) if c2 else t
        nm = base.replace("C1", "C2") if c2 else base
        if c2:
            r = R.summarise(nm + " (C1 log, sigma>=1.8%)", s, SESS, spec, idea="I4 end-to-end (quote costs)", params={"min_sd": 0.018, "from": base})
        else:
            r = E.summarise(nm, spec, s, SESS, 0)
        rows.append(R.row(r, nm)); logs[nm] = s
        # M31 gates on the shadow (ungated) book
        b5 = R.trailing_book(s, SESS, 5)
        di = np.searchsorted(dts, b5["session"].to_numpy().astype("datetime64[D]"))
        b5 = b5.with_columns(pl.Series("spy5", spyc[di - 1] / spyc[di - 6] - 1))
        g = R.trigger_count(s.join(b5, on="session", how="left")).with_columns(pl.col("session").dt.year().alias("year"))
        fit = g.filter(pl.col("year") <= 2015)
        for gate in ("book5", "spy5", "trig"):
            med = fit[gate].median()
            for half, hm in (("fit 2012-15", pl.col("year") <= 2015), ("confirm 2016-19", pl.col("year") >= 2016)):
                grow.append({"book": nm, "gate": gate, "median": round(med, 5), "half": half, **R.spread_test(g.filter(hm), pl.col(gate) > med)})
            if gate in ("book5", "trig"):
                k = g.filter(pl.col(gate) > med)
                r = R.summarise(f"{nm} gated {gate} > 2012-15 median", k, SESS, spec, idea="M31 capital-state gating (end-to-end, quote costs)", params={"gate": gate, "median": med})
                rows.append(R.row(r)); logs[r.name] = k
                k2 = k.filter(pl.col("year") >= 2016)
                rows.append(R.row(E.summarise(r.name + " [2016-19 only]", spec, k2, SESS[SESS >= np.datetime64("2016-01-01")], 0)))
        rows.append(R.row(E.summarise(nm + " [2016-19 only]", spec, s.filter(pl.col("session").dt.year() >= 2016), SESS[SESS >= np.datetime64("2016-01-01")], 0)))
print(pl.DataFrame(rows))
print(pl.DataFrame(grow))
for k in ("C1 Jev no-news (a2) + no 8-K, close, quote costs", "C2 Jev no-news (a2) + no 8-K, close, quote costs"):
    t = logs[k]
    print(k); print(R.group_t(t.with_columns(R.liq_label().alias("liq")), "liq"))
    print({n: R.overlap(t.with_columns(pl.col("side").cast(pl.Int8)), o) for n, o in refs.items()})
pickle.dump(logs, open("m31_logs.pkl", "wb"))
