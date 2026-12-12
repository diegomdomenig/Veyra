# Relationship alphas: fundamental and debt-structure similarity (area `fund`)

Module: `src/veyra/research/alphas/rx/fund.py` (alphas), `rx/_fund_build.py` (graph builders).
In-sample only (2012-01-03..2019-12-31). Screens are logged in `data/research/screens.parquet`
with `area = "fund"`.

## 1. Relationships built

All graphs are kNN graphs in a standardised feature space, rebuilt every 21 sessions with
`relations.from_rows` from data known at the rebuild session t. Each feature is ranked across
the session's members into [-0.5, 0.5], a missing feature is set to the median (0), and a name
needs at least 60% of the features to get edges. Distance is Euclidean / sqrt(dim); edge weight
`exp(-d / median kNN distance)`. Scope: `all` members, `in` (same 2-digit SIC only) or `out`
(other SICs only).

| graph | features | notes |
|---|---|---|
| `fund_debt` | leverage (liabilities/assets), LT debt/assets, cash/assets, log current ratio, short-term share of liabilities (current liabilities / liabilities), tangibility (PP&E/assets), log mcap | "debt structure / credit profile" |
| `fund_ops` | gross margin, operating margin, ROA, CFO/assets, revenue growth (log TTM vs 252 sessions earlier), capex/assets, R&D/revenue (0 if untagged), asset turnover | "operating profile" |
| `fund_all` | debt + ops + B/M, inventory/assets, receivables/assets, dividends/assets | main fundamental graph |
| `fund_np` | `fund_all` without size and B/M | for valuation gaps (non-price peers) |
| `macro` | multivariate betas of market-residual returns on daily changes of the 10y Treasury yield, 10y-2y slope, Baa-10y credit spread, WTI (log) and broad dollar index DTWEXBGS (log), with the market as control, over the 252 sessions ending t-1 | rate / credit / oil / FX sensitivity |
| `fund_macro` | `fund_all` block + `macro` block, each block weighted equally | |
| `style` | Barra-style exposures at t (`risk.exposure`): beta, resvol, size, liquidity, mom, ltrev, divyld, btop, eyield, leverage, growth | |
| `sic_k10` / `sic_k25` / `sic_all` | stored SIC links (`from_links("sic")`), top-k by shared digits (ties arbitrary) or all same-SIC2 | comparator |

Point in time: fundamentals come from `ctx.fund` (filing-date known). Macro series come from
`veyra.macro.asof.panel` (the value known at session t is the previous market close; the change
of day d is only used in windows ending at t-1 ≥ d, so it is known at t). Revisions of the
dollar index are respected (vintage as of each session).

**Coverage** (names with ≥ 1 peer per session / edges per session, yearly means):

| graph | 2012 | 2015 | 2019 |
|---|---|---|---|
| fund_all (k=10) | 841 / 8.5k | 883 / 9.0k | 899 / 9.1k |
| fund_all k=25 | 841 / 21.3k | 883 / 22.5k | 899 / 22.8k |
| fund_all k=50 | 841 / 42.7k | 883 / 45.0k | 899 / 45.6k |
| fund_all_in (same SIC) | 840 / 7.5k | 878 / 8.1k | 894 / 8.2k |
| fund_all_out (other SICs) | 841 / 8.5k | 883 / 9.0k | 899 / 9.1k |
| fund_debt | 837 / 8.5k | 857 / 8.7k | 875 / 8.9k |
| fund_ops | 773 / 7.9k | 814 / 8.3k | 874 / 8.9k |
| macro | 981 / 10.0k | 978 / 10.0k | 985 / 10.0k |
| style | 978 / 9.8k | 978 / 9.9k | 981 / 9.9k |
| fund_macro | 841 / 8.5k | 883 / 9.0k | 898 / 9.1k |
| sic_k10 | 914 / 8.3k | 936 / 8.6k | 940 / 8.6k |
| sic_all | 914 / 35.1k | 936 / 37.8k | 940 / 42.6k |

Share of edges inside the same SIC2 (mid-sample segment): fund_all 27%, fund_debt 18%,
fund_ops 19%, macro 13%. Fundamental similarity is mostly *not* industry.

Returns: market-residual log returns `lr - beta(t-1) * log(1 + EW market)` (`_fund_build.resid`).

## 2. Everything screened

`relations.screen` (in-sample, industry-neutral ranks). IC and residual IC (`ric`, the part not explained by own 1/5/21-day reversal, 12-1 momentum and industry 1/12-month momentum) are Ã—1000; t-stats are overlap-corrected. `spread w` = own-minus-peer residual return over w days (reversal trades minus it); `spread_z` = 126-day time-series z-score of the 5-day spread; `hedged` = rolling-beta-hedged own-minus-peer residual (126-day beta); `ou` = Avellaneda-Lee s-score of the hedged residual (60-day window); `peer_mom w` = peer mean of residual return over w days; `peer_mom_skip 252..21` = peers' 12-1 month residual return; `_eq` = equal edge weights; `spread_big` = 1-day spread only where |spread| > 1.5 Ã— its 63-day sd (0 elsewhere); `val_gap` = own-minus-peer log multiple (see the graph `fund_np`).

Two labelling quirks of the shared log: `fund_all_all_k10` and `fund_all` are the same graph (screened twice); the rows tagged graph `val` in `screens.parquet` are a duplicate of `sic_k10` (a script bug left the SIC graph in place), relabelled below.

