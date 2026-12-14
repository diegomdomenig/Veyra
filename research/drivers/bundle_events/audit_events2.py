"""Duplicate cells in the event-row scatters: news gap array and r2_flows bucket tables."""
import sys
sys.stdout.reconfigure(encoding="utf-8")
from datetime import date
import numpy as np, polars as pl
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import news as NW

tot_dup = tot_diff = 0
for y in range(2012, 2020):
    b = B.load_year(y)
    arts = NW.load_articles(date(y - 1, 12, 20), date(y, 12, 31))
    a = NW._articles_for(arts, b)
    intra = a.filter(pl.col("security_id").is_in(b.ids))
    day = intra["ny"].dt.date().to_numpy().astype("datetime64[D]")
    mod = (intra["ny"].dt.hour().cast(pl.Int32) * 60 + intra["ny"].dt.minute().cast(pl.Int32)).to_numpy()
    di, k = NW.place(day, mod, b.dates, b.early)
    pos = {s: i for i, s in enumerate(b.ids)}
    jj = np.array([pos[s] for s in intra["security_id"].to_list()], dtype=np.int64)
    ok = (di < b.D) & (k >= 0)
    g_art = intra["gap_days"].to_numpy()
    # old
    gap = np.full((b.D, B.NB, b.N), np.nan, np.float32)
    order = np.argsort(intra["ny"].to_numpy())[::-1]
    sel = order[ok[order]]
    gap[di[sel], k[sel], jj[sel]] = g_art[sel]
    # explicit: earliest publication per cell (stable sort; ties by row order)
    o2 = np.argsort(intra["ny"].to_numpy(), kind="stable")
    s2 = o2[ok[o2]]
    flat = np.ravel_multi_index((di[s2], k[s2], jj[s2]), gap.shape)
    _, first = np.unique(flat, return_index=True)
    new = np.full_like(gap, np.nan)
    new[di[s2][first], k[s2][first], jj[s2][first]] = g_art[s2][first]
    ndup = s2.size - first.size
    fl_old = np.ravel_multi_index((di[sel], k[sel], jj[sel]), gap.shape)
    _, lastr = np.unique(fl_old[::-1], return_index=True)
    lw = sel[::-1][lastr]
    exp_last = np.full_like(gap, np.nan)
    exp_last[di[lw], k[lw], jj[lw]] = g_art[lw]
    nlast = int((~((gap == exp_last) | (np.isnan(gap) & np.isnan(exp_last)))).sum())
    print("   numpy vs explicit last-write:", nlast)
    diff = int((~((gap == new) | (np.isnan(gap) & np.isnan(new)))).sum())
    # ties in publication time inside a cell with different gap values
    print(y, "articles in session buckets", s2.size, "duplicate cells", ndup, "cells differing", diff)
    tot_dup += ndup; tot_diff += diff
print("total dup", tot_dup, "differing", tot_diff)
