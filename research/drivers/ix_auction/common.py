import warnings
warnings.simplefilter("ignore")
import numpy as np
from veyra.research.intraday.alphas import auction as A

HDR = "| name | trades/day | gross bp | t | hit | cost | net bp | Sh gross | Sh net | yrs+ | top5% | capped |"

def row(r):
    s = r.summary
    return (f"| {s['name']} | {s['trades_per_day']:.1f} | {s['gross_bps']:.2f} | {s['t_gross']:.1f} | "
            f"{s['hit_rate']:.3f} | {s['cost_bps']:.2f} | {s['net_bps']:.2f} | {s['sharpe_gross']:.2f} | "
            f"{s['sharpe_net']:.2f} | {A.years_positive(r)} | {s['top5pct_days_share']:.2f} | {s['capped_share']:.3f} |")

def yrs(r):
    return " ".join(f"{y}:{g:.1f}" for y, g in zip(r.by_year['year'], r.by_year['gross_bps']))

def ev(v, sig, leg, name, idea, params=None, hedge=True, show_years=False, liq=False):
    r = A.evaluate(v, sig, leg, name, idea, params, hedge=hedge)
    print(row(r), flush=True)
    if show_years:
        print("    years:", yrs(r))
    if liq:
        print("    liq:", A.by_liquidity(r).rows())
    return r