<!-- 172 screens -->
| graph | bet | expr | params | cov | ic1 (t) | ric1 (rt) | ric5 (rt) | ric21 (rt) | corr rev1 | corr rev5 | autocorr |
|---|---|---|---|---|---|---|---|---|---|---|---|
| fund_all_all_k10 | revert | spread | w=1 | 877 | +8.57 (+6.5) | +2.46 (+2.0) | +1.27 (+0.5) | +2.06 (+0.4) | +0.83 | +0.34 | -0.01 |
| fund_all_all_k10 | revert | spread | w=2 | 877 | +7.06 (+5.3) | +2.61 (+2.6) | +1.17 (+0.5) | +1.67 (+0.4) | +0.55 | +0.49 | 0.45 |
| fund_all_all_k10 | revert | spread | w=5 | 877 | +4.94 (+3.6) | -0.14 (-0.1) | -0.01 (-0.0) | +1.31 (+0.2) | +0.34 | +0.85 | 0.76 |
| fund_all_all_k10 | revert | spread | w=10 | 878 | +5.01 (+3.5) | +1.83 (+1.7) | +2.44 (+1.0) | +2.91 (+0.6) | +0.23 | +0.57 | 0.87 |
| fund_all_all_k10 | revert | spread | w=21 | 878 | +3.87 (+2.5) | +0.44 (+0.4) | +1.63 (+0.6) | -0.00 (-0.0) | +0.16 | +0.38 | 0.94 |
| fund_all_all_k10 | propagate | peer_mom | w=5 | 879 | +1.61 (+1.1) | +1.77 (+1.5) | +3.43 (+1.3) | +2.20 (+0.4) | -0.05 | -0.12 | 0.76 |
| fund_all_all_k10 | propagate | peer_mom | w=21 | 879 | -0.22 (-0.1) | +0.89 (+0.7) | +2.19 (+0.8) | +3.88 (+0.8) | -0.02 | -0.06 | 0.93 |
| fund_all_all_k10 | propagate | peer_mom | w=63 | 879 | +2.20 (+1.3) | +1.54 (+1.2) | +3.30 (+1.1) | +7.53 (+1.2) | -0.02 | -0.03 | 0.97 |
| fund_all_all_k10 | propagate | peer_mom_skip | w=21..63 | 879 | +2.71 (+1.6) | +1.12 (+0.8) | +2.15 (+0.7) | +4.69 (+0.8) | -0.00 | -0.00 | 0.96 |
| sic_k10 | revert | spread | w=1 | 931 | +7.93 (+5.5) | +0.10 (+0.1) | -1.83 (-0.6) | -0.48 (-0.1) | +0.86 | +0.36 | -0.01 |
| sic_k10 | revert | spread | w=2 | 931 | +5.68 (+3.9) | +0.18 (+0.2) | -1.03 (-0.4) | -0.16 (-0.0) | +0.57 | +0.52 | 0.45 |
| sic_k10 | revert | spread | w=5 | 931 | +3.77 (+2.5) | -2.52 (-1.8) | -3.88 (-1.3) | -3.84 (-0.6) | +0.35 | +0.87 | 0.76 |
| sic_k10 | revert | spread | w=10 | 931 | +3.21 (+2.1) | -1.21 (-1.1) | -0.88 (-0.4) | -2.47 (-0.5) | +0.24 | +0.59 | 0.87 |
| sic_k10 | revert | spread | w=21 | 932 | +2.52 (+1.5) | -2.89 (-2.1) | -5.20 (-1.8) | -8.65 (-1.5) | +0.16 | +0.39 | 0.94 |
| sic_k10 | propagate | peer_mom | w=5 | 933 | +1.01 (+0.8) | +0.68 (+0.6) | +0.90 (+0.3) | -3.16 (-0.6) | +0.01 | +0.04 | 0.74 |
| sic_k10 | propagate | peer_mom | w=21 | 933 | -1.95 (-1.6) | -2.37 (-2.0) | -4.70 (-1.8) | -6.72 (-1.3) | +0.01 | +0.02 | 0.92 |
| sic_k10 | propagate | peer_mom | w=63 | 933 | -2.34 (-1.9) | -2.56 (-2.2) | -4.91 (-2.0) | -8.29 (-1.6) | +0.00 | +0.01 | 0.97 |
| sic_k10 | propagate | peer_mom_skip | w=21..63 | 933 | -1.58 (-1.3) | -1.57 (-1.4) | -2.75 (-1.1) | -3.65 (-0.7) | +0.00 | +0.01 | 0.96 |
| fund_all_in | revert | spread | w=1 | 873 | +8.35 (+5.9) | +1.74 (+1.3) | +0.49 (+0.2) | +1.32 (+0.2) | +0.86 | +0.36 | -0.01 |
| fund_all_in | revert | spread | w=2 | 873 | +6.25 (+4.5) | +0.99 (+0.9) | -0.21 (-0.1) | +0.61 (+0.1) | +0.58 | +0.52 | 0.45 |
| fund_all_in | revert | spread | w=5 | 873 | +4.28 (+2.9) | -1.23 (-0.9) | -1.82 (-0.6) | -1.64 (-0.3) | +0.35 | +0.87 | 0.76 |
| fund_all_in | revert | spread | w=10 | 873 | +4.17 (+2.8) | +0.46 (+0.4) | +0.11 (+0.0) | -1.01 (-0.2) | +0.24 | +0.59 | 0.87 |
| fund_all_in | revert | spread_z | w=5,z=126 | 848 | +5.79 (+4.1) | -0.31 (-0.3) | -1.11 (-0.4) | -0.57 (-0.1) | +0.34 | +0.82 | 0.77 |
| fund_all_in | revert | hedged | w=1,beta=126 | 848 | +7.86 (+5.5) | +1.19 (+0.9) | +0.76 (+0.3) | +0.87 (+0.1) | +0.88 | +0.36 | -0.01 |
| fund_all_in | revert | hedged | w=5,beta=126 | 848 | +4.03 (+2.7) | -2.20 (-1.6) | -2.30 (-0.8) | -1.34 (-0.2) | +0.36 | +0.89 | 0.76 |
| fund_all_in | revert | ou | win=60 | 788 | +2.53 (+2.5) | -1.02 (-1.2) | -0.80 (-0.4) | +0.76 (+0.2) | +0.15 | +0.32 | 0.90 |
| fund_all_in | propagate | peer_mom | w=5 | 874 | +2.61 (+2.1) | +1.96 (+1.7) | +2.00 (+0.8) | -0.03 (-0.0) | +0.01 | +0.03 | 0.74 |
| fund_all_in | propagate | peer_mom | w=21 | 874 | -0.44 (-0.4) | -0.06 (-0.0) | -0.16 (-0.1) | -1.38 (-0.3) | +0.01 | +0.02 | 0.93 |
| fund_all_in | propagate | peer_mom | w=63 | 875 | +1.22 (+0.9) | +1.17 (+1.0) | +1.55 (+0.6) | +3.06 (+0.6) | +0.00 | +0.01 | 0.97 |
| fund_all_out | revert | spread | w=1 | 877 | +8.96 (+6.5) | +2.27 (+1.9) | +0.29 (+0.1) | +1.45 (+0.3) | +0.84 | +0.34 | -0.01 |
| fund_all_out | revert | spread | w=2 | 877 | +7.07 (+5.1) | +2.33 (+2.2) | +0.41 (+0.2) | +1.22 (+0.3) | +0.56 | +0.49 | 0.45 |
| fund_all_out | revert | spread | w=5 | 877 | +5.07 (+3.5) | +0.09 (+0.1) | -0.36 (-0.1) | +0.46 (+0.1) | +0.34 | +0.85 | 0.76 |
| fund_all_out | revert | spread | w=10 | 878 | +4.82 (+3.3) | +1.64 (+1.5) | +2.35 (+1.0) | +2.65 (+0.5) | +0.23 | +0.57 | 0.87 |
| fund_all_out | revert | spread_z | w=5,z=126 | 852 | +6.72 (+4.8) | +0.84 (+0.7) | +0.61 (+0.2) | +0.36 (+0.1) | +0.33 | +0.80 | 0.77 |
| fund_all_out | revert | hedged | w=1,beta=126 | 852 | +8.97 (+5.7) | +1.97 (+1.2) | -0.54 (-0.2) | +0.99 (+0.1) | +0.92 | +0.37 | -0.01 |
| fund_all_out | revert | hedged | w=5,beta=126 | 852 | +4.53 (+2.7) | -2.52 (-1.6) | -3.08 (-0.9) | -1.83 (-0.3) | +0.37 | +0.93 | 0.75 |
| fund_all_out | revert | ou | win=60 | 792 | +1.91 (+1.8) | -1.71 (-2.0) | -2.87 (-1.4) | -2.23 (-0.5) | +0.14 | +0.31 | 0.90 |
| fund_all_out | propagate | peer_mom | w=5 | 879 | +1.89 (+1.4) | +1.94 (+1.7) | +3.15 (+1.3) | +2.33 (+0.5) | -0.04 | -0.09 | 0.76 |
| fund_all_out | propagate | peer_mom | w=21 | 879 | +0.23 (+0.2) | +1.03 (+0.9) | +1.47 (+0.6) | +4.58 (+0.9) | -0.02 | -0.04 | 0.93 |
| fund_all_out | propagate | peer_mom | w=63 | 879 | +2.37 (+1.5) | +1.73 (+1.4) | +2.88 (+1.0) | +7.26 (+1.4) | -0.01 | -0.03 | 0.97 |
| fund_debt | revert | spread | w=1 | 855 | +7.70 (+5.6) | +0.57 (+0.5) | -0.72 (-0.3) | +0.36 (+0.1) | +0.83 | +0.33 | -0.01 |
| fund_debt | revert | spread | w=2 | 855 | +5.74 (+4.2) | +0.55 (+0.5) | -0.46 (-0.2) | +0.20 (+0.0) | +0.55 | +0.49 | 0.45 |
| fund_debt | revert | spread | w=5 | 855 | +4.19 (+2.9) | -2.12 (-1.8) | -2.60 (-1.0) | -1.16 (-0.2) | +0.34 | +0.84 | 0.76 |
| fund_debt | revert | spread | w=10 | 856 | +4.75 (+3.2) | +1.03 (+1.0) | +1.15 (+0.5) | +1.22 (+0.3) | +0.23 | +0.56 | 0.87 |
| fund_debt | revert | spread_z | w=5,z=126 | 833 | +5.88 (+4.3) | -0.87 (-0.8) | -0.90 (-0.4) | -0.80 (-0.2) | +0.32 | +0.79 | 0.77 |
| fund_debt | revert | hedged | w=1,beta=126 | 833 | +8.02 (+5.3) | +0.48 (+0.3) | -1.27 (-0.4) | -0.18 (-0.0) | +0.90 | +0.36 | -0.01 |
| fund_debt | revert | hedged | w=5,beta=126 | 833 | +4.08 (+2.6) | -3.41 (-2.3) | -4.51 (-1.4) | -4.22 (-0.6) | +0.36 | +0.91 | 0.76 |
| fund_debt | revert | ou | win=60 | 776 | +2.04 (+2.0) | -1.48 (-1.8) | -2.12 (-1.1) | -0.17 (-0.0) | +0.14 | +0.31 | 0.90 |
| fund_debt | propagate | peer_mom | w=5 | 857 | +0.55 (+0.4) | -0.08 (-0.1) | +0.61 (+0.3) | +1.39 (+0.3) | -0.04 | -0.08 | 0.76 |
| fund_debt | propagate | peer_mom | w=21 | 857 | +0.07 (+0.1) | +0.37 (+0.3) | +1.81 (+0.7) | +4.25 (+1.0) | -0.02 | -0.04 | 0.93 |
| fund_debt | propagate | peer_mom | w=63 | 857 | +3.35 (+2.2) | +2.36 (+1.9) | +4.15 (+1.5) | +9.20 (+1.7) | -0.01 | -0.02 | 0.97 |
| fund_ops | revert | spread | w=1 | 818 | +9.02 (+6.4) | +2.79 (+2.3) | +1.33 (+0.5) | +1.46 (+0.3) | +0.83 | +0.34 | -0.01 |
| fund_ops | revert | spread | w=2 | 818 | +6.96 (+4.9) | +1.98 (+1.9) | +1.06 (+0.4) | +1.33 (+0.3) | +0.55 | +0.49 | 0.45 |
| fund_ops | revert | spread | w=5 | 819 | +5.13 (+3.5) | -0.06 (-0.0) | +0.12 (+0.0) | +0.75 (+0.1) | +0.34 | +0.84 | 0.76 |
| fund_ops | revert | spread | w=10 | 819 | +5.15 (+3.4) | +1.67 (+1.5) | +2.05 (+0.8) | +2.60 (+0.5) | +0.23 | +0.57 | 0.87 |
| fund_ops | revert | spread_z | w=5,z=126 | 793 | +6.69 (+4.7) | +0.52 (+0.5) | +0.61 (+0.2) | +0.51 (+0.1) | +0.33 | +0.79 | 0.77 |
| fund_ops | revert | hedged | w=1,beta=126 | 793 | +9.00 (+5.9) | +1.54 (+1.0) | +0.17 (+0.1) | +0.36 (+0.1) | +0.90 | +0.36 | -0.01 |
| fund_ops | revert | hedged | w=5,beta=126 | 793 | +4.91 (+3.0) | -0.96 (-0.6) | -1.26 (-0.4) | -2.51 (-0.4) | +0.36 | +0.91 | 0.76 |
| fund_ops | revert | ou | win=60 | 735 | +1.93 (+1.8) | -2.11 (-2.4) | -3.01 (-1.5) | -3.34 (-0.8) | +0.14 | +0.31 | 0.90 |
| fund_ops | propagate | peer_mom | w=5 | 820 | +1.73 (+1.4) | +1.93 (+1.8) | +3.25 (+1.4) | +2.15 (+0.5) | -0.04 | -0.08 | 0.76 |
| fund_ops | propagate | peer_mom | w=21 | 820 | +0.02 (+0.0) | +0.94 (+0.9) | +1.92 (+0.8) | +5.97 (+1.4) | -0.02 | -0.04 | 0.93 |
| fund_ops | propagate | peer_mom | w=63 | 820 | +2.43 (+1.9) | +2.22 (+2.0) | +4.00 (+1.6) | +8.67 (+1.7) | -0.01 | -0.02 | 0.97 |
| macro | revert | spread | w=1 | 980 | +7.81 (+5.5) | +0.85 (+0.8) | +0.56 (+0.2) | +2.18 (+0.4) | +0.84 | +0.34 | -0.01 |
| macro | revert | spread | w=2 | 980 | +5.69 (+4.0) | +0.98 (+0.9) | +0.87 (+0.4) | +2.05 (+0.5) | +0.56 | +0.49 | 0.45 |
| macro | revert | spread | w=5 | 981 | +4.32 (+2.8) | -0.22 (-0.2) | +0.45 (+0.2) | +1.64 (+0.3) | +0.34 | +0.85 | 0.75 |
| macro | revert | spread | w=10 | 981 | +4.45 (+2.8) | +1.31 (+1.2) | +2.11 (+0.9) | +1.50 (+0.3) | +0.23 | +0.57 | 0.87 |
| macro | revert | spread_z | w=5,z=126 | 956 | +6.08 (+4.2) | +0.29 (+0.3) | +0.44 (+0.2) | +1.93 (+0.4) | +0.33 | +0.80 | 0.77 |
| macro | revert | hedged | w=1,beta=126 | 956 | +8.27 (+5.2) | +0.77 (+0.5) | -1.41 (-0.4) | -0.08 (-0.0) | +0.92 | +0.36 | -0.01 |
| macro | revert | hedged | w=5,beta=126 | 956 | +4.62 (+2.7) | -1.97 (-1.2) | -2.96 (-0.9) | -1.35 (-0.2) | +0.37 | +0.93 | 0.76 |
| macro | revert | ou | win=60 | 892 | +2.82 (+2.7) | -0.24 (-0.3) | -0.33 (-0.2) | +0.52 (+0.1) | +0.14 | +0.31 | 0.90 |
| macro | propagate | peer_mom | w=5 | 982 | +1.40 (+1.2) | +1.77 (+1.9) | +2.82 (+1.4) | +3.11 (+0.7) | -0.03 | -0.07 | 0.74 |
| macro | propagate | peer_mom | w=21 | 982 | -0.62 (-0.5) | +0.46 (+0.5) | +1.52 (+0.7) | +3.96 (+0.9) | -0.01 | -0.03 | 0.91 |
| macro | propagate | peer_mom | w=63 | 982 | +1.20 (+0.9) | +1.08 (+1.0) | +2.17 (+1.0) | +7.12 (+1.7) | -0.01 | -0.02 | 0.95 |
| fund_np | revert | val_gap | ev_sales | 818 | -2.14 (-1.2) | -0.49 (-0.4) | -3.78 (-1.3) | -8.26 (-1.4) | +0.02 | +0.05 | 1.00 |
| fund_np | revert | val_gap | m_assets | 854 | -4.07 (-2.0) | -1.71 (-1.3) | -4.64 (-1.5) | -6.54 (-1.0) | +0.03 | +0.06 | 1.00 |
| fund_np | revert | val_gap | m_book | 820 | -4.19 (-2.3) | -1.81 (-1.5) | -5.00 (-1.8) | -7.75 (-1.4) | +0.03 | +0.06 | 1.00 |
| fund_np | revert | val_gap | ev_gp | 575 | -3.74 (-2.0) | -1.49 (-1.1) | -4.74 (-1.6) | -8.72 (-1.4) | +0.02 | +0.06 | 1.00 |
| fund_np | revert | val_gap | mean4 | 854 | -3.88 (-1.9) | -1.70 (-1.3) | -5.51 (-1.8) | -9.78 (-1.6) | +0.03 | +0.06 | 1.00 |
| fund_np | revert | spread | w=63 | 858 | -2.07 (-1.1) | -1.08 (-0.9) | -2.49 (-0.9) | -4.78 (-0.8) | +0.09 | +0.21 | 0.98 |
| fund_np | revert | spread | w=126 | 858 | -5.33 (-2.4) | -1.99 (-1.7) | -1.64 (-0.6) | -2.18 (-0.4) | +0.07 | +0.15 | 0.99 |
| fund_np | revert | spread | w=252 | 858 | -7.33 (-2.9) | -0.35 (-0.3) | -1.39 (-0.6) | -4.19 (-0.9) | +0.05 | +0.11 | 0.99 |
| sic_k10 | revert | val_gap | ev_sales | 821 | -2.28 (-1.3) | -0.71 (-0.5) | -2.60 (-0.8) | -2.60 (-0.4) | +0.02 | +0.04 | 1.00 |
| sic_k10 | revert | val_gap | m_assets | 894 | -4.98 (-2.5) | -3.37 (-2.4) | -5.29 (-1.6) | -2.68 (-0.4) | +0.02 | +0.05 | 1.00 |
| sic_k10 | revert | val_gap | m_book | 858 | -5.30 (-2.9) | -2.58 (-2.1) | -5.55 (-1.9) | -6.58 (-1.2) | +0.02 | +0.05 | 1.00 |
| sic_k10 | revert | val_gap | ev_gp | 571 | -4.16 (-2.1) | -1.78 (-1.3) | -4.23 (-1.3) | -6.09 (-0.9) | +0.02 | +0.05 | 1.00 |
| sic_k10 | revert | val_gap | mean4 | 895 | -4.74 (-2.3) | -2.55 (-1.8) | -5.20 (-1.6) | -5.10 (-0.8) | +0.02 | +0.05 | 1.00 |
| sic_k10 | revert | spread | w=63 | 933 | -3.59 (-1.8) | -3.01 (-2.5) | -4.20 (-1.5) | -7.62 (-1.3) | +0.09 | +0.22 | 0.98 |
| sic_k10 | revert | spread | w=126 | 933 | -6.71 (-2.9) | -3.36 (-2.7) | -2.94 (-1.0) | -4.78 (-0.9) | +0.07 | +0.15 | 0.99 |
| sic_k10 | revert | spread | w=252 | 932 | -8.41 (-3.2) | -0.97 (-0.7) | -0.00 (-0.0) | -0.70 (-0.1) | +0.05 | +0.11 | 0.99 |
| fund_np_in | revert | val_gap | ev_sales | 813 | -2.63 (-1.4) | -0.74 (-0.6) | -3.71 (-1.2) | -6.32 (-1.0) | +0.02 | +0.04 | 1.00 |
| fund_np_in | revert | val_gap | m_assets | 850 | -5.16 (-2.4) | -3.36 (-2.3) | -6.96 (-2.1) | -7.80 (-1.1) | +0.03 | +0.06 | 1.00 |
| fund_np_in | revert | val_gap | m_book | 816 | -5.09 (-2.7) | -2.59 (-2.0) | -6.40 (-2.2) | -7.87 (-1.3) | +0.02 | +0.06 | 1.00 |
| fund_np_in | revert | val_gap | ev_gp | 566 | -3.64 (-1.8) | -1.35 (-1.0) | -4.70 (-1.5) | -8.00 (-1.2) | +0.02 | +0.05 | 1.00 |
| fund_np_in | revert | val_gap | mean4 | 850 | -4.62 (-2.1) | -2.43 (-1.7) | -6.35 (-1.9) | -9.07 (-1.3) | +0.03 | +0.06 | 1.00 |
| fund_np_in | revert | spread | w=63 | 854 | -2.43 (-1.3) | -1.48 (-1.2) | -2.72 (-1.0) | -5.31 (-0.9) | +0.09 | +0.22 | 0.98 |
| fund_np_in | revert | spread | w=126 | 854 | -5.43 (-2.4) | -1.97 (-1.6) | -1.10 (-0.4) | -1.60 (-0.3) | +0.07 | +0.15 | 0.99 |
| fund_np_in | revert | spread | w=252 | 854 | -7.19 (-2.8) | +0.36 (+0.3) | +1.05 (+0.4) | -0.11 (-0.0) | +0.05 | +0.11 | 0.99 |
| sic_k10 (dup, mislabelled 'val') | revert | spread | w=1 | 931 | +7.93 (+5.5) | +0.10 (+0.1) | -1.83 (-0.6) | -0.48 (-0.1) | +0.86 | +0.36 | -0.01 |
| sic_k10 (dup, mislabelled 'val') | revert | spread | w=2 | 931 | +5.68 (+3.9) | +0.18 (+0.2) | -1.03 (-0.4) | -0.16 (-0.0) | +0.57 | +0.52 | 0.45 |
| sic_k10 (dup, mislabelled 'val') | revert | spread_eq | w=1 | 931 | +7.91 (+5.4) | -0.12 (-0.1) | -1.92 (-0.6) | -0.58 (-0.1) | +0.87 | +0.36 | -0.01 |
| sic_k10 (dup, mislabelled 'val') | revert | spread_big | w=1,|z|>1.5 | 991 | +2.65 (+1.6) | -5.35 (-4.1) | -6.79 (-2.5) | -4.86 (-0.9) | +0.43 | +0.23 | 0.00 |
| sic_k10 (dup, mislabelled 'val') | propagate | peer_mom | w=21 | 933 | -1.95 (-1.6) | -2.37 (-2.0) | -4.70 (-1.8) | -6.72 (-1.3) | +0.01 | +0.02 | 0.92 |
| sic_k10 (dup, mislabelled 'val') | propagate | peer_mom | w=63 | 933 | -2.34 (-1.9) | -2.56 (-2.2) | -4.91 (-2.0) | -8.29 (-1.6) | +0.00 | +0.01 | 0.97 |
| sic_k10 (dup, mislabelled 'val') | propagate | peer_mom | w=126 | 933 | -0.51 (-0.4) | -0.51 (-0.4) | -0.26 (-0.1) | -0.61 (-0.1) | +0.00 | +0.01 | 0.98 |
| sic_k10 (dup, mislabelled 'val') | propagate | peer_mom_eq | w=63 | 933 | -2.55 (-2.2) | -2.69 (-2.4) | -5.03 (-2.0) | -8.15 (-1.6) | +0.01 | +0.02 | 0.97 |
| sic_k10 (dup, mislabelled 'val') | propagate | peer_mom_skip | w=252..21 | 933 | +0.51 (+0.4) | +1.07 (+0.9) | +1.02 (+0.4) | +1.27 (+0.2) | -0.00 | -0.00 | 0.99 |
| fund_all | revert | spread | w=1 | 877 | +8.57 (+6.5) | +2.46 (+2.0) | +1.27 (+0.5) | +2.06 (+0.4) | +0.83 | +0.34 | -0.01 |
| fund_all | revert | spread | w=2 | 877 | +7.06 (+5.3) | +2.61 (+2.6) | +1.17 (+0.5) | +1.67 (+0.4) | +0.55 | +0.49 | 0.45 |
| fund_all | revert | spread_eq | w=1 | 877 | +8.63 (+6.5) | +2.49 (+2.1) | +1.25 (+0.5) | +1.93 (+0.4) | +0.83 | +0.34 | -0.01 |
| fund_all | revert | spread_big | w=1,|z|>1.5 | 991 | +1.75 (+1.1) | -5.46 (-3.8) | -4.38 (-1.4) | -2.93 (-0.5) | +0.39 | +0.22 | 0.00 |
| fund_all | propagate | peer_mom | w=21 | 879 | -0.22 (-0.1) | +0.89 (+0.7) | +2.19 (+0.8) | +3.88 (+0.8) | -0.02 | -0.06 | 0.93 |
| fund_all | propagate | peer_mom | w=63 | 879 | +2.20 (+1.3) | +1.54 (+1.2) | +3.30 (+1.1) | +7.53 (+1.2) | -0.02 | -0.03 | 0.97 |
| fund_all | propagate | peer_mom | w=126 | 879 | +4.20 (+2.2) | +2.83 (+2.1) | +5.01 (+1.6) | +8.55 (+1.5) | -0.01 | -0.03 | 0.98 |
| fund_all | propagate | peer_mom_eq | w=63 | 879 | +2.17 (+1.3) | +1.53 (+1.2) | +3.35 (+1.1) | +7.51 (+1.2) | -0.02 | -0.03 | 0.97 |
| fund_all | propagate | peer_mom_skip | w=252..21 | 879 | +6.26 (+3.1) | +3.88 (+2.7) | +5.75 (+1.9) | +6.80 (+1.2) | -0.01 | -0.01 | 0.99 |
| fund_all_k25 | revert | spread | w=1 | 877 | +9.35 (+6.7) | +3.09 (+2.2) | +1.87 (+0.6) | +1.90 (+0.3) | +0.89 | +0.35 | -0.01 |
| fund_all_k25 | revert | spread | w=2 | 877 | +7.27 (+5.1) | +2.69 (+2.5) | +1.65 (+0.7) | +1.76 (+0.4) | +0.58 | +0.52 | 0.45 |
| fund_all_k25 | revert | spread_eq | w=1 | 877 | +9.41 (+6.7) | +3.13 (+2.2) | +1.81 (+0.6) | +1.69 (+0.3) | +0.89 | +0.35 | -0.01 |
| fund_all_k25 | revert | spread_big | w=1,|z|>1.5 | 991 | +1.98 (+1.2) | -4.93 (-3.4) | -4.64 (-1.5) | -3.13 (-0.5) | +0.40 | +0.23 | 0.00 |
| fund_all_k25 | propagate | peer_mom | w=21 | 879 | -0.76 (-0.4) | +0.49 (+0.3) | +1.51 (+0.5) | +4.37 (+0.8) | -0.03 | -0.06 | 0.93 |
| fund_all_k25 | propagate | peer_mom | w=63 | 879 | +3.75 (+1.9) | +2.47 (+1.6) | +4.84 (+1.4) | +11.53 (+1.8) | -0.02 | -0.04 | 0.98 |
| fund_all_k25 | propagate | peer_mom | w=126 | 879 | +5.73 (+2.7) | +4.10 (+2.7) | +7.37 (+2.1) | +13.53 (+2.1) | -0.02 | -0.03 | 0.99 |
| fund_all_k25 | propagate | peer_mom_eq | w=63 | 879 | +3.77 (+1.9) | +2.47 (+1.6) | +4.73 (+1.4) | +11.52 (+1.8) | -0.02 | -0.04 | 0.98 |
| fund_all_k25 | propagate | peer_mom_skip | w=252..21 | 879 | +6.98 (+3.1) | +4.51 (+2.8) | +6.46 (+1.9) | +8.74 (+1.3) | -0.01 | -0.01 | 0.99 |
| fund_all_k50 | revert | spread | w=1 | 877 | +9.33 (+6.3) | +2.69 (+1.7) | +2.01 (+0.6) | +2.51 (+0.4) | +0.91 | +0.36 | -0.01 |
| fund_all_k50 | revert | spread | w=2 | 877 | +7.18 (+4.9) | +2.55 (+2.3) | +1.65 (+0.7) | +2.36 (+0.5) | +0.60 | +0.53 | 0.45 |
| fund_all_k50 | revert | spread_eq | w=1 | 877 | +9.34 (+6.3) | +2.67 (+1.7) | +1.99 (+0.6) | +2.44 (+0.4) | +0.91 | +0.36 | -0.01 |
| fund_all_k50 | revert | spread_big | w=1,|z|>1.5 | 991 | +1.56 (+1.0) | -5.47 (-3.7) | -5.17 (-1.7) | -3.08 (-0.5) | +0.40 | +0.23 | 0.00 |
| fund_all_k50 | propagate | peer_mom | w=21 | 879 | -0.08 (-0.0) | +1.00 (+0.7) | +3.24 (+1.0) | +5.48 (+0.9) | -0.03 | -0.06 | 0.93 |
| fund_all_k50 | propagate | peer_mom | w=63 | 879 | +4.34 (+2.0) | +3.08 (+1.9) | +6.16 (+1.7) | +13.24 (+1.9) | -0.02 | -0.04 | 0.98 |
| fund_all_k50 | propagate | peer_mom | w=126 | 879 | +6.14 (+2.7) | +4.24 (+2.6) | +7.85 (+2.1) | +13.96 (+2.0) | -0.02 | -0.03 | 0.99 |
| fund_all_k50 | propagate | peer_mom_eq | w=63 | 879 | +4.21 (+2.0) | +3.00 (+1.8) | +6.16 (+1.7) | +13.27 (+1.9) | -0.02 | -0.04 | 0.98 |
| fund_all_k50 | propagate | peer_mom_skip | w=252..21 | 879 | +7.03 (+2.9) | +4.41 (+2.6) | +6.05 (+1.7) | +8.53 (+1.2) | -0.01 | -0.01 | 0.99 |
| style | revert | spread | w=1 | 978 | +9.76 (+8.2) | +3.37 (+2.8) | +2.22 (+0.8) | +3.40 (+0.6) | +0.82 | +0.33 | -0.01 |
| style | revert | spread | w=2 | 978 | +6.84 (+5.8) | +1.72 (+1.8) | +2.34 (+1.1) | +3.66 (+0.8) | +0.54 | +0.49 | 0.45 |
| style | revert | spread_eq | w=1 | 978 | +9.69 (+8.1) | +3.25 (+2.6) | +2.04 (+0.8) | +3.18 (+0.6) | +0.82 | +0.33 | -0.01 |
| style | revert | spread_big | w=1,|z|>1.5 | 991 | +1.97 (+1.3) | -4.16 (-2.9) | -3.66 (-1.2) | -1.77 (-0.3) | +0.41 | +0.23 | 0.00 |
| style | propagate | peer_mom | w=21 | 980 | +0.62 (+0.3) | +2.20 (+1.5) | +5.64 (+1.8) | +8.48 (+1.5) | -0.03 | -0.07 | 0.92 |
| style | propagate | peer_mom | w=63 | 980 | +6.14 (+2.5) | +2.04 (+1.3) | +4.25 (+1.2) | +10.60 (+1.5) | -0.02 | -0.04 | 0.97 |
| style | propagate | peer_mom | w=126 | 980 | +8.67 (+3.0) | +1.61 (+1.0) | +3.03 (+0.9) | +7.50 (+1.1) | -0.02 | -0.03 | 0.99 |
| style | propagate | peer_mom_eq | w=63 | 980 | +6.05 (+2.5) | +1.96 (+1.2) | +3.98 (+1.1) | +10.27 (+1.5) | -0.02 | -0.04 | 0.97 |
| style | propagate | peer_mom_skip | w=252..21 | 980 | +10.36 (+3.3) | -0.03 (-0.0) | +0.23 (+0.1) | +1.88 (+0.3) | -0.01 | -0.02 | 0.99 |
| fund_macro | revert | spread | w=1 | 876 | +8.74 (+6.6) | +2.13 (+1.7) | +1.44 (+0.5) | +1.29 (+0.2) | +0.84 | +0.34 | -0.01 |
| fund_macro | revert | spread | w=2 | 876 | +6.54 (+4.9) | +1.49 (+1.5) | +1.16 (+0.5) | +1.25 (+0.3) | +0.56 | +0.50 | 0.45 |
| fund_macro | revert | spread_eq | w=1 | 876 | +8.72 (+6.6) | +2.02 (+1.6) | +1.32 (+0.5) | +1.30 (+0.2) | +0.85 | +0.34 | -0.01 |
| fund_macro | revert | spread_big | w=1,|z|>1.5 | 991 | +1.47 (+0.9) | -5.95 (-4.1) | -4.80 (-1.6) | -3.84 (-0.7) | +0.39 | +0.22 | -0.00 |
| fund_macro | propagate | peer_mom | w=21 | 878 | -1.51 (-0.9) | -0.14 (-0.1) | -0.76 (-0.3) | +0.45 (+0.1) | -0.02 | -0.06 | 0.92 |
| fund_macro | propagate | peer_mom | w=63 | 878 | +2.30 (+1.3) | +1.49 (+1.1) | +2.55 (+0.9) | +6.35 (+1.1) | -0.02 | -0.03 | 0.96 |
| fund_macro | propagate | peer_mom | w=126 | 878 | +3.95 (+2.1) | +2.87 (+2.0) | +4.95 (+1.6) | +7.49 (+1.2) | -0.01 | -0.03 | 0.97 |
| fund_macro | propagate | peer_mom_eq | w=63 | 878 | +2.36 (+1.4) | +1.51 (+1.1) | +2.48 (+0.8) | +6.29 (+1.1) | -0.02 | -0.03 | 0.96 |
| fund_macro | propagate | peer_mom_skip | w=252..21 | 878 | +6.63 (+3.1) | +4.37 (+3.0) | +7.20 (+2.2) | +10.70 (+1.6) | -0.01 | -0.01 | 0.98 |
| sic_all | revert | spread | w=1 | 931 | +7.90 (+4.9) | -0.95 (-0.6) | -2.33 (-0.6) | +0.55 (+0.1) | +0.92 | +0.38 | -0.01 |
| sic_all | revert | spread | w=2 | 931 | +5.98 (+3.7) | +0.27 (+0.2) | -1.02 (-0.4) | +0.72 (+0.1) | +0.61 | +0.55 | 0.45 |
| sic_all | revert | spread_eq | w=1 | 931 | +7.79 (+4.8) | -1.42 (-0.8) | -2.37 (-0.6) | +0.69 (+0.1) | +0.92 | +0.38 | -0.01 |
| sic_all | revert | spread_big | w=1,|z|>1.5 | 991 | +5.33 (+3.1) | -5.56 (-4.3) | -6.80 (-2.5) | -5.00 (-1.0) | +0.46 | +0.25 | 0.00 |
| sic_all | propagate | peer_mom | w=21 | 933 | -0.40 (-0.4) | -2.72 (-2.1) | -3.68 (-1.3) | -3.42 (-0.7) | +0.05 | +0.13 | 0.89 |
| sic_all | propagate | peer_mom | w=63 | 933 | -1.31 (-1.2) | -0.98 (-0.9) | -2.11 (-0.8) | -3.64 (-0.8) | +0.03 | +0.07 | 0.95 |
| sic_all | propagate | peer_mom | w=126 | 933 | -2.84 (-2.5) | -0.82 (-0.7) | -0.30 (-0.1) | -1.31 (-0.3) | +0.02 | +0.05 | 0.97 |
| sic_all | propagate | peer_mom_eq | w=63 | 933 | -2.33 (-1.2) | -0.27 (-0.2) | -0.40 (-0.1) | -2.54 (-0.5) | +0.05 | +0.13 | 0.94 |
| sic_all | propagate | peer_mom_skip | w=252..21 | 933 | -1.75 (-1.5) | +2.67 (+2.0) | +4.85 (+1.7) | +7.86 (+1.4) | +0.00 | +0.00 | 0.98 |
| fund_all_out_k25 | revert | spread | w=2 | 877 | +7.36 (+5.0) | +2.71 (+2.5) | +1.47 (+0.6) | +2.30 (+0.5) | +0.59 | +0.52 | 0.45 |
| fund_all_out_k25 | propagate | peer_mom | w=63 | 879 | +3.75 (+2.1) | +2.68 (+1.9) | +5.17 (+1.6) | +10.42 (+1.8) | -0.01 | -0.03 | 0.98 |
| fund_all_out_k25 | propagate | peer_mom | w=126 | 879 | +5.41 (+2.8) | +4.05 (+2.8) | +6.72 (+2.1) | +10.01 (+1.7) | -0.01 | -0.03 | 0.99 |
| fund_all_out_k25 | propagate | peer_mom_skip | w=252..21 | 879 | +5.91 (+2.8) | +3.59 (+2.4) | +4.82 (+1.5) | +5.90 (+0.9) | -0.01 | -0.01 | 0.99 |
| fund_all_in_k25 | revert | spread | w=2 | 873 | +6.25 (+4.2) | +0.96 (+0.9) | -0.35 (-0.1) | +0.26 (+0.1) | +0.60 | +0.54 | 0.45 |
| fund_all_in_k25 | propagate | peer_mom | w=63 | 875 | +1.12 (+0.9) | +1.03 (+0.9) | +1.56 (+0.6) | +4.86 (+0.9) | +0.01 | +0.03 | 0.97 |
| fund_all_in_k25 | propagate | peer_mom | w=126 | 875 | +2.68 (+2.0) | +2.86 (+2.4) | +5.62 (+2.2) | +9.73 (+2.1) | +0.01 | +0.02 | 0.98 |
| fund_all_in_k25 | propagate | peer_mom_skip | w=252..21 | 875 | +3.71 (+2.7) | +4.18 (+3.4) | +6.73 (+2.5) | +11.90 (+2.5) | -0.00 | -0.01 | 0.99 |
| sic_k25 | revert | spread | w=2 | 931 | +5.96 (+3.9) | +0.25 (+0.2) | -0.93 (-0.4) | +0.58 (+0.1) | +0.60 | +0.54 | 0.45 |
| sic_k25 | propagate | peer_mom | w=63 | 933 | -0.32 (-0.3) | -0.04 (-0.0) | -0.07 (-0.0) | -0.69 (-0.1) | +0.01 | +0.03 | 0.96 |
| sic_k25 | propagate | peer_mom | w=126 | 933 | -0.54 (-0.5) | +0.00 (+0.0) | +1.65 (+0.6) | +2.44 (+0.5) | +0.01 | +0.02 | 0.98 |
| sic_k25 | propagate | peer_mom_skip | w=252..21 | 933 | +1.06 (+0.9) | +3.19 (+2.5) | +6.53 (+2.3) | +10.22 (+1.9) | -0.00 | -0.00 | 0.99 |

