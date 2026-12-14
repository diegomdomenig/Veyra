import sys, polars as pl
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
from veyra.clean import prices
raw = pl.read_parquet("data/raw/dividends.parquet").with_columns([pl.col(c).str.to_date(strict=False) for c in ("ex_dividend_date", "pay_date", "declaration_date", "record_date")])
raw = raw.filter(pl.col("ex_dividend_date").is_between(date(2011, 6, 1), date(2019, 12, 31)))
print(raw.height, raw.select(pl.col("pay_date").is_null().mean(), pl.col("declaration_date").is_null().mean()))
print(raw["distribution_type"].value_counts(), raw["frequency"].value_counts())
cb = prices.scan().filter(pl.col("date").is_between(date(2011, 6, 1), date(2019, 12, 31)), pl.col("dividend") > 0).select("date", "security_id", "ticker", "dividend", "close").collect()
print(cb.height)
j = cb.join(raw.select("ticker", pl.col("ex_dividend_date").alias("date"), "cash_amount", "pay_date", "declaration_date", "distribution_type", "frequency"), on=["ticker", "date"], how="left")
print(j.select(pl.col("pay_date").is_not_null().mean(), ((pl.col("cash_amount") - pl.col("dividend")).abs() < 1e-3).mean()))
print(j.filter(pl.col("pay_date").is_not_null()).select(((pl.col("pay_date") - pl.col("date")).dt.total_days()).quantile(0.5), ((pl.col("date") - pl.col("declaration_date")).dt.total_days()).quantile(0.05), (pl.col("declaration_date")>=pl.col("date")).mean()))
