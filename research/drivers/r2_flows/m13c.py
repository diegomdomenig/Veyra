import sys, json, numpy as np, polars as pl
sys.stdout.reconfigure(encoding="utf-8")
exec(open("C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/r2_flows/m13_setup.py").read())
s = e.filter(pl.Series(top_r))
rp = s["r_pay"].to_numpy(); c = s["col"].to_numpy()
divs = R.panel_slice(v, ("div",))["div"]
print("dividend recorded on pay date:", np.mean(np.nan_to_num(divs[rp, c]) > 0), " on the session before:", np.mean(np.nan_to_num(divs[rp-1, c]) > 0))
raw_on = v.oa[rp, c] / v.close[rp - 1, c] - 1
print("raw price overnight (no adjustments) mean bp: %.2f; r_on_a mean %.2f; spy_on %.2f" % (np.nanmean(raw_on)*1e4, np.nanmean(v.r_on[rp, c])*1e4, np.nanmean(v.spy_on[rp])*1e4))
dopen = np.asarray(v.ad.open)[rp, c]
print("daily open based: %.2f; oa_ok share %.3f" % (np.nanmean(dopen / v.close[rp-1, c] - 1)*1e4, np.nanmean(np.asarray(v.ad.oa_ok)[rp, c])))
# median and trimmed
x = (raw_on - v.spy_on[rp]) * 1e4
print("median %.2f, 5%% trimmed mean %.2f, hit %.3f" % (np.nanmedian(x), np.nanmean(np.clip(x, *np.nanpercentile(x, [5, 95]))), np.nanmean(x > 0)))
# by yield quintile among the selected, by liquidity
s = s.with_columns(pl.Series("x", x))
print(s.with_columns(pl.col("yld").qcut(4).alias("yq")).group_by("yq").agg(pl.len(), pl.col("x").mean()).sort("yq"))
print(s.group_by("frequency" if "frequency" in s.columns else pl.lit(1)).agg(pl.len(), pl.col("x").mean()))