## 3. Fully evaluated alphas

Sorted by gross Sharpe (at the chosen halflife); `gross h0` is unsmoothed. `hl` = halflife chosen on net. Max correlations are of daily net P&L in-sample, against the non-`rx` library alphas (combiner/combo P&L excluded) and against my other `rx_fund` alphas. `kept` = still registered in `rx/fund.py`; removed ones keep their registry rows.

| alpha | gross | gross h0 | turnover | net | hl | style_r2 | resid net | IC t (NW) | max lib corr | max own corr | net by year 2012..2019 | kept |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rx_fund_rev1_ops | 1.33 | 1.60 | 0.292 | -0.21 | 20 | 0.49 | -0.40 | 5.4 | +0.87 rev_1d | +0.94 rx_fund_rev1_k25 | +1.3 +0.7 -1.0 -1.8 +1.6 -0.1 -1.2 -0.6 | yes |
| rx_fund_rev1_style | 1.31 | 1.68 | 0.297 | -0.23 | 20 | 0.55 | -0.48 | 5.9 | +0.89 rev_1d | +0.92 rx_fund_rev1_k25 | +1.7 +0.8 -1.6 -1.5 +0.9 -0.4 -1.2 +0.0 | yes |
| rx_fund_revmom_fm_xown | 1.26 | 1.59 | 0.093 | 0.33 | 10 | 0.16 | 0.19 | 5.1 | +0.37 rev_5d | +0.89 rx_fund_pmom12_1_fm_xown | +1.1 +1.1 -0.3 -0.5 +0.4 -1.3 +1.1 +1.0 | yes |
| rx_fund_rev1_k25 | 1.25 | 1.45 | 0.293 | -0.20 | 20 | 0.54 | -0.45 | 5.4 | +0.90 rev_1d | +0.97 rx_fund_rev2_k25 | +1.3 +1.1 -1.4 -1.6 +1.3 -0.4 -1.1 -0.1 | no |
| rx_fund_revmom_fm | 1.22 | 1.58 | 0.100 | 0.49 | 10 | 0.43 | 0.03 | 6.6 | +0.65 mom_12_1 | +0.93 rx_fund_pmom12_1_fm | +0.9 +1.3 +0.2 +0.8 -0.7 +0.5 +1.0 +0.3 | yes |
| rx_fund_revmom_k25 | 1.19 | 1.58 | 0.097 | 0.40 | 10 | 0.29 | 0.06 | 6.1 | +0.49 frog | +0.92 rx_fund_pmom126_k25 | +1.1 +1.1 +0.2 +0.3 -0.2 -0.4 +1.1 +0.1 | yes |
| rx_fund_rev2_k50 | 1.08 | 1.26 | 0.212 | 0.06 | 20 | 0.56 | -0.01 | 4.2 | +0.92 rev_resid_5d | +1.00 rx_fund_rev2_k25 | +1.8 +1.3 -1.4 -1.5 +1.7 -0.1 -0.7 +0.2 | yes |
| rx_fund_rev2_out_k25 | 1.07 | 1.22 | 0.211 | 0.05 | 20 | 0.56 | -0.01 | 4.3 | +0.91 rev_resid_5d | +0.99 rx_fund_rev2_k50 | +1.8 +1.2 -1.4 -1.5 +1.8 -0.1 -0.9 +0.3 | no |
| rx_fund_revmom_k25_xown | 1.06 | 1.72 | 0.090 | 0.24 | 10 | 0.19 | 0.10 | 5.5 | +0.39 rev_resid_5d | +0.69 rx_fund_revmom_k25 | +1.8 +0.7 -0.2 -0.6 +0.3 -2.1 +0.9 +0.8 | yes |
| rx_fund_rev2_k25 | 1.06 | 1.33 | 0.212 | 0.01 | 20 | 0.55 | -0.10 | 4.4 | +0.91 rev_resid_5d | +1.00 rx_fund_rev2_k50 | +1.8 +1.4 -1.5 -1.5 +1.7 -0.3 -0.9 +0.2 | no |
| rx_fund_rev2_k10 | 1.03 | 1.34 | 0.213 | -0.07 | 20 | 0.53 | -0.22 | 4.6 | +0.89 rev_resid_5d | +0.99 rx_fund_rev2_k25 | +1.5 +1.7 -1.7 -1.8 +1.7 -0.2 -0.9 +0.1 | no |
| rx_fund_rev1_ops_xown | 0.94 | 1.21 | 0.283 | -1.54 | 20 | 0.02 | -1.47 | 2.6 | +0.14 rev_ind_hedged_21d | +0.48 rx_fund_rev2_k25_xown | -3.0 -2.0 +0.2 -3.1 -0.6 -0.6 -0.8 -2.7 | yes |
| rx_fund_pmom12_1_fm_xown | 0.83 | 0.86 | 0.053 | 0.23 | 5 | 0.08 | 0.18 | 2.4 | +0.15 gross_prof | +0.89 rx_fund_revmom_fm_xown | +0.7 +0.7 +0.3 +0.3 -0.4 -1.8 +1.0 +1.1 | yes |
| rx_fund_rev1_sic_k10 | 0.82 | 0.96 | 0.296 | -0.53 | 20 | 0.57 | -1.00 | 4.7 | +0.95 rev_1d | +0.91 rx_fund_rev1_k25 | +0.8 -0.4 -1.6 -1.6 +0.9 -0.9 -1.1 -0.1 | no |
| rx_fund_pmom12_1_fm | 0.77 | 0.84 | 0.053 | 0.37 | 5 | 0.53 | -0.01 | 4.1 | +0.75 mom_12_1 | +0.95 rx_fund_pmom12_1_fm_k25 | +0.2 +0.8 +0.8 +1.2 -1.5 +0.1 +0.9 +0.3 | yes |
| rx_fund_pmom12_1_fm_bar | 0.77 | 0.80 | 0.067 | 0.03 | 5 | 0.11 | -0.14 | 3.3 | +0.37 frog | +0.79 rx_fund_pmom12_1_fm | +0.5 +0.5 +0.3 +1.0 -1.7 -1.0 +0.9 -0.0 | yes |
| rx_fund_rev2_k25_xown | 0.68 | 1.23 | 0.203 | -0.84 | 20 | 0.02 | -0.91 | 4.3 | +0.20 rev_ind_hedged_21d | +0.48 rx_fund_rev1_ops_xown | -0.7 +0.4 -0.9 -2.5 +0.9 -1.7 -0.4 -1.9 | yes |
| rx_fund_pmom12_1_fm_k25 | 0.63 | 0.67 | 0.039 | 0.33 | 10 | 0.52 | -0.06 | 4.0 | +0.75 mom_12_1 | +0.95 rx_fund_pmom12_1_fm | -0.4 +0.4 +0.6 +1.6 -1.2 -0.2 +1.1 +0.3 | no |
| rx_fund_pmom126_k25 | 0.54 | 0.66 | 0.036 | 0.22 | 10 | 0.39 | -0.04 | 3.4 | +0.61 hi52 | +0.96 rx_fund_pmom126_k50 | +0.3 +0.6 +0.8 +0.6 -1.1 -0.6 +1.1 +0.1 | yes |
| rx_fund_pmom126_k50 | 0.51 | 0.68 | 0.035 | 0.22 | 10 | 0.39 | -0.03 | 3.4 | +0.61 hi52 | +0.96 rx_fund_pmom126_k25 | +0.1 +0.7 +0.6 +0.6 -1.3 -0.3 +0.9 +0.3 | no |
| rx_fund_pmom12_1_k50 | 0.51 | 0.56 | 0.035 | 0.25 | 5 | 0.54 | -0.14 | 3.6 | +0.72 mom_12_1 | +0.93 rx_fund_pmom12_1_out_k25 | -0.1 -0.6 -0.5 +0.9 -1.2 +0.8 +1.4 +0.3 | yes |
| rx_fund_pmom12_1_sic_k25 | 0.49 | 0.60 | 0.031 | 0.16 | 10 | 0.04 | 0.19 | 1.5 | -0.13 abn_volume | +0.51 rx_fund_pmom12_1_sic_k25_xown | -0.7 +0.8 +1.6 -0.4 -0.3 -0.1 +0.9 -0.5 | no |
| rx_fund_pmom126_out_k25 | 0.40 | 0.59 | 0.036 | 0.05 | 10 | 0.33 | -0.24 | 3.4 | +0.56 frog | +0.92 rx_fund_pmom126_k25 | -0.1 +0.5 +0.2 +0.5 -1.0 -0.6 +0.3 +0.4 | no |
| rx_fund_pmom12_1_k50_xown | 0.40 | 0.47 | 0.036 | 0.01 | 5 | 0.17 | -0.04 | 1.8 | +0.23 gross_prof | +0.83 rx_fund_pmom12_1_out_k25_xown | -0.3 -1.0 -1.0 +0.2 -0.9 -0.2 +1.8 +0.8 | yes |
| rx_fund_pmom12_1_debt | 0.39 | 0.38 | 0.038 | 0.01 | 5 | 0.35 | -0.33 | 3.7 | +0.54 mom_12_1 | +0.76 rx_fund_pmom12_1_k50 | -2.0 +1.6 -1.8 +0.8 -2.3 +1.4 +1.0 +0.4 | no |
| rx_fund_pmom12_1_macro | 0.38 | 0.45 | 0.037 | 0.01 | 20 | 0.34 | -0.44 | 2.6 | +0.60 mom_12_1 | +0.75 rx_fund_pmom12_1_fm_k25 | -0.3 +1.5 +0.6 +0.5 -2.3 -0.7 +0.9 +0.2 | no |
| rx_fund_pmom12_1_out_k25 | 0.35 | 0.34 | 0.030 | 0.08 | 10 | 0.48 | -0.33 | 3.2 | +0.66 mom_12_1 | +0.93 rx_fund_pmom12_1_k50 | -0.4 -0.6 -0.9 +1.0 -1.7 +0.8 +1.3 +0.4 | no |
| rx_fund_pmom63_ops | 0.35 | 0.60 | 0.039 | -0.12 | 20 | 0.11 | -0.19 | 1.9 | +0.37 mom_ind_1m | +0.55 rx_fund_pmom126_k25 | +0.8 -0.8 -0.5 +0.4 -0.5 -0.1 +0.8 -1.2 | no |
| rx_fund_pmom12_1_out_k25_xown | 0.32 | 0.26 | 0.026 | -0.01 | 20 | 0.20 | -0.10 | 2.0 | +0.30 gross_prof | +0.83 rx_fund_pmom12_1_k50_xown | -0.7 -0.6 -1.0 +0.6 -1.5 +0.3 +1.6 +0.9 | no |
| rx_fund_pmom12_1_in_k25 | 0.24 | 0.35 | 0.032 | -0.04 | 10 | 0.07 | -0.22 | 3.9 | +0.30 mom_ind_12_1 | +0.48 rx_fund_pmom12_1_k50 | +0.1 -0.5 -1.0 +0.5 -0.4 +0.5 +0.9 -0.8 | no |
| rx_fund_pmom12_1_sic_k25_xown | -0.10 | -0.16 | 0.027 | -0.29 | 20 | 0.72 | 0.18 | -2.9 | -0.84 mom_12_1 | +0.87 rx_fund_pmom12_1_in_k25_xown | -0.7 -0.1 +1.0 -1.4 +0.3 -1.0 +0.1 +0.1 | no |
| rx_fund_valgap_np_in | -0.17 | -0.13 | 0.026 | -0.37 | 2 | 0.80 | -0.41 | -2.0 | +0.91 value_composite | +0.73 rx_fund_pmom12_1_sic_k25_xown | +0.3 +1.3 -0.5 -1.3 +1.6 -1.4 -1.7 -0.8 | no |
| rx_fund_pmom12_1_in_k25_xown | -0.21 | -0.20 | 0.027 | -0.42 | 20 | 0.65 | -0.17 | -2.3 | -0.81 mom_12_1 | +0.87 rx_fund_pmom12_1_sic_k25_xown | -0.6 -0.4 -0.9 -1.4 +0.2 -1.1 +0.4 +0.1 | no |

