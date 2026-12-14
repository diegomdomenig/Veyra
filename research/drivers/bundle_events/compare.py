import json, sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import numpy as np, polars as pl
R = Path("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/bundle_events")
pairs = [("c1_bar", "c1_bar"), ("c1_quote", "c1_quote"), ("eob_close_bar", "eob_close_bar"),
         ("i11_insession", "i11_insession"), ("c1_bar", "c1_bar_eventsrun"), ("c1_bar", "c1_var_m1"),
         ("c1_h6", "c1_var_h6")]
for a, b in pairs:
    fa, fb = R / "before" / f"{a}.parquet", R / "after" / f"{b}.parquet"
    if a == "c1_h6":
        fa = R / "after" / "c1_h6.parquet"
    if not (fa.exists() and fb.exists()):
        print(a, b, "missing"); continue
    ta, tb = pl.read_parquet(fa), pl.read_parquet(fb)
    cols = [c for c in ta.columns if c in tb.columns]
    same_rows = ta.height == tb.height
    eq = same_rows and all(ta[c].equals(tb[c]) for c in cols)
    diffs = {c: float(np.nanmax(np.abs(ta[c].to_numpy() - tb[c].to_numpy()))) for c in cols
             if same_rows and ta[c].dtype.is_float()} if same_rows else {}
    print(f"{a} vs {b}: rows {ta.height}/{tb.height}, shared cols identical: {eq}, max abs float diff: {max(diffs.values()) if diffs else None}")
    ja = json.loads((fa.with_suffix(".json")).read_text()); jb = json.loads(fb.with_suffix(".json").read_text())
    keys = ["n_trades", "gross_bps", "cost_bps", "net_bps", "t_gross", "sharpe_gross", "sharpe_net", "hit_rate", "capped_share", "dropped"]
    bad = {k: (ja[k], jb[k]) for k in keys if ja.get(k) != jb.get(k)}
    print("   summary keys differing:", bad or "none", "| new:", {k: round(jb[k], 3) for k in ("gross_bps_day", "net_bps_day") if k in jb}, "flip", jb.get("sign_flip"))
