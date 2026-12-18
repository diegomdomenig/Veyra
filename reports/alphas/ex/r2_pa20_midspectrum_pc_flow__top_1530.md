# r2_pa20_midspectrum_pc_flow__top_1530

Control: continuation of PCs 1-15 with the partial day t to 15:30 as the newer of the 2 days.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.17 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 12.2% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.77% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.73 |
| residual Sharpe after momentum and reversal | 0.80 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.72 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 0.38 | 0.40 |
| P&L t-stat, gross, unsmoothed | 1.92 | 2.29 |
| Sharpe, gross, best-net half-life | 0.49 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.80** | -0.04 | -0.17 | 0.04 |
| unsmoothed (h0) | 0.61 | 0.80 | -0.04 | -0.17 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.25 | 0.01 | 0.11 | -0.05 | -0.05 | 0.49 | 0.28 | 0.29 | 0.18 | -0.31 | -0.32 | -0.23 | -0.23 | 0.19 | 0.43 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.17 | 0.61 | -10.52% | 12.30% | 97.6% |
| 2 | -1.75 | 0.44 | -5.90% | 7.12% | 56.5% |
| 5 | -1.15 | 0.33 | -3.94% | 4.81% | 38.2% |
| 10 | -0.75 | 0.34 | -2.56% | 3.46% | 27.5% |
| 20 | -0.40 | 0.40 | -1.36% | 2.48% | 19.7% |
| 40 | -0.14 | 0.45 | -0.50% | 1.80% | 14.3% |
| 60 | -0.01 | 0.49 | -0.05% | 1.53% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.06 | -0.25 | 0.00 | 0.07 | -0.01 | 0.09 | 0.11 | 0.16 | 0.11 | 0.07 | -0.01 | -0.04 | 0.08 | 0.28 | 0.08 | 0.04 | -0.17 | -0.19 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.66 | -5.09 | 0.66 | -5.09 | 0.04 | -0.80 |
| 2013 | -0.07 | 0.13 | -7.07 | 0.13 | -7.07 | 0.71 | -0.30 |
| 2014 | 0.29 | 1.86 | -3.36 | 1.86 | -3.36 | 1.77 | 1.23 |
| 2015 | -0.21 | -0.47 | -4.31 | -0.47 | -4.31 | 1.70 | 1.35 |
| 2016 | -0.59 | -0.48 | -4.42 | -0.48 | -4.42 | -0.26 | -0.93 |
| 2017 | 0.07 | 0.39 | -4.18 | 0.39 | -4.18 | 0.59 | -0.07 |
| 2018 | 0.29 | 0.66 | -4.10 | 0.66 | -4.10 | -0.41 | -1.07 |
| 2019 | 0.77 | 1.91 | -2.04 | 1.91 | -2.04 | -0.46 | -1.07 |
| 2020 | -0.05 | 1.06 | -1.02 | 1.06 | -1.02 | 0.86 | 0.58 |
| 2021 | -0.05 | 0.59 | -2.74 | 0.59 | -2.74 | -0.17 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.00% against 2.03%).
- Against the market: long side 0.98% a year (Sharpe 0.55), short side 1.05% (Sharpe 0.56; positive = its names lagged the market); long share 48%. Raw: long 8.86%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.06% | 0.04 | 0.35 |
| mid | 54% | 1.09% | 0.76 | 0.34 |
| high | 43% | 0.88% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.044% | 2.2% | 900 |
| AVAN@2008-04-07 | CLDX | 0.039% | 1.9% | 900 |
| Z@2011-07-20 | Z | 0.034% | 1.7% | 2318 |
| AG@2010-12-15 | AG | -0.034% | -1.7% | 2238 |
| PAAS@2004-01-02 | PAAS | -0.033% | -1.6% | 2517 |
| TKMR@2010-11-15 | ABUS | -0.033% | -1.6% | 440 |
| ACHN@2006-10-26 |  | 0.033% | 1.6% | 986 |
| CROX@2006-02-08 | CROX | 0.032% | 1.6% | 2517 |
| AIR@2004-01-02 | AIR | -0.031% | -1.5% | 2517 |
| EVH@2015-06-05 | EVH | 0.031% | 1.5% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00144 | 171.6% | 0.2468% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2054% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1989% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00131 | 151.2% | -0.1982% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00190 | 91.1% | 0.1728% | 0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00210 | 70.5% | -0.1483% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1465% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00077 | 172.2% | -0.1333% | -0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00156 | -81.4% | 0.1268% | 0.6% | yes |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00189 | 65.2% | 0.1231% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **37,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
