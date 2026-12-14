from veyra.research.intraday import ph_news as N
r = N.n3("is")
for k, v in r.items():
    print(k, N.stats(v), {y: round(s["gross_bps"]) for y, s in N.year_stats(v).items()})
