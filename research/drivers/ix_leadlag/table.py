import sys, pickle
import polars as pl
pl.Config.set_tbl_rows(50); pl.Config.set_tbl_width_chars(220); pl.Config.set_tbl_cols(20)
for f in sys.argv[1:]:
    d = pickle.load(open(f, "rb"))
    for n, x in d.items():
        s = x["summary"]; by = x["by_year"]
        pos = int((by["gross_bps"] > 0).sum())
        print(f"| {n} | {s['trades_per_day']:.2f} | {s['gross_bps']:.2f} | {s['t_gross']:.1f} | {s['hit_rate']:.3f} | {s['cost_bps']:.2f} | {s['net_bps']:.2f} | {s['sharpe_gross']:.2f} | {s['sharpe_net']:.2f} | {pos}/{by.height} | {s['top5pct_days_share']:.2f} | {s['capped_share']:.3f} | {s['n_trades']} |")
        print("   years:", " ".join(f"{y}:{g:.1f}" for y, g in zip(by["year"], by["gross_bps"])))
        if "-v" in sys.argv[0:1] or True:
            print("   liq:", " ".join(f"{a}:{g:.1f}(t{t:.1f},n{n_})" for a, g, t, n_ in zip(x["liq"]["liq"], x["liq"]["gross_bp"], x["liq"]["t"], x["liq"]["n"])))
            print("   tod:", " ".join(f"{a}:{g:.1f}(t{t:.1f},n{n_})" for a, g, t, n_ in zip(x["tod"]["tod"], x["tod"]["gross_bp"], x["tod"]["t"], x["tod"]["n"])))
