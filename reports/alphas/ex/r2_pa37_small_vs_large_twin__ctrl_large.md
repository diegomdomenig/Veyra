# r2_pa37_small_vs_large_twin__ctrl_large

Control (the catalogue's comparison): the same construction for tier-L stocks against tier-L candidates, scored on tier L.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 13.6% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.14% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.83 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.89 | 0.75 |
| residual Sharpe after momentum and reversal | 0.85 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.84 |
| rank IC x 100 | 0.17 | 0.17 |
| IC t-stat | 1.21 | 1.04 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.06 |
| Sharpe, gross, best-net half-life | 0.70 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.09 | **0.85** | -0.05 | 0.61 | 0.69 |
| unsmoothed (h0) | 0.89 | 0.43 | -0.01 | 0.63 | 0.81 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.32 | -0.06 | -0.08 | 0.08 | 0.19 | -0.50 | -0.37 | -0.15 | -0.33 | 0.24 | 0.32 | 0.24 | 0.24 | -0.13 | 0.53 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.89 | -5.51% | 7.60% | 60.3% |
| 2 | -0.53 | 1.09 | -1.46% | 4.24% | 33.6% |
| 5 | -0.13 | 1.04 | -0.36% | 3.04% | 24.1% |
| 10 | 0.00 | 0.87 | 0.00% | 2.28% | 18.1% |
| 20 | 0.07 | 0.70 | 0.22% | 1.72% | 13.6% |
| 40 | 0.03 | 0.48 | 0.10% | 1.31% | 10.4% |
| 60 | -0.02 | 0.36 | -0.08% | 1.13% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.25 | 0.26 | 0.23 | 0.17 | 0.06 | 0.09 | 0.03 | -0.03 | -0.06 | -0.09 | -0.12 | -0.11 | -0.06 | -0.07 | 0.02 | -0.03 | -0.13 | -0.14 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.70 | -0.99 | 1.46 | -3.73 | 2.25 | 1.44 |
| 2013 | 0.83 | 2.77 | -0.64 | 3.43 | -3.13 | 1.05 | 0.08 |
| 2014 | -0.16 | 0.47 | -1.69 | -0.41 | -4.67 | -0.48 | -1.25 |
| 2015 | -0.06 | -0.05 | -2.16 | 0.21 | -4.03 | -1.32 | -1.98 |
| 2016 | 0.06 | 1.78 | -0.60 | 1.06 | -2.94 | 2.80 | 1.91 |
| 2017 | 0.30 | 1.48 | -1.59 | 1.26 | -4.27 | 0.61 | -0.37 |
| 2018 | -0.16 | 0.48 | -1.97 | 0.34 | -4.09 | -0.84 | -1.60 |
| 2019 | -0.37 | 0.93 | -1.12 | -0.19 | -4.05 | 1.96 | 1.18 |
| 2020 | 0.66 | 1.52 | 0.73 | 1.64 | 0.21 | 0.66 | 0.32 |
| 2021 | 0.36 | 1.45 | 0.28 | 1.11 | -1.08 | 1.28 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.09

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.08% against 3.03%).
- Against the market: long side 1.27% a year (Sharpe 0.59), short side 1.75% (Sharpe 0.74; positive = its names lagged the market); long share 42%. Raw: long 9.15%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.60 | 0.00 |
| mid | 41% | 1.23% | 1.09 | 0.33 |
| high | 60% | 1.82% | 0.86 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | 0.055% | 1.8% | 1952 |
| UAUA@2006-02-02 | UAL | 0.050% | 1.7% | 2497 |
| TDSC@2004-01-02 | DDD | -0.047% | -1.6% | 1766 |
| LBTYK@2005-09-07 | LBTYK | 0.042% | 1.4% | 1790 |
| MOH@2004-01-02 | MOH | 0.039% | 1.3% | 2138 |
| CXO@2007-08-03 |  | 0.039% | 1.3% | 2263 |
| ADS@2004-01-02 | ADS | -0.038% | -1.3% | 2482 |
| MRNA@2018-12-07 | MRNA | -0.037% | -1.2% | 522 |
| NXPI@2010-08-06 | NXPI | 0.037% | 1.2% | 2475 |
| SDRL@2010-04-15 | SDRL | -0.037% | -1.2% | 991 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00237 | 108.0% | -0.2559% | -0.8% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00362 | 53.2% | -0.1925% | -0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00215 | -84.5% | 0.1819% | 0.6% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00199 | 87.0% | 0.1729% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1708% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00241 | 65.5% | -0.1576% | -0.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00188 | 83.0% | 0.1558% | 0.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00201 | 71.9% | -0.1443% | -0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00194 | 73.1% | 0.1420% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00139 | 95.2% | -0.1325% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.38% against 2.34%).
- Against the market: long side 0.93% a year (Sharpe 0.44), short side 1.41% (Sharpe 0.58; positive = its names lagged the market); long share 40%. Raw: long 8.81%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.33 | 0.00 |
| mid | 41% | 0.96% | 0.90 | 0.33 |
| high | 59% | 1.39% | 0.69 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.081% | -3.5% | 2254 |
| DB@2004-01-02 | DB | -0.060% | -2.6% | 2402 |
| CLVS@2011-11-16 | CLVS | 0.050% | 2.1% | 1638 |
| PLCE@2004-01-02 | PLCE | -0.045% | -1.9% | 1720 |
| THC@2004-01-02 | THC | -0.044% | -1.9% | 2362 |
| CRZO@2004-01-02 |  | 0.043% | 1.9% | 2009 |
| CLF@2004-01-02 | CLF | -0.043% | -1.8% | 2201 |
| CD@2004-01-02 | CAR | -0.040% | -1.7% | 2197 |
| W@2014-10-02 | W | -0.039% | -1.7% | 1554 |
| UAUA@2006-02-02 | UAL | 0.039% | 1.7% | 2484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1633% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00150 | 108.0% | -0.1622% | -0.7% |  |
| 2020-03-26 | SIG@2004-11-16 | SIG | 0.00529 | 29.9% | 0.1580% | 0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00181 | -84.5% | 0.1531% | 0.7% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00154 | 98.0% | -0.1513% | -0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00171 | 87.0% | 0.1486% | 0.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00191 | 68.6% | -0.1309% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00194 | 65.5% | -0.1273% | -0.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00187 | 67.6% | 0.1266% | 0.5% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00267 | 47.1% | -0.1259% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.08 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **81,083**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
