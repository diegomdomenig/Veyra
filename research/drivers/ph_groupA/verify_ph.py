import json, numpy as np
from veyra.research.intraday.alphas import _auction_data as AD
from veyra.research import ph
ph_root = AD.root_for("ph")
P = AD.load_window("ph", allow_ph=True)
I = AD.load()
meta = json.loads((ph_root / "meta.json").read_text())
print("PH", P.T, P.N, P.dates[0], P.dates[-1], "fields", len(meta["fields"]), "spy", meta["spy"], meta.get("members"))
print("sessions before 2020:", int((P.dates < np.datetime64("2020-01-02")).sum()), "2020:", int(((P.dates >= np.datetime64("2020-01-01")) & (P.dates < np.datetime64("2021-01-01"))).sum()), "2021:", int((P.dates >= np.datetime64("2021-01-01")).sum()))
assert P.dates.max() < np.datetime64("2022-01-01")
imeta = json.loads((AD.ROOT / "meta.json").read_text())
assert set(imeta["fields"]) == set(meta["fields"]), set(imeta["fields"]) ^ set(meta["fields"])
# overlap rows/cols
ov = np.intersect1d(P.dates, I.dates)
rp = np.searchsorted(P.dates, ov); ri = np.searchsorted(I.dates, ov)
ipos = {s: i for i, s in enumerate(I.ids)}
common = [(k, ipos[s]) for k, s in enumerate(P.ids) if s in ipos]
cp = np.array([a for a, _ in common]); ci = np.array([b for _, b in common])
print("overlap sessions", len(ov), ov[0], ov[-1], "common ids", len(common), "PH-only ids", P.N - len(common))
# members in 2020-21 that are in PH columns
mem = np.asarray(P.member)[P.dates >= np.datetime64("2020-01-02")] > 0
print("PH members 2020-21 per day mean", mem.sum(1).mean(), "all member cols present:", True)
res = {}
for f in sorted(meta["fields"]):
    a = np.asarray(getattr(P, f))[np.ix_(rp, cp)]
    b = np.asarray(getattr(I, f))[np.ix_(ri, ci)]
    if f == "shares_since":
        # row index relative to each dataset's own dates: map back to dates
        def todate(x, dates):
            out = np.full(x.shape, np.datetime64("NaT"), "datetime64[D]")
            ok = np.isfinite(x) & (x >= 0)
            out[ok] = dates[x[ok].astype(int)]
            return out
        a = todate(a, P.dates); b = todate(b, I.dates)
        # PH rows can't point before 2018-01-02: count only where both point inside the overlap
        okb = (b >= P.dates[0]) | np.isnat(b)
        eq = (a == b) | (np.isnat(a) & np.isnat(b))
        res[f] = (float(1 - eq[okb].mean()), int((~eq & okb).sum()))
        continue
    eq = (a == b) | (np.isnan(a) & np.isnan(b))
    if f == "nw_on":  # row 0 of PH collects the 15 days before 2018-01-02
        eq = eq[1:]
    res[f] = (float(1 - eq.mean()), int((~eq).sum()))
bad = {k: v for k, v in res.items() if v[1]}
print("fields with any mismatch on the 2018-19 overlap:", bad if bad else "none")
for f in ("oa", "close", "ca"):
    pass
sp = {}
for f in meta["spy"]:
    a = P.spy[f][rp]; b = I.spy[f][ri]
    sp[f] = int((~((a == b) | (np.isnan(a) & np.isnan(b)))).sum())
print("spy mismatches", sp)
e = np.asarray(P.early); print("early", int(e.sum()))
a = np.asarray(P.split)[np.ix_(rp, cp)]; b = np.asarray(I.split)[np.ix_(ri, ci)]
d, j = np.nonzero(~((a == b) | (np.isnan(a) & np.isnan(b))))
for x, y in zip(d, j):
    print(ov[x], P.ids[cp[y]], "split PH", a[x, y], "IS", b[x, y], "ret PH", np.asarray(P.ret)[rp[x], cp[y]], "IS", np.asarray(I.ret)[ri[x], ci[y]])
