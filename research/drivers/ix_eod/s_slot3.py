from ana import *
t = pl.read_parquet(f"{OUT}/slot12_trades.parquet"); d = pl.read_parquet(f"{OUT}/slot_base_daily.parquet")
base = E.Result("slot12", E.Spec(exit=6), t, d, {}, None)
A = pl.col("amu") >= t["amu"].quantile(.6); P_ = pl.col("pos_a") >= 0.15; Pp = pl.col("pos_a") >= 0.2
M5 = pl.col("mu5_a") > 0; EO = pl.col("eod_a") > 0; L01 = pl.col("liq") <= 1; L012 = pl.col("liq") <= 2
combos = {
 "pos20": Pp, "pos20_amu60": Pp & A, "pos15_mu5": P_ & M5, "pos20_mu5": Pp & M5,
 "pos20_eod": Pp & EO, "pos20_mu5_eod": Pp & M5 & EO, "pos15_mu5_eod": P_ & M5 & EO,
 "pos20_L01": Pp & L01, "pos20_mu5_L012": Pp & M5 & L012, "pos20_mu5_eod_L012": Pp & M5 & EO & L012,
 "pos15_mu5_eod_L01": P_ & M5 & EO & L01, "pos20_mu5_eod_amu60": Pp & M5 & EO & A,
}
for k, m in combos.items():
    r = res(base, t.select(m.fill_null(False)).to_series(), f"slot12_{k}", "slot12_combo", {"combo": k})
    print(row(r)); print("    ", years(r)); print("    ", liq(r))
