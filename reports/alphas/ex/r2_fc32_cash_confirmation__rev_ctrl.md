# r2_fc32_cash_confirmation__rev_ctrl

Control on the __rev book: r = clip(revenue_sue, +-3) / 3 alone, held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.28 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.60 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 5.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.38 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.47 | 0.30 |
| residual Sharpe after momentum and reversal | 0.28 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.43 |
| rank IC x 100 | 0.71 | 0.76 |
| IC t-stat | 5.82 | 5.58 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.95 |
| Sharpe, gross, best-net half-life | 0.53 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.23 |
| best-net half-life | 40 | 60 |
| style R² | 0.75 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.53 | **0.28** | 0.47 | 0.06 | 0.55 |
| unsmoothed (h0) | 0.47 | 0.19 | 0.49 | 0.06 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.20 | 0.04 | -0.03 | 0.08 | 0.66 | -0.10 | 0.52 | 0.08 | -0.43 | -0.42 | -0.27 | -0.32 | 0.58 | 0.75 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.47 | 0.11% | 0.98% | 7.8% |
| 2 | 0.19 | 0.51 | 0.55% | 0.64% | 5.1% |
| 5 | 0.26 | 0.51 | 0.73% | 0.47% | 3.8% |
| 10 | 0.29 | 0.51 | 0.82% | 0.38% | 3.0% |
| 20 | 0.32 | 0.52 | 0.92% | 0.32% | 2.5% |
| 40 | 0.34 | 0.53 | 0.97% | 0.29% | 2.3% |
| 60 | 0.34 | 0.52 | 0.96% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.71 | 0.72 | 0.72 | 0.70 | 0.71 | 0.70 | 0.69 | 0.68 | 0.66 | 0.66 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.67 | 0.66 | 0.65 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.21 | 0.93 | 0.95 | 0.35 | 1.21 | 0.93 |
| 2013 | 0.05 | -1.44 | -1.80 | -2.01 | -2.88 | -1.44 | -1.80 |
| 2014 | 0.60 | 1.83 | 1.44 | 1.19 | 0.28 | 1.83 | 1.44 |
| 2015 | 1.46 | 2.04 | 1.83 | 1.98 | 1.51 | 2.04 | 1.83 |
| 2016 | -0.19 | -1.62 | -1.81 | -1.78 | -2.20 | -1.62 | -1.81 |
| 2017 | 1.46 | 2.36 | 2.13 | 2.65 | 2.07 | 2.36 | 2.13 |
| 2018 | 1.02 | 1.35 | 1.10 | 1.57 | 0.93 | 1.35 | 1.10 |
| 2019 | 0.54 | -0.49 | -0.72 | -0.58 | -1.10 | -0.49 | -0.72 |
| 2020 | 0.91 | 0.73 | 0.61 | 0.53 | 0.29 | 0.73 | 0.61 |
| 2021 | 1.02 | 0.21 | 0.05 | 0.64 | 0.25 | 0.21 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.53

- Top 1% of name-days: -82% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.70% against 1.51%).
- Against the market: long side 1.22% a year (Sharpe 0.67), short side 0.28% (Sharpe 0.18; positive = its names lagged the market); long share 82%. Raw: long 9.09%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.20% | 0.20 | 0.27 |
| mid | 67% | 1.00% | 0.79 | 0.32 |
| high | 20% | 0.30% | 0.21 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.147% | -9.8% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.061% | 4.1% | 2517 |
| STRP@2013-08-01 |  | -0.051% | -3.4% | 565 |
| FTNT@2009-11-18 | FTNT | 0.049% | 3.2% | 2116 |
| CSC@2004-01-02 |  | -0.046% | -3.1% | 1340 |
| CRM@2004-06-23 | CRM | 0.046% | 3.0% | 2517 |
| ANR@2005-02-15 | ANR | -0.046% | -3.0% | 564 |
| GPS@2004-01-02 | GPS | -0.045% | -3.0% | 2517 |
| JCP@2004-01-02 | JCP | 0.043% | 2.9% | 1385 |
| POOL@2004-01-02 | POOL | 0.043% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00311 | 103.9% | -0.3237% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00216 | 134.8% | -0.2910% | -1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00215 | 92.7% | -0.1993% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00286 | 68.6% | -0.1959% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00114 | 151.2% | -0.1719% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00173 | 95.2% | -0.1646% | -1.1% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00318 | 51.7% | -0.1644% | -1.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00221 | 67.9% | -0.1498% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00128 | 112.4% | -0.1443% | -1.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00155 | -92.8% | 0.1441% | 1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -107% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.49% against 1.35%).
- Against the market: long side 1.30% a year (Sharpe 0.73), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 9.17%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.14% | 0.15 | 0.28 |
| mid | 77% | 1.04% | 0.84 | 0.32 |
| high | 12% | 0.16% | 0.11 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.124% | -9.2% | 1858 |
| CRM@2004-06-23 | CRM | 0.058% | 4.3% | 2348 |
| NFLX@2004-01-02 | NFLX | 0.057% | 4.2% | 2322 |
| EDMC@2009-10-02 | EDMC | 0.045% | 3.3% | 106 |
| VPRT@2005-09-30 | CMPR | 0.044% | 3.3% | 2164 |
| ASPS@2009-08-10 | ASPS | -0.041% | -3.1% | 1601 |
| BID@2004-01-02 |  | -0.041% | -3.1% | 1790 |
| W@2014-10-02 | W | 0.041% | 3.0% | 1175 |
| ABMD@2004-01-02 | ABMD | 0.039% | 2.9% | 1929 |
| STRP@2013-08-01 |  | -0.039% | -2.9% | 505 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00537 | 103.9% | -0.5584% | -4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00226 | 134.8% | -0.3048% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00220 | 92.7% | -0.2043% | -1.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00338 | -60.0% | 0.2027% | 1.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00287 | 67.9% | -0.1949% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00179 | 98.0% | 0.1753% | 1.3% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | 0.01016 | 16.6% | 0.1690% | 1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00239 | 68.6% | -0.1641% | -1.2% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00384 | -42.1% | 0.1617% | 1.2% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00852 | 18.8% | -0.1600% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.80 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **79,137**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