Removed, and why: `rev2_k10`, `rev2_k25` and `rev2_out_k25` (P&L correlation 0.99-1.00 with `rev2_k50`); `rev1_k25` (0.94-0.97 with `rev1_ops`/`rev2_k50`, lower gross); `pmom126_k50` (0.96 with `pmom126_k25`); `pmom12_1_fm_k25` (0.95 with `pmom12_1_fm`); `pmom126_out_k25`, `pmom12_1_out_k25`, `pmom12_1_debt`, `pmom12_1_macro`, `pmom63_ops`, `pmom12_1_in_k25` and `pmom12_1_out_k25_xown` (weak gross, 0.35-0.40, and dominated by a kept sibling); `pmom12_1_in_k25_xown`, `pmom12_1_sic_k25_xown` and `valgap_np_in` (negative gross). The SIC comparators `rev1_sic_k10` (0.95 with `rev_1d`) and `pmom12_1_sic_k25` were evaluated only for the comparison and are not fund alphas.

## 4. What worked, what didn't

**Does fundamental similarity give a better peer set than SIC? Yes, for both bets, but most of the gain is a better proxy for own reversal or for momentum.**

- **Short reversal.** The 1-day spread against fundamental peers has gross Sharpe 1.25-1.33 (`rev1_ops`, `rev1_style`, `rev1_k25`), against 0.82 for the same expression on SIC k=10 peers (`rev1_sic_k10`). The residual IC agrees: SIC rt1 is 0.1, fund_all is 2.0-2.6, fund_ops 2.3, style 2.8. Fundamental peers that sit in *other* industries work as well as all fundamental peers (rt1 2.2-2.5 at w=2; `rev2_out_k25` gross 1.07 vs `rev2_k50` 1.08). Same-SIC fundamental peers are weaker (rt1 0.9-1.3). So the useful part of the peer set is cross-industry. But the P&L correlation with library reversal (`rev_1d`, `rev_resid_5d`) is 0.87-0.92, and turnover is about 0.29 a day (0.21 for w=2). At 5 bps a side these lose money (net -0.2 to +0.06).
- **The peer leg alone is genuinely new.** Residualising the 1-day spread on the name's own return leaves the peer return orthogonal to own (`rev1_ops_xown`: gross 0.94, gross h0 1.21, turnover 0.28, max library correlation 0.14, style RÂ² 0.02). It is a *1-day propagation* from fundamental peers, and the most orthogonal fast signal found here. Net is very negative (-1.5), because it trades daily.
- **Propagation (peer momentum).** Peers' 6- and 12-1-month residual returns predict at 1-21 days (rt 2-3), but plain versions are mostly momentum: P&L correlation 0.6-0.75 with `mom_12_1`/`frog`/`hi52`, style RÂ² 0.4-0.55. Neutralising to all Barra styles (`pmom12_1_fm_bar`) keeps the gross (0.77) but drops library correlation to 0.37. Residualising peer momentum on the name's *own* 12-1 return (`pmom12_1_fm_xown`) keeps gross 0.83, turnover 0.05, max library correlation 0.15, style RÂ² 0.08. This is the cleanest "relationship" alpha in the area. It only works on the fundamental + macro-beta graph: the same residualisation on SIC or same-SIC peers turns negative (-0.10/-0.21) and becomes anti-momentum (-0.8 correlation with `mom_12_1`), because within-industry peer momentum is almost the name's own momentum.
- **Combining the two legs works best.** Short-horizon spread reversal plus slow peer momentum on the same graph (`revmom_fm`: gross 1.22, net 0.49, turnover 0.10; `revmom_fm_xown`: gross 1.26, net 0.33, library correlation 0.37) diversifies each leg. It is the only family with positive net in most years.
- **Macro-beta and debt-structure graphs on their own were weak.** The `macro` graph gives no reversal edge (rt1 0.8) and weak momentum (`pmom12_1_macro` gross 0.38). The debt graph is the same: `pmom12_1_debt` gross 0.39, with very unstable years. Their value is as an *additional block*: the fundamental + macro graph beats fundamentals alone for 12-1 propagation (`pmom12_1_fm` 0.77 vs `pmom12_1_k50` 0.51).
- **Failed:** z-scored, hedged-residual and OU versions of the spread (residual IC near zero or negative on every graph; OU down to rt1 -2.4); 21-day peer momentum; big-move-only spreads (raw IC weak, residual IC strongly negative, because own reversal over-predicts on big moves); valuation gaps against non-price peers. The valuation gap has the wrong sign in 2012-2019 (rt about -2): cheap-versus-peers underperformed, as value did. Its P&L correlation with `value_composite` is 0.91 (signal correlation 0.45-0.65 depending on the graph), so it is just value. Long-window spreads (63-252 days) were negative, i.e. relative momentum continued, not reverted.

