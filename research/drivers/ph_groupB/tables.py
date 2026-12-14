import json, sys, math
S = sys.argv[1]
IS = {  # name: (gross, t, n, net, per_day) in-sample, reproduced
 "I11 all MOO->MOC+0": (37.82, 6.87, 2483, 33.82, 1.23), "I11 all MOO->MOC+1": (44.24, 5.91, 2482, 40.24, 1.23),
 "I11 all MOO->MOC+3": (62.17, 5.15, 2481, 58.17, 1.23), "I11 drop2s MOO->MOC+0": (56.58, 3.53, 243, 52.58, 0.12),
 "I11 drop2s MOO->MOC+1": (56.84, 2.60, 243, 52.84, 0.12), "I11 drop2s MOO->MOC+3": (27.60, 1.37, 243, 23.60, 0.12),
 "I11 first2y MOO->MOC+0": (61.56, 4.69, 285, 57.56, 0.14), "I11 first2y MOO->MOC+1": (77.29, 4.50, 285, 73.29, 0.14),
 "I11 first2y MOO->MOC+3": (83.03, 3.63, 284, 79.03, 0.14),
 "I11 all +1min->close": (36.04, 6.31, 640, 25.41, 0.32), "I11 first2y +1min->close": (42.59, 3.80, 86, 32.91, 0.04),
 "I11 all +5min->close": (30.96, 5.89, 639, 20.39, 0.32), "I11 all +15min->close": (22.46, 4.98, 640, 11.94, 0.32),
 "I1 z2 MOO-MOC": (30.00, 2.36, 3093, 26.82, 1.54), "I1 z3 MOO-MOC": (47.27, 2.99, 2099, 43.94, 1.04),
 "J-B 09:35 reference (gap z>2)": (25.89, 3.40, 4144, 13.25, 2.06),
 "i16_call": (51.93, 3.04, 867, 48.49, 0.43), "i18_untyped": (13.30, 11.22, 52855, 10.59, 26.27),
 "I14 all convertibles short MOO->MOC": (51.11, 3.23, 400, 47.11, 0.20),
 "I14 all convertibles reversal buy MOC d -> MOC d+5": (27.05, 0.96, 400, 23.05, 0.20),
 "I14 size>=3% no buyback short MOO->MOC": (55.25, 2.03, 166, 51.25, 0.08),
 "I14 size>=3% no buyback reversal buy MOC d -> MOC d+5": (27.73, 0.45, 166, 23.73, 0.08),
}
def reading(ph, is_):
    if ph is None or (isinstance(ph, float) and math.isnan(ph)): return "n/a"
    return "held up" if ph >= is_ / 2 else ("faded" if ph > 0 else "flipped")
def f(x, d=1):
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.{d}f}"
for b in sys.argv[2:]:
    J = json.load(open(f"{S}/ph_{b}.json"))
    print(f"\n### {J['book']}  (commit {J['commit']})\n")
    print("| variant | IS gross bp (t) | IS n / per day | **PH gross bp (t)** | PH n / per day | PH net bp | 2020 gross (t) n | 2021 gross (t) n | 2020 / 2021 net | reading |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in J["rows"]:
        i = IS[r["name"]]
        print(f"| {r['name']} | {i[0]:.1f} ({i[1]:.2f}) | {i[2]} / {i[4]:.2f} | **{f(r['gross_bps'])} ({f(r['t'],2)})** | {r['n']} / {r['per_day']:.2f} | {f(r['net_bps'])} | "
              f"{f(r.get('gross_bps_2020'))} ({f(r.get('t_2020'),2)}) {r.get('n_2020',0)} | {f(r.get('gross_bps_2021'))} ({f(r.get('t_2021'),2)}) {r.get('n_2021',0)} | "
              f"{f(r.get('net_bps_2020'))} / {f(r.get('net_bps_2021'))} | {reading(r['gross_bps'], i[0])} |")
