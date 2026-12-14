import json, polars as pl
from veyra import config
from veyra.research.intraday.alphas import r2_edgar as X
cx = X.Ctx()
s = pl.read_parquet(config.DATA_DIR / "clean" / "sec" / "stakes_filings.parquet").filter(
    (pl.col("schedule") == "13G") & ~pl.col("amendment") & pl.col("accepted").is_not_null())
passive = r"(?i)vanguard|blackrock|state street|fidelity|fmr|capital research|capital world|capital group|t\. ?rowe|wellington|dimensional|invesco|northern trust|geode|jpmorgan|morgan stanley|goldman|bank of america|wells fargo|ubs|credit suisse|deutsche|barclays|franklin|price associates|norges|bank of new york|ameriprise|columbia|janus|massachusetts financial|mfs|principal|prudential|metlife|legg mason|schwab|nuveen|tiaa|alliance|lord abbett|neuberger|putnam|eaton vance|federated|american century"
s = s.filter(pl.col("person_types").list.contains("IA") & ~pl.col("filer_name").fill_null("").str.contains(passive))
ev = s.select("security_id", pl.col("subject_cik").alias("cik"), "accn", pl.col("accepted").alias("ts"), pl.lit(1, pl.Int8).alias("side"))
ev = cx.one_per_company(cx.place(ev).filter(pl.col("member") & (pl.col("ts").dt.year() <= 2019)))
on = ev.filter(pl.col("kind") == X.OVERNIGHT)
print(ev.group_by("kind").agg(pl.len()))
rows = []
for k in (0, 3):
    r = X.eval_overnight(cx, cx.to_signal(on), f"I12 new 13G active IA MOO->MOC+{k}", "I12 activist ladder overnight", {"variant": "13G active"}, k=k)
    row = X.report_row(r); row["byyear"] = X.by_year(r); row["liq"] = X.by_liq(r)
    if k == 0: row["pre"] = X.pre_move(cx, on)
    rows.append(row); print(r, row.get("pre"))
json.dump(rows, open(X.OUT / "i12_13g.json", "w"), default=str, indent=1)
