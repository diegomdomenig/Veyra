# r2_pa3_voltime_resid_s__p75

PA3 with the weight (Vbar / dv)^0.75, clipped to [1/3, 3] (exponent plateau).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.42** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.23 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.50 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.42 | 1.27 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.23 | 1.06 |
| residual Sharpe after momentum and reversal | 1.23 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.33 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.37 | 1.44 |
| P&L t-stat, gross, unsmoothed | 3.17 | 3.11 |
| Sharpe, gross, best-net half-life | 1.20 | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.45 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.42 | **1.23** | -0.01 | 0.24 | 0.31 |
| unsmoothed (h0) | 1.23 | 0.97 | 0.00 | 0.26 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.29 | -0.00 | -0.10 | 0.05 | 0.15 | -0.11 | -0.43 | 0.00 | -0.19 | 0.06 | 0.15 | 0.13 | 0.04 | -0.02 | 0.28 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 1.23 | -2.50% | 4.35% | 34.6% |
| 2 | 0.02 | 1.42 | 0.03% | 1.98% | 15.7% |
| 5 | 0.31 | 1.37 | 0.49% | 1.41% | 11.2% |
| 10 | 0.33 | 1.20 | 0.53% | 1.15% | 9.1% |
| 20 | 0.29 | 1.02 | 0.50% | 0.98% | 7.8% |
| 40 | 0.24 | 0.84 | 0.44% | 0.86% | 6.8% |
| 60 | 0.21 | 0.74 | 0.41% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.15 | 0.20 | 0.19 | 0.18 | 0.16 | 0.13 | 0.14 | 0.12 | 0.14 | 0.14 | 0.07 | 0.06 | 0.02 | 0.04 | 0.04 | 0.04 | -0.02 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.03 | -0.93 | 0.95 | -3.17 | 1.64 | 0.48 |
| 2013 | 0.23 | 1.35 | -1.04 | 1.49 | -3.34 | 0.73 | -0.73 |
| 2014 | 0.33 | 1.14 | -0.67 | 1.04 | -2.57 | -0.14 | -1.18 |
| 2015 | 0.19 | 1.78 | -0.13 | 1.86 | -1.91 | 0.45 | -0.67 |
| 2016 | -0.17 | 0.58 | -1.03 | 0.10 | -3.21 | 1.43 | 0.40 |
| 2017 | 0.41 | 2.47 | 0.22 | 2.33 | -2.45 | 3.08 | 1.73 |
| 2018 | 0.31 | 2.04 | 0.32 | 2.79 | -0.72 | 0.50 | -0.60 |
| 2019 | -0.37 | 0.28 | -1.63 | -0.48 | -4.41 | 1.02 | -0.12 |
| 2020 | 0.16 | 1.52 | 0.83 | 1.34 | 0.08 | 1.32 | 0.88 |
| 2021 | 0.06 | 2.98 | 1.76 | 2.26 | -0.07 | 2.90 | 2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.42

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.29% against 2.27%).
- Against the market: long side 1.07% a year (Sharpe 1.27), short side 1.19% (Sharpe 1.39; positive = its names lagged the market); long share 47%. Raw: long 8.92%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.64% | 0.76 | 0.34 |
| mid | 44% | 0.99% | 1.22 | 0.33 |
| high | 28% | 0.64% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.033% | 1.5% | 2052 |
| TGI@2004-01-02 | TGI | 0.031% | 1.4% | 2508 |
| SNTA@2007-02-06 | MDGL | 0.028% | 1.3% | 1318 |
| WRLD@2004-01-02 | WRLD | 0.028% | 1.2% | 2475 |
| PRTA@2012-12-21 | PRTA | -0.028% | -1.2% | 1927 |
| ICPT@2004-01-02 | ICPT | -0.026% | -1.2% | 2013 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.1% | 2483 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.1% | 984 |
| TLRY@2018-07-19 | TLRY | 0.025% | 1.1% | 588 |
| HRTX@2014-01-23 | HRTX | 0.024% | 1.1% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00099 | 281.1% | -0.2773% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00079 | 229.0% | -0.1819% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1385% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1352% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1294% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1283% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1218% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1186% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00081 | 146.0% | 0.1182% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1087% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.23

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.17% against 2.11%).
- Against the market: long side 1.05% a year (Sharpe 1.16), short side 1.06% (Sharpe 1.15; positive = its names lagged the market); long share 50%. Raw: long 8.91%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.69% | 0.80 | 0.34 |
| mid | 37% | 0.78% | 0.94 | 0.33 |
| high | 30% | 0.64% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.035% | 1.7% | 1298 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.5% | 2314 |
| SNCR@2006-06-15 | SNCR | -0.030% | -1.4% | 1598 |
| INSM@2004-01-02 | INSM | 0.029% | 1.4% | 2037 |
| WATT@2014-03-28 | WATT | 0.027% | 1.3% | 667 |
| TGI@2004-01-02 | TGI | 0.027% | 1.3% | 2466 |
| ICPT@2004-01-02 | ICPT | -0.027% | -1.3% | 1999 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.3% | 974 |
| TEX@2004-01-02 | TEX | 0.025% | 1.2% | 2475 |
| CSTE@2012-03-22 | CSTE | 0.024% | 1.1% | 1668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00093 | 281.1% | -0.2608% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00069 | 229.0% | -0.1578% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1429% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00082 | 168.1% | 0.1373% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1371% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1341% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1219% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1160% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1127% | 0.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00145 | 76.6% | 0.1112% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.08 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **3,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
