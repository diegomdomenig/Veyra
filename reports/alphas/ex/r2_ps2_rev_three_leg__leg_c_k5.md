# r2_ps2_rev_three_leg__leg_c_k5

Minus the VWAP -> close leg, 2^(-j/2) over the 5 newest full days (close panel).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.16 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.34 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 12.9% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.68% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.08 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.21 | 0.89 |
| residual Sharpe after momentum and reversal | 1.16 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.10 |
| rank IC x 100 | 0.07 | 0.13 |
| IC t-stat | 0.58 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.27 |
| Sharpe, gross, best-net half-life | 0.73 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.09 |
| best-net half-life | 20 | 10 |
| style R² | 0.50 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.31 | **1.16** | -0.02 | 0.50 | 0.62 |
| unsmoothed (h0) | 1.21 | 0.96 | -0.02 | 0.48 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | 0.03 | -0.11 | 0.05 | 0.29 | -0.37 | -0.48 | -0.17 | -0.22 | 0.19 | 0.29 | 0.23 | 0.21 | -0.08 | 0.50 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 1.21 | -6.24% | 8.96% | 71.1% |
| 2 | -0.72 | 1.31 | -1.72% | 4.60% | 36.5% |
| 5 | -0.22 | 1.21 | -0.51% | 3.13% | 24.8% |
| 10 | -0.03 | 1.02 | -0.07% | 2.27% | 18.0% |
| 20 | -0.03 | 0.73 | -0.07% | 1.63% | 12.9% |
| 40 | -0.10 | 0.44 | -0.27% | 1.18% | 9.4% |
| 60 | -0.15 | 0.31 | -0.40% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.12 | 0.08 | -0.03 | 0.02 | 0.04 | -0.11 | -0.00 | -0.05 | 0.08 | 0.20 | 0.12 | 0.07 | 0.04 | 0.05 | -0.03 | -0.10 | -0.09 | -0.20 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.08 | -2.28 | 1.86 | -4.43 | 1.60 | 0.54 |
| 2013 | 0.25 | 2.24 | -2.00 | 2.84 | -5.11 | 0.57 | -0.82 |
| 2014 | -0.18 | 1.01 | -1.67 | -0.33 | -5.59 | 0.21 | -0.82 |
| 2015 | 0.45 | 1.75 | -0.74 | 2.30 | -2.71 | -0.50 | -1.25 |
| 2016 | -0.31 | 0.50 | -2.22 | 0.73 | -4.02 | 0.40 | -0.70 |
| 2017 | 0.26 | 1.04 | -2.07 | 1.21 | -5.07 | 0.39 | -0.57 |
| 2018 | 0.01 | -0.00 | -3.30 | 0.67 | -5.36 | -0.57 | -1.50 |
| 2019 | -0.48 | 0.74 | -2.17 | -0.73 | -6.62 | 1.71 | 0.84 |
| 2020 | 0.67 | 2.30 | 1.35 | 2.66 | 0.96 | 1.19 | 0.78 |
| 2021 | -0.24 | 2.19 | 0.38 | 0.82 | -2.48 | 1.92 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.31

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.09% against 3.13%).
- Against the market: long side 1.88% a year (Sharpe 1.41), short side 1.24% (Sharpe 1.06; positive = its names lagged the market); long share 60%. Raw: long 9.76%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.84% | 0.74 | 0.34 |
| mid | 44% | 1.38% | 1.24 | 0.34 |
| high | 29% | 0.90% | 0.84 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.049% | -1.6% | 2328 |
| CZR@2012-02-08 |  | -0.040% | -1.3% | 1823 |
| WRLD@2004-01-02 | WRLD | 0.036% | 1.1% | 2517 |
| PCR@2004-01-02 | TPC | 0.034% | 1.1% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.034% | -1.1% | 695 |
| PBYI@2012-10-19 | PBYI | -0.029% | -0.9% | 1951 |
| ONCE@2015-01-30 |  | -0.029% | -0.9% | 982 |
| SIG@2004-11-16 | SIG | 0.028% | 0.9% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.026% | 0.8% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 0.8% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00134 | 199.7% | -0.2678% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00143 | 171.6% | 0.2457% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1770% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1587% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00131 | 120.1% | -0.1578% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1426% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00123 | 109.7% | 0.1347% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00163 | 81.1% | -0.1324% | -0.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00129 | 101.1% | 0.1309% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1263% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.92% against 2.97%).
- Against the market: long side 1.68% a year (Sharpe 1.21), short side 1.30% (Sharpe 1.08; positive = its names lagged the market); long share 56%. Raw: long 9.56%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.86% | 0.77 | 0.34 |
| mid | 46% | 1.38% | 1.20 | 0.34 |
| high | 24% | 0.73% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.036% | -1.2% | 2327 |
| PCR@2004-01-02 | TPC | 0.034% | 1.2% | 2517 |
| CZR@2012-02-08 |  | -0.034% | -1.1% | 1819 |
| GME@2004-01-02 | GME | -0.030% | -1.0% | 2285 |
| BAS@2005-12-09 | BAS | 0.030% | 1.0% | 1383 |
| FLXN@2014-02-12 |  | 0.029% | 1.0% | 1231 |
| LAZ@2005-05-05 | LAZ | 0.029% | 1.0% | 2517 |
| WTW@2004-01-02 | WW | -0.026% | -0.9% | 2411 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 901 |
| WATT@2014-03-28 | WATT | 0.025% | 0.8% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2854% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00094 | 199.7% | -0.1877% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1766% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00123 | 134.8% | 0.1656% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1608% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1487% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1415% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1388% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1350% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00125 | 99.8% | -0.1250% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.21 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **77,989**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
