import sys, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.research.intraday.alphas import r2_flows as R
LEV = {"IWM": {"TNA": 3, "TZA": -3, "UWM": 2, "TWM": -2, "URTY": 3, "SRTY": -3, "RWM": -1},
       "QQQ": {"TQQQ": 3, "SQQQ": -3, "QLD": 2, "QID": -2, "PSQ": -1},
       "SPY": {"SPXL": 3, "SPXS": -3, "UPRO": 3, "SPXU": -3, "SSO": 2, "SDS": -2, "SH": -1},
       "XLF": {"FAS": 3, "FAZ": -3, "UYG": 2, "SKF": -2},
       "XLE": {"ERX": 3, "ERY": -3, "DIG": 2, "DUG": -2},
       "GDX": {"NUGT": 3, "DUST": -3},
       "XBI": {"LABU": 3, "LABD": -3},
       "SMH": {"SOXL": 3, "SOXS": -3, "USD": 2, "SSG": -2},
       "XOP": {"GUSH": 3, "DRIP": -3},
       "KRE": {"DPST": 3},
       "XLK": {"TECL": 3, "TECS": -3, "ROM": 2, "REW": -2}}
tick = [t for m in LEV.values() for t in m]
df = R._clean_daily(tick, date(2010, 6, 1))
print(df.group_by("ticker").agg(pl.col("date").min().alias("d0"), pl.col("date").max().alias("d1"), pl.col("security_id").n_unique().alias("nid"), pl.col("security_id").first(), (pl.col("dollar_volume").median()/1e6).alias("dv_m"), pl.col("close").median()).sort("ticker"))
