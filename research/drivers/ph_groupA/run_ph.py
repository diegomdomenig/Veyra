"""One frozen PH run of a group-A book: python run_ph.py <key>  (a3 | a1 | a2 | a4 | n78).
Checks the log first, saves the code diff, runs window="ph" once, logs it once."""
import json
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
from veyra.research import ph  # noqa: E402
from veyra.research.intraday import ph_auction_books as PB  # noqa: E402

OUT = "C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/ph_groupA/"
key = sys.argv[1]
SPEC = {
    "a3": ("A3 auction composite B", "a3_composite_b", PB.a3, PB.A3_FROZEN, "auction",
           "composite_1pct", ["tug_of_war_1pct"]),
    "a1": ("A1 dividend pay date", "a1_dividend_pay_date", PB.a1, PB.A1_FROZEN, "r2_flows",
           "M13A_retail_q5_moc_moo_payday", []),
    "a2": ("A2 S&P 500 deletions into the close", "a2_sp500_deletions", PB.a2, PB.A2_FROZEN,
           "r2_flows", "M9a_delete_1530_moc", []),
    "a4": ("A4 LOO ladder", "a4_loo_ladder", PB.a4, PB.A4_FROZEN, "r2_auction_orders",
           "M2 LOO ladder k=2 exit=vwap6", []),
    "n78": ("N7 + N8 earnings gap at the auctions", "n7_n8_earnings_gap", PB.n7_n8,
            PB.N78_FROZEN, "auction / r2_earnings", None, []),
}
book, slug, fn, frozen, family, head, variants = SPEC[key]

ph.check_not_run(book)
commit = PB.save_code_diff(slug)
print("book", book, "commit", commit, flush=True)
t0 = time.time()
res = fn("ph", allow_ph=True, log=True)
out = {}
for i, (k, r) in enumerate(res.items()):
    out[k] = {"stats": PB.stats(r), "years": PB.year_stats(r),
              "summary": {a: b for a, b in r.summary.items() if not isinstance(b, (dict, list))}}
    r.trades.write_parquet(OUT + f"ph_{key}_trades{i}.parquet")
    s = out[k]["stats"]
    print(k, {x: round(float(y), 3) for x, y in s.items()}, flush=True)
    print("   ", {y: {a: round(float(b), 2) for a, b in d.items()} for y, d in out[k]["years"].items()},
          flush=True)
print("elapsed", round(time.time() - t0), "s", flush=True)


def g(k):
    s = out[k]["stats"]
    return {"bps": s["gross_bps"], "t": s["t"], "n": s["n"], "per_day": s["per_day"]}


def n(k):
    s = out[k]["stats"]
    return {"bps": s["net_bps"], "cost_bps": s["cost_bps"], "sharpe_net": s["sharpe_net"]}


def yr(k, y):
    d = out[k]["years"].get(y, {"n": 0, "gross_bps": float("nan"), "net_bps": float("nan"),
                                "t": float("nan")})
    return {"gross_bps": d["gross_bps"], "t": d["t"], "net_bps": d["net_bps"], "n": d["n"]}


def line(k):
    s = out[k]["stats"]
    y = out[k]["years"]
    yy = "; ".join(f"{a}: {b['gross_bps']:.1f} gross / {b['net_bps']:.1f} net, n {b['n']}"
                   for a, b in y.items())
    return (f"gross {s['gross_bps']:.1f} bp (t {s['t']:.1f}), net {s['net_bps']:.1f}, "
            f"n {s['n']} ({yy})")


if key == "n78":
    k7, k8 = "N7 earnings_gap_z4", "N8 c_tape30"
    gross = {f"N7_{a}": b for a, b in g(k7).items()} | {f"N8_{a}": b for a, b in g(k8).items()}
    net = {f"N7_{a}": b for a, b in n(k7).items()} | {f"N8_{a}": b for a, b in n(k8).items()}
    by_year = {y: {f"N7_{a}": b for a, b in yr(k7, y).items()}
               | {f"N8_{a}": b for a, b in yr(k8, y).items()} for y in (2020, 2021)}
    var = {"N7 parent (pre)": line(k7), "N8 >= 30 pre-open trades (post hoc)": line(k8)}
    note = ("N8's >= 30 cut was found post hoc in-sample; both run side by side. "
            "PH path table built from news.earnings_releases(2019-12-01..2021-12-31).")
else:
    gross, net = g(head), n(head)
    by_year = {y: yr(head, y) for y in (2020, 2021)}
    var = {"headline " + head: line(head)} | {v: line(v) for v in variants}
    note = ""
note = (note + " " if note else "") + (
    f"PH auction dataset data/research/intraday/ph/auction/v2 (rows 2018-01-02..2021-12-31); "
    f"code reports/pseudo_holdout/code/{slug}.diff")
ln = ph.log_ph_run(book, gross=gross, net=net, by_year=by_year, frozen=frozen, variants=var,
                   family=family, note=note)
print(ln, flush=True)
json.dump({"book": book, "commit": commit, "results": out}, open(OUT + f"ph_{key}.json", "w"),
          indent=1, default=float)
