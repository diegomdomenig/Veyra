# r2_pa36_slow_twins__b10

PA36 with the weekly correlation (and beta) from non-overlapping 10-session sums.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.77 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.00 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 10.0% |
| cost-model cost a year | 3.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.54% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.81 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.94 | 0.79 |
| residual Sharpe after momentum and reversal | 0.77 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.81 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 0.81 | 0.81 |
| P&L t-stat, gross, unsmoothed | 2.28 | 2.05 |
| Sharpe, gross, best-net half-life | 0.44 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.01 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.00 | **0.77** | -0.11 | 0.55 | 0.63 |
| unsmoothed (h0) | 0.94 | 0.59 | -0.00 | 0.66 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | -0.07 | -0.09 | 0.05 | 0.18 | -0.64 | -0.30 | -0.20 | -0.33 | 0.29 | 0.34 | 0.24 | 0.23 | -0.18 | 0.64 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.94 | -5.60% | 7.79% | 61.8% |
| 2 | -0.74 | 0.98 | -1.98% | 4.36% | 34.6% |
| 5 | -0.29 | 1.00 | -0.77% | 3.19% | 25.3% |
| 10 | -0.11 | 0.92 | -0.28% | 2.49% | 19.8% |
| 20 | -0.10 | 0.64 | -0.28% | 1.80% | 14.2% |
| 40 | -0.08 | 0.44 | -0.23% | 1.26% | 10.0% |
| 60 | -0.08 | 0.33 | -0.26% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.06 | -0.00 | -0.00 | -0.04 | -0.00 | 0.06 | 0.11 | 0.11 | 0.09 | 0.04 | 0.02 | 0.01 | 0.03 | 0.07 | -0.02 | -0.07 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.00 | -0.42 | 1.98 | -3.81 | 2.73 | 1.92 |
| 2013 | 0.52 | 1.29 | -1.32 | 3.22 | -3.94 | 0.08 | -0.74 |
| 2014 | -0.24 | -0.14 | -1.97 | -0.63 | -5.22 | -0.16 | -0.99 |
| 2015 | 0.24 | 0.21 | -1.53 | 0.86 | -3.48 | -0.70 | -1.26 |
| 2016 | -0.38 | 0.91 | -0.92 | -0.35 | -4.56 | 1.11 | 0.42 |
| 2017 | 0.40 | 2.05 | -0.11 | 1.71 | -3.85 | -0.15 | -0.81 |
| 2018 | 0.01 | 0.13 | -1.88 | 0.64 | -4.44 | -0.57 | -1.16 |
| 2019 | -0.34 | 1.72 | -0.12 | -0.55 | -5.40 | 1.41 | 0.80 |
| 2020 | 0.52 | 1.43 | 0.85 | 2.10 | 0.72 | 0.52 | 0.25 |
| 2021 | 0.11 | 1.49 | 0.49 | 0.91 | -1.58 | 0.66 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.00

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.64% against 2.67%).
- Against the market: long side 1.35% a year (Sharpe 0.93), short side 1.33% (Sharpe 0.90; positive = its names lagged the market); long share 50%. Raw: long 9.23%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.34% | 0.34 | 0.31 |
| mid | 54% | 1.44% | 1.37 | 0.33 |
| high | 33% | 0.89% | 0.64 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.047% | 1.8% | 1107 |
| INSM@2004-01-02 | INSM | 0.040% | 1.5% | 1400 |
| PCR@2004-01-02 | TPC | 0.036% | 1.3% | 2021 |
| VECO@2004-01-02 | VECO | 0.030% | 1.1% | 1731 |
| BTE@2006-03-27 | BTE | -0.029% | -1.1% | 959 |
| TDSC@2004-01-02 | DDD | -0.029% | -1.1% | 2061 |
| INSP@2004-01-02 | BCOR | -0.028% | -1.1% | 1339 |
| MOH@2004-01-02 | MOH | 0.028% | 1.1% | 2451 |
| PBF@2012-12-13 | PBF | 0.028% | 1.0% | 1633 |
| MXWL@2004-01-02 | MXWL | -0.028% | -1.0% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00176 | 130.4% | 0.2299% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00190 | 112.4% | -0.2141% | -0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00256 | 74.6% | 0.1909% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00154 | 120.1% | -0.1851% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1455% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1399% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00179 | -75.9% | 0.1358% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00135 | 95.9% | 0.1294% | 0.5% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00215 | 58.0% | 0.1250% | 0.5% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.00245 | -50.2% | -0.1228% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.46% against 2.44%).
- Against the market: long side 1.09% a year (Sharpe 0.76), short side 1.36% (Sharpe 0.90; positive = its names lagged the market); long share 44%. Raw: long 8.97%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.65% | 0.63 | 0.30 |
| mid | 44% | 1.07% | 0.98 | 0.33 |
| high | 30% | 0.73% | 0.56 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.054% | -2.2% | 1275 |
| INSM@2004-01-02 | INSM | 0.044% | 1.8% | 1255 |
| GME@2004-01-02 | GME | -0.044% | -1.8% | 949 |
| TEX@2004-01-02 | TEX | 0.033% | 1.4% | 2475 |
| SLCA@2012-02-01 | SLCA | 0.032% | 1.3% | 1316 |
| DB@2004-01-02 | DB | -0.031% | -1.3% | 2151 |
| MTW@2004-01-02 | MTW | 0.030% | 1.2% | 2315 |
| SABR@2014-04-17 | SABR | 0.030% | 1.2% | 942 |
| VECO@2004-01-02 | VECO | 0.030% | 1.2% | 1541 |
| ITMN@2004-01-02 | ITMN | 0.029% | 1.2% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00127 | 170.8% | 0.2166% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00132 | 146.0% | 0.1922% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00138 | 130.4% | 0.1795% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00139 | 119.6% | 0.1660% | 0.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00168 | 95.9% | 0.1608% | 0.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00253 | -52.4% | -0.1325% | -0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00150 | 85.3% | -0.1277% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00111 | 112.4% | -0.1252% | -0.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00133 | 89.7% | -0.1192% | -0.5% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00145 | 82.0% | 0.1185% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.08 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **77,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