**Why.** Fundamental neighbours share business-model risk across SIC lines (the 73% of fundamental edges that are cross-industry). Daily non-fundamental moves against such a basket revert, as they do against any good hedge basket. The slow peer momentum is a mix of style momentum and a characteristic-level drift; once own momentum is removed, a small but orthogonal part remains.

**Pitfalls and data notes**
- **Interest coverage is not available.** `fund.ITEMS` has no interest expense and no short-term debt item, so I skipped interest coverage. "Short-term debt share" is approximated by current liabilities / total liabilities, and debt maturity is not observed.
- **Fundamentals in the first in-sample years are thin.** XBRL coverage starts in 2009-2011, so a name needs 60% of its features to get edges. That is why fundamental graphs cover about 840-900 names a day, against about 980 for macro and style graphs.
- **The 12-1 propagation and the growth feature use data a year back.** Both are known by t.
- **Macro betas use the FRED close series through `veyra.macro.asof`.** A day's change is only used once it is known (window ending at t-1). DTWEXBGS starts in 2006, so the first betas are fine for the 2012+ window.
- **The style graph uses `risk.exposure` at t.** Exposures of exactly 0 (missing) are treated as missing.
- **In-sample selection.** k, scope and window were chosen on in-sample screens. The yearly Sharpe varies widely (2016 is bad for every propagation variant), and IS 2012-2019 is all we looked at.

