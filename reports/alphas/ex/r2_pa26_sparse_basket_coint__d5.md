# r2_pa26_sparse_basket_coint__d5

Short reading: minus the 5-session change of the frozen basket spread over its daily-change sd x sqrt 5, on the eligible names.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.17** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.00 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.25 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 13.8% |
| cost-model cost a year | 4.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.84% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.05 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.97 | 0.93 |
| residual Sharpe after momentum and reversal | 1.00 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.11 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.12 | -0.14 |
| P&L t-stat, gross, unsmoothed | 2.34 | 2.11 |
| Sharpe, gross, best-net half-life | 0.89 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.17 | **1.00** | -0.08 | 0.34 | 0.46 |
| unsmoothed (h0) | 0.97 | 0.58 | -0.01 | 0.44 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | -0.02 | -0.12 | 0.09 | 0.22 | -0.44 | -0.37 | -0.11 | -0.34 | 0.18 | 0.25 | 0.19 | 0.18 | -0.09 | 0.48 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.79 | 0.97 | -5.80% | 7.57% | 60.1% |
| 2 | -1.11 | 1.16 | -2.22% | 4.29% | 34.0% |
| 5 | -0.57 | 1.17 | -1.10% | 3.13% | 24.9% |
| 10 | -0.32 | 1.04 | -0.63% | 2.43% | 19.3% |
| 20 | -0.08 | 0.89 | -0.16% | 1.74% | 13.8% |
| 40 | -0.18 | 0.49 | -0.41% | 1.26% | 10.0% |
| 60 | -0.15 | 0.41 | -0.35% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.05 | 0.01 | -0.03 | -0.07 | -0.05 | -0.03 | -0.01 | -0.01 | 0.01 | -0.01 | 0.01 | -0.02 | 0.00 | 0.03 | -0.12 | -0.17 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.81 | 0.16 | 3.35 | -3.47 | 2.46 | 1.30 |
| 2013 | 0.04 | 0.46 | -2.94 | 1.88 | -6.82 | 0.52 | -1.11 |
| 2014 | -0.18 | 1.05 | -1.44 | 0.14 | -5.89 | 0.87 | -0.38 |
| 2015 | -0.06 | 0.06 | -2.46 | 0.77 | -5.83 | -0.57 | -1.74 |
| 2016 | -0.33 | 1.89 | -0.65 | -0.17 | -6.09 | 1.99 | 0.70 |
| 2017 | 0.37 | 1.35 | -1.57 | 3.00 | -5.34 | 0.47 | -1.03 |
| 2018 | -0.05 | -0.04 | -2.78 | 1.23 | -5.16 | -0.97 | -2.24 |
| 2019 | -0.44 | -0.30 | -2.65 | -1.20 | -7.45 | 0.14 | -0.95 |
| 2020 | 0.11 | 1.72 | 0.91 | 1.47 | -0.08 | 1.45 | 0.94 |
| 2021 | -0.01 | 2.55 | 1.15 | 1.49 | -1.94 | 1.91 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.17

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.37% against 2.28%).
- Against the market: long side 1.34% a year (Sharpe 1.14), short side 0.94% (Sharpe 0.93; positive = its names lagged the market); long share 59%. Raw: long 9.22%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.34% | 0.38 | 0.32 |
| mid | 40% | 0.92% | 0.99 | 0.34 |
| high | 45% | 1.02% | 1.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.051% | -2.2% | 1822 |
| RETA@2016-05-26 | RETA | -0.035% | -1.5% | 581 |
| INSM@2004-01-02 | INSM | 0.034% | 1.5% | 1968 |
| NVTA@2015-02-12 | NVTA | -0.033% | -1.4% | 657 |
| DSW@2005-06-29 | DBI | 0.033% | 1.4% | 2053 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.4% | 2073 |
| CRC@2014-12-01 | CRC | 0.031% | 1.4% | 934 |
| BOOT@2014-10-30 | BOOT | -0.031% | -1.3% | 1445 |
| NLNK@2011-11-11 | NLNK | 0.029% | 1.3% | 855 |
| W@2014-10-02 | W | -0.028% | -1.2% | 1293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00190 | 281.1% | -0.5353% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2081% | 0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00164 | 112.4% | -0.1838% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00137 | 120.1% | -0.1646% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1642% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1596% | -0.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00180 | -75.9% | 0.1367% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00138 | 92.6% | -0.1274% | -0.6% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00157 | 81.1% | -0.1269% | -0.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00198 | 63.2% | 0.1254% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 71% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.00% against 2.02%).
- Against the market: long side 1.13% a year (Sharpe 0.89), short side 0.90% (Sharpe 0.89; positive = its names lagged the market); long share 56%. Raw: long 9.01%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.54% | 0.57 | 0.32 |
| mid | 33% | 0.66% | 0.66 | 0.33 |
| high | 41% | 0.83% | 0.96 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.051% | 2.5% | 1340 |
| RRR@2016-04-27 | RRR | -0.030% | -1.5% | 1065 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.4% | 1889 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.4% | 1509 |
| LCI@2004-01-02 | LCI | 0.028% | 1.4% | 1230 |
| TEX@2004-01-02 | TEX | 0.028% | 1.4% | 2433 |
| NVAX@2004-01-02 | NVAX | 0.028% | 1.4% | 868 |
| GIII@2004-01-02 | GIII | 0.028% | 1.4% | 2265 |
| INSM@2004-01-02 | INSM | 0.028% | 1.4% | 1898 |
| ATRA@2014-10-16 | ATRA | -0.026% | -1.3% | 1444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 230.9% | 0.3406% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2753% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00121 | 146.0% | 0.1765% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00123 | 121.7% | 0.1493% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00124 | 112.4% | -0.1398% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1337% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1297% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1265% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00139 | -87.3% | -0.1213% | -0.6% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00120 | 99.8% | 0.1200% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.09 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **58,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
