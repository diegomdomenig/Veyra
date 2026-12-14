import sys
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import auction as A
v = A.View()
for k in ("composite_1pct", "tug_of_war_1pct", "earnings_gap_z4"):
    r = A.run_candidate(v, k)
    s = r.summary
    print(k, {x: round(s[x], 3) for x in ("n_trades", "trades_per_day", "gross_bps", "t_gross", "cost_bps", "net_bps")}, A.years_positive(r))
