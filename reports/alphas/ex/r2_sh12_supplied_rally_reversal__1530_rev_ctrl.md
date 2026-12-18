# r2_sh12_supplied_rally_reversal__1530_rev_ctrl

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; Control: -z1530 (two-sided reversal of the day's move to 15:30).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.43 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.92 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.77 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 28.7% |
| cost-model cost a year | 9.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / 0.98% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.52 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.55 | 0.17 |
| residual Sharpe after momentum and reversal | 0.43 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.55 |
| rank IC x 100 | 0.59 | 0.61 |
| IC t-stat | 3.39 | 2.92 |
| P&L t-stat, gross, unsmoothed | 1.56 | 0.56 |
| Sharpe, gross, best-net half-life | 0.59 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.27 |
| best-net half-life | 20 | 40 |
| style R² | 0.71 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.86 | **0.43** | -0.06 | 0.97 | 0.71 |
| unsmoothed (h0) | 0.55 | 0.30 | 0.04 | 0.28 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.08 | -0.11 | 0.08 | 0.23 | -0.33 | -0.70 | -0.07 | -0.32 | 0.17 | 0.28 | 0.16 | 0.18 | -0.03 | 0.71 | -1.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.61 | 0.55 | -15.27% | 16.84% | 133.7% |
| 2 | -1.65 | 0.84 | -6.82% | 10.04% | 79.7% |
| 5 | -0.78 | 0.86 | -3.36% | 6.85% | 54.4% |
| 10 | -0.41 | 0.80 | -1.78% | 5.00% | 39.7% |
| 20 | -0.30 | 0.59 | -1.30% | 3.62% | 28.7% |
| 40 | -0.33 | 0.32 | -1.47% | 2.66% | 21.1% |
| 60 | -0.39 | 0.17 | -1.75% | 2.25% | 17.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | -0.04 | -0.04 | 0.10 | -0.19 | -0.15 | -0.04 | -0.02 | -0.06 | -0.24 | -0.11 | 0.06 | 0.09 | 0.13 | -0.13 | -0.14 | 0.01 | 0.02 | -0.03 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 2.05 | -1.68 | -0.37 | -10.73 | 2.29 | 0.72 |
| 2013 | 0.35 | 1.25 | -2.89 | 0.25 | -10.59 | 0.42 | -1.42 |
| 2014 | 0.61 | -0.27 | -2.60 | 0.10 | -7.55 | -0.79 | -1.88 |
| 2015 | 0.91 | 0.52 | -1.74 | 0.91 | -5.88 | -0.54 | -1.58 |
| 2016 | 1.38 | 1.63 | -0.74 | 2.39 | -3.49 | 1.72 | 0.45 |
| 2017 | 0.95 | 1.21 | -2.12 | 1.42 | -7.31 | 0.58 | -0.98 |
| 2018 | 0.36 | 1.92 | -1.18 | 1.40 | -6.94 | 0.35 | -1.07 |
| 2019 | 0.24 | 0.10 | -2.46 | -0.60 | -7.94 | 1.40 | 0.02 |
| 2020 | 0.54 | 1.64 | 0.92 | 0.26 | -2.11 | 1.05 | 0.65 |
| 2021 | 0.74 | 0.33 | -0.88 | 0.64 | -3.32 | 0.37 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.86

- Top 1% of name-days: 57% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.84% against 3.75%).
- Against the market: long side 1.93% a year (Sharpe 0.83), short side 1.82% (Sharpe 0.84; positive = its names lagged the market); long share 52%. Raw: long 9.79%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.35% | 0.86 | 0.33 |
| mid | 36% | 1.35% | 0.82 | 0.34 |
| high | 28% | 1.05% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -1.4% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.048% | -1.3% | 2014 |
| AMC@2013-12-18 | AMC | -0.042% | -1.1% | 1491 |
| IPOA@2017-09-29 | SPCE | -0.034% | -0.9% | 545 |
| INSM@2004-01-02 | INSM | 0.034% | 0.9% | 2055 |
| SUPN@2012-05-01 | SUPN | 0.031% | 0.8% | 1638 |
| ALLK@2018-07-19 | ALLK | 0.030% | 0.8% | 610 |
| MBI@2004-01-02 | MBI | -0.028% | -0.7% | 2517 |
| BZH@2004-01-02 | BZH | 0.027% | 0.7% | 2307 |
| SBGI@2004-01-02 | SBGI | -0.026% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4164% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00323 | 110.5% | 0.3566% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00235 | 134.8% | -0.3167% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00240 | 95.2% | -0.2282% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 130.4% | 0.1914% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00194 | 92.7% | -0.1801% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00139 | 119.6% | 0.1665% | 0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00559 | -29.0% | 0.1619% | 0.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00257 | 61.6% | -0.1581% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00139 | 112.4% | -0.1561% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -26% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.95% against 1.82%).
- Against the market: long side 0.48% a year (Sharpe 0.27), short side 1.34% (Sharpe 0.79; positive = its names lagged the market); long share 26%. Raw: long 8.37%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 1.83% | 1.38 | 0.33 |
| mid | 8% | 0.14% | 0.10 | 0.34 |
| high | -8% | -0.14% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.045% | -2.5% | 2185 |
| BAS@2005-12-09 | BAS | -0.040% | -2.2% | 1383 |
| Z@2011-07-20 | Z | -0.034% | -1.9% | 2391 |
| GES@2004-01-02 | GES | 0.033% | 1.8% | 2517 |
| AMC@2013-12-18 | AMC | -0.031% | -1.7% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.7% | 2013 |
| HNI@2004-01-02 | HNI | 0.029% | 1.6% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.029% | 1.6% | 2517 |
| HIIQ@2013-02-08 |  | -0.028% | -1.5% | 747 |
| PAAS@2004-01-02 | PAAS | 0.027% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2045% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2028% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00072 | 281.1% | -0.2026% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00114 | 171.6% | -0.1962% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00186 | 95.2% | -0.1772% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00150 | 108.0% | 0.1622% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1406% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00091 | 151.2% | -0.1376% | -0.8% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00255 | 53.7% | 0.1372% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1332% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.32 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **35,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
