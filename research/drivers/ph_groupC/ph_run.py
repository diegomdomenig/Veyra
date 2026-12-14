"""ONE pseudo-holdout run of a group-C book. Usage: ph_run.py <book> (liq | spy | jc | n6)."""
import json, pickle, subprocess, sys, time, logging
from pathlib import Path
import polars as pl
from veyra import config
from veyra.research import panel as P, ph
from veyra.research.intraday import events as E, ph_other_books as B

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
OUT = Path(__file__).parent
BOOKS = {"liq": "L1_L2_liq_fades", "spy": "A6_A7_spy_momentum_close_seasonality",
         "jc": "N5_jc_confirmed_moc", "n6": "N6_earnings_open_book"}
which = sys.argv[1]
book = BOOKS[which]
ph.check_not_run(book)


def save_code(book):
    root = config.PROJECT_ROOT
    git = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True, cwd=root,
                                    encoding="utf-8", errors="replace").stdout
    diff = git("diff", "HEAD", "--", "src")
    unt = git("ls-files", "--others", "--exclude-standard", "--", "src").split()
    parts = [f"# code of the PH run of {book}; commit() = {ph.commit()}\n", diff]
    for f in unt:
        parts.append(f"\n# ---- untracked file {f}\n" + (root / f).read_text(encoding="utf-8"))
    d = config.REPORTS_DIR / "pseudo_holdout" / "code"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{book}.diff").write_text("".join(parts), encoding="utf-8")
    return ph.commit()


def yr(r):
    return B.by_year(r)


t0 = time.time()
p = P.cached()
if which in ("liq", "jc"):
    n, miss = B.jev_coverage("ph")
    assert n > 100000 and miss == 0, (n, miss)
    print("Jev coverage 2020-21:", n, "units, unscored", miss, flush=True)
if which == "jc":
    B.jc_event_log("ph", allow_ph=True, p=p)  # input build (J-C events, PH root)
if which == "n6":
    from veyra.research.intraday.alphas import news as N
    root = ph.cache_root(N.CACHE, "ph")
    if not (root / "opens_2021.parquet").exists():
        N.build(ph.years("ph"), root)  # input build (ix_news tables, PH root)

commit = save_code(book)
print("code identity", commit, flush=True)
res = {}
if which == "liq":
    res = B.liq_fades("ph", allow_ph=True, p=p)
    fam, frozen, head = "liq", B.LIQ, ["C2'", "C1'"]
elif which == "spy":
    res = {"A6": B.spy_momentum("ph", allow_ph=True), "A7": B.close_seasonality("ph", allow_ph=True, p=p)}
    fam, frozen, head = "eod", {"A6_spy_move": B.SPY_MOVE, **{f"A7_{k}": v for k, v in B.CS.items()}}, ["A6", "A7"]
elif which == "jc":
    r, c, t = B.jc_books("ph", allow_ph=True, p=p)
    t.write_parquet(ph.path("r2_sharpen", "i3_jc_close.parquet", mkdir=True))
    res = {"confirmed": c, "all": r}
    fam, frozen, head = "r2_sharpen", B.JC, ["confirmed", "all"]
elif which == "n6":
    res = {"N6": B.earnings_open("ph", allow_ph=True, log_runs=False, save=True)}
    fam, frozen, head = "news", B.OPEN_BOOK, ["N6"]

for k, r in res.items():
    E.log_run(r, fam, f"PH run of {book}", {"variant": k}, window="ph")
    r.trades.write_parquet(OUT / f"ph_{which}_{k.replace(chr(39), 'p')}.parquet")
rows = {k: B.row(r) for k, r in res.items()}
years = {k: yr(r) for k, r in res.items()}
pickle.dump({"rows": rows, "years": years, "commit": commit}, open(OUT / f"ph_{which}.pkl", "wb"))
tag = lambda k: k.replace("'", "p")
gross, net, by = {}, {}, {2020: {}, 2021: {}}
for k in res:
    s = rows[k]
    gross[f"{tag(k)}_bps"] = s["gross_bps"]; gross[f"{tag(k)}_t"] = s["t_gross"]; gross[f"{tag(k)}_n"] = s["n"]
    net[f"{tag(k)}_bps"] = s["net_bps"]
    for y in (2020, 2021):
        v = years[k].get(y, {})
        by[y][f"gross_{tag(k)}"] = v.get("gross_bps", float("nan"))
        by[y][f"t_{tag(k)}"] = v.get("t_gross", float("nan"))
        by[y][f"n_{tag(k)}"] = v.get("n", 0)
        by[y][f"net_{tag(k)}"] = v.get("net_bps", float("nan"))
note = "quote cost model; gross bp per trade at $25k"
if which in ("liq", "jc"):
    note += "; Jev (typesafe/jev-1.14, trained after 2021) may know 2020-21 outcomes: soft look-ahead"
line = ph.log_ph_run(book, gross=gross, net=net, by_year=by, frozen=frozen,
                     variants=[k for k in res if k not in head[:1]], family=fam, note=note)
print(json.dumps(rows, default=str), flush=True)
print(json.dumps({str(k): v for k, v in years.items()}, default=str), flush=True)
print("logged:", line[:200], flush=True)
print("done", round(time.time() - t0), "s", flush=True)
