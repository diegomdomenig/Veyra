# r2_pm42_signed_volume_co__daily_nov

Daily form without volume: linear-weighted balance of residual up and down days.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.48 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.52 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 6.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0096 / 6.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.91% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.25 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.43 | 0.20 |
| residual Sharpe after momentum and reversal | 0.48 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.29 |
| rank IC x 100 | 0.96 | 1.14 |
| IC t-stat | 6.33 | 5.66 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.65 |
| Sharpe, gross, best-net half-life | 0.49 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.13 |
| best-net half-life | 60 | 40 |
| style R² | 0.83 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.50 | **0.48** | 0.73 | -0.02 | 0.87 |
| unsmoothed (h0) | 0.43 | 0.27 | 0.73 | -0.02 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.12 | 0.04 | -0.03 | -0.05 | 0.86 | 0.00 | 0.46 | 0.16 | -0.36 | -0.39 | -0.24 | -0.30 | 0.32 | 0.83 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.43 | -0.41% | 1.71% | 13.5% |
| 2 | 0.21 | 0.47 | 0.74% | 0.68% | 5.4% |
| 5 | 0.29 | 0.50 | 1.04% | 0.48% | 3.8% |
| 10 | 0.32 | 0.50 | 1.14% | 0.40% | 3.1% |
| 20 | 0.33 | 0.49 | 1.17% | 0.34% | 2.7% |
| 40 | 0.33 | 0.49 | 1.18% | 0.31% | 2.5% |
| 60 | 0.34 | 0.49 | 1.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | 0.96 | 0.96 | 0.96 | 0.97 | 0.97 | 0.98 | 1.00 | 1.00 | 0.99 | 1.00 | 0.99 | 0.99 | 0.98 | 0.98 | 0.98 | 0.97 | 0.96 | 0.96 | 0.97 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 0.29 | 0.03 | -0.15 | -0.96 | 0.76 | 0.54 |
| 2013 | 0.61 | 0.28 | -0.01 | 0.23 | -0.68 | 0.22 | -0.02 |
| 2014 | 0.57 | -0.55 | -0.87 | -0.22 | -1.21 | -0.29 | -0.57 |
| 2015 | 1.89 | 1.71 | 1.56 | 1.74 | 1.29 | 1.82 | 1.69 |
| 2016 | 0.48 | -0.65 | -0.86 | -0.41 | -1.05 | -0.93 | -1.08 |
| 2017 | 1.09 | 0.73 | 0.51 | 0.66 | -0.06 | 0.96 | 0.76 |
| 2018 | 1.26 | 1.29 | 1.09 | 1.04 | 0.41 | 1.27 | 1.09 |
| 2019 | 0.56 | -0.31 | -0.49 | -0.29 | -0.87 | -0.59 | -0.74 |
| 2020 | 1.50 | 0.73 | 0.62 | 0.63 | 0.32 | 0.79 | 0.69 |
| 2021 | 1.16 | 0.78 | 0.61 | 0.47 | -0.01 | 0.65 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.50

- Top 1% of name-days: -115% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.85% against 1.78%).
- Against the market: long side 0.84% a year (Sharpe 0.44), short side 0.93% (Sharpe 0.52; positive = its names lagged the market); long share 48%. Raw: long 8.71%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.29% | 0.26 | 0.32 |
| mid | 55% | 0.98% | 0.63 | 0.34 |
| high | 28% | 0.51% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.041% | 2.3% | 857 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.1% | 989 |
| AMC@2013-12-18 | AMC | -0.037% | -2.1% | 1491 |
| TSLA@2010-06-29 | TSLA | 0.034% | 1.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.033% | 1.9% | 2328 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.8% | 2331 |
| BCEI@2011-12-15 |  | 0.031% | 1.8% | 1590 |
| STMP@2004-01-02 |  | 0.031% | 1.7% | 2475 |
| CLVS@2011-11-16 | CLVS | 0.029% | 1.6% | 1913 |
| LSCC@2004-01-02 | LSCC | 0.028% | 1.6% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2116% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00132 | 121.7% | -0.1601% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00114 | 140.1% | 0.1599% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1550% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00160 | 95.2% | -0.1526% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00185 | 81.1% | -0.1497% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1421% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1301% | -0.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00181 | 69.6% | 0.1263% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1256% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -137% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.62% against 1.55%).
- Against the market: long side 0.70% a year (Sharpe 0.37), short side 0.83% (Sharpe 0.46; positive = its names lagged the market); long share 46%. Raw: long 8.57%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.10 | 0.32 |
| mid | 61% | 0.94% | 0.60 | 0.34 |
| high | 32% | 0.50% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.040% | 2.6% | 857 |
| ENPH@2012-03-30 | ENPH | 0.039% | 2.5% | 989 |
| TSLA@2010-06-29 | TSLA | 0.036% | 2.3% | 2517 |
| AMC@2013-12-18 | AMC | -0.034% | -2.2% | 1491 |
| STMP@2004-01-02 |  | 0.034% | 2.2% | 2475 |
| BCEI@2011-12-15 |  | 0.033% | 2.1% | 1590 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 2.1% | 2331 |
| AVII@2004-01-02 | SRPT | 0.030% | 2.0% | 2328 |
| UNFI@2004-01-02 | UNFI | 0.030% | 1.9% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.030% | -1.9% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00105 | 199.7% | 0.2095% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00060 | 295.4% | -0.1767% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1688% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1466% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1452% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00108 | 130.0% | -0.1405% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00173 | 81.1% | -0.1404% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1381% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1354% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1190% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 1.02 | 1.24 |

## Trials

Trials in this window, every evaluation counted: **37,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
