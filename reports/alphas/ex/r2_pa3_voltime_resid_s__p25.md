# r2_pa3_voltime_resid_s__p25

PA3 with the weight (Vbar / dv)^0.25, clipped to [1/3, 3] (exponent plateau).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.18 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.48 / 1.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.95 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 1.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.38 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.25 | 1.25 |
| residual Sharpe after momentum and reversal | 1.18 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.45 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.31 | 1.43 |
| P&L t-stat, gross, unsmoothed | 2.95 | 3.01 |
| Sharpe, gross, best-net half-life | 1.25 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.46 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.41 | **1.18** | -0.01 | 0.25 | 0.32 |
| unsmoothed (h0) | 1.25 | 0.97 | 0.01 | 0.31 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | -0.01 | -0.08 | 0.05 | 0.18 | -0.06 | -0.41 | 0.04 | -0.20 | 0.08 | 0.16 | 0.12 | 0.12 | -0.02 | 0.27 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 1.25 | -2.24% | 4.24% | 33.7% |
| 2 | 0.07 | 1.41 | 0.11% | 1.96% | 15.6% |
| 5 | 0.32 | 1.36 | 0.50% | 1.40% | 11.1% |
| 10 | 0.37 | 1.25 | 0.60% | 1.15% | 9.2% |
| 20 | 0.37 | 1.10 | 0.62% | 0.99% | 7.9% |
| 40 | 0.34 | 0.95 | 0.62% | 0.87% | 6.9% |
| 60 | 0.32 | 0.86 | 0.63% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.14 | 0.16 | 0.17 | 0.16 | 0.14 | 0.11 | 0.11 | 0.09 | 0.12 | 0.12 | 0.09 | 0.08 | 0.02 | 0.03 | 0.03 | 0.04 | -0.02 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.94 | -0.12 | 2.02 | -2.26 | 2.25 | 1.08 |
| 2013 | 0.25 | 1.20 | -1.18 | 1.45 | -3.33 | 0.40 | -1.12 |
| 2014 | 0.22 | 0.59 | -1.21 | 0.63 | -2.78 | -0.57 | -1.66 |
| 2015 | 0.13 | 1.42 | -0.51 | 1.75 | -2.08 | -0.32 | -1.48 |
| 2016 | -0.05 | 0.88 | -0.79 | 0.46 | -2.93 | 1.41 | 0.36 |
| 2017 | 0.38 | 1.92 | -0.20 | 1.65 | -2.76 | 2.74 | 1.45 |
| 2018 | 0.30 | 2.12 | 0.43 | 2.93 | -0.46 | 0.98 | -0.10 |
| 2019 | -0.46 | 0.00 | -1.85 | -0.71 | -4.55 | 1.02 | -0.10 |
| 2020 | 0.13 | 1.93 | 1.28 | 1.76 | 0.65 | 1.78 | 1.33 |
| 2021 | 0.07 | 2.60 | 1.42 | 1.74 | -0.51 | 2.77 | 1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.41

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.34% against 2.32%).
- Against the market: long side 1.15% a year (Sharpe 1.33), short side 1.17% (Sharpe 1.33; positive = its names lagged the market); long share 49%. Raw: long 9.03%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.66% | 0.75 | 0.34 |
| mid | 36% | 0.84% | 1.05 | 0.33 |
| high | 35% | 0.82% | 1.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.8% | 2051 |
| TGI@2004-01-02 | TGI | 0.037% | 1.6% | 2513 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.3% | 2013 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.3% | 2331 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.2% | 1616 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.1% | 2476 |
| LL@2007-11-09 | LL | 0.025% | 1.1% | 2075 |
| SPLK@2012-04-19 | SPLK | 0.025% | 1.1% | 2184 |
| SEDG@2015-03-26 | SEDG | 0.025% | 1.1% | 1449 |
| TLRY@2018-07-19 | TLRY | 0.024% | 1.0% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2690% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1621% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1349% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1286% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1282% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1173% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1165% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0989% | 0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00104 | 92.6% | -0.0959% | -0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00099 | 95.9% | 0.0954% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 2.30% against 2.26%).
- Against the market: long side 1.19% a year (Sharpe 1.25), short side 1.07% (Sharpe 1.12; positive = its names lagged the market); long share 52%. Raw: long 9.07%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.66% | 0.72 | 0.34 |
| mid | 34% | 0.77% | 0.92 | 0.33 |
| high | 37% | 0.83% | 0.99 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.8% | 2039 |
| TGI@2004-01-02 | TGI | 0.033% | 1.5% | 2477 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.4% | 2327 |
| NVAX@2004-01-02 | NVAX | 0.030% | 1.3% | 957 |
| TEX@2004-01-02 | TEX | 0.028% | 1.2% | 2485 |
| WATT@2014-03-28 | WATT | 0.027% | 1.2% | 667 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.2% | 2425 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.2% | 1613 |
| ICPT@2012-10-11 | ICPT | -0.025% | -1.1% | 2000 |
| LL@2007-11-09 | LL | 0.025% | 1.1% | 2067 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2566% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1492% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1362% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1328% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1242% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1240% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00069 | 168.1% | 0.1160% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00080 | 140.1% | 0.1128% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00092 | 112.2% | -0.1034% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00059 | 171.6% | 0.1009% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **10,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