**Ideas not done:** interest-coverage and debt-maturity graphs (they need new XBRL tags: `InterestExpense`, `DebtCurrent`, `LongTermDebtMaturities...`); peer momentum conditioned on edge age or similarity rank; event-day propagation (peers' earnings days on the fundamental graph); a cross-industry-only version of `revmom_fm`; reversal on the fundamental graph with the hold extended to cut turnover (e.g. 5-day EWM of the 1-day spread as its own alpha).

## 5. Top 3

1. **`rx_fund_revmom_fm_xown`** (gross 1.26, gross h0 1.59, net 0.33, turnover 0.09). Fundamental + macro-beta peers: 2-day spread reversal plus peer 12-1 momentum orthogonal to own. Max library correlation 0.37 (`rev_5d`), style RÂ² 0.16. The non-xown version `rx_fund_revmom_fm` has the higher net (0.49, gross 1.22) but 0.65 correlation with `mom_12_1`.
2. **`rx_fund_pmom12_1_fm_xown`** (gross 0.83, net 0.23, turnover 0.05). The slow, orthogonal propagation leg: max library correlation 0.15, style RÂ² 0.08.
3. **`rx_fund_rev1_ops_xown`** (gross 0.94, gross h0 1.21, turnover 0.28, net -1.54). 1-day peer propagation orthogonal to own return, from operating-profile peers. Max library correlation 0.14, so it is new information, but it needs slowing down. For raw gross, `rx_fund_rev1_ops` (gross 1.33, turnover 0.29) is the best, but it is 0.87 correlated with `rev_1d`.
