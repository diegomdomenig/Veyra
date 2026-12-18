# r2_pa1_etf_resid_s__broad

PA1 with IWM, MDY and QQQ also allowed as the best-fit ETF (size and growth hedges for small caps).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.84 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 1.00% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.92 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.00 | 0.85 |
| residual Sharpe after momentum and reversal | 0.84 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.97 |
| rank IC x 100 | 0.19 | 0.22 |
| IC t-stat | 1.72 | 1.83 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.18 |
| Sharpe, gross, best-net half-life | 1.07 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.36 |
| best-net half-life | 10 | 10 |
| style R² | 0.31 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **0.84** | 0.00 | 0.31 | 0.33 |
| unsmoothed (h0) | 1.00 | 0.58 | 0.04 | 0.52 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | 0.04 | -0.09 | 0.04 | 0.24 | -0.02 | -0.45 | 0.11 | -0.20 | 0.01 | 0.15 | 0.08 | 0.09 | 0.04 | 0.31 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 1.00 | -1.50% | 3.77% | 30.0% |
| 2 | 0.21 | 1.13 | 0.46% | 1.80% | 14.3% |
| 5 | 0.38 | 1.14 | 0.76% | 1.31% | 10.4% |
| 10 | 0.38 | 1.07 | 0.75% | 1.08% | 8.6% |
| 20 | 0.35 | 0.96 | 0.67% | 0.94% | 7.4% |
| 40 | 0.26 | 0.78 | 0.53% | 0.82% | 6.5% |
| 60 | 0.20 | 0.68 | 0.43% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.20 | 0.17 | 0.18 | 0.18 | 0.15 | 0.13 | 0.09 | 0.09 | 0.10 | 0.09 | 0.10 | 0.06 | 0.09 | 0.09 | 0.07 | 0.04 | 0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.27 | 1.00 | 2.34 | -1.20 | 2.27 | 1.27 |
| 2013 | 0.04 | -0.86 | -2.40 | -0.30 | -4.29 | -0.71 | -1.99 |
| 2014 | 0.26 | -0.23 | -1.30 | -0.26 | -2.84 | -0.64 | -1.51 |
| 2015 | 0.13 | 0.04 | -1.03 | 1.44 | -1.35 | -0.52 | -1.39 |
| 2016 | 0.31 | 2.02 | 1.00 | 1.35 | -1.17 | 2.15 | 1.27 |
| 2017 | 0.15 | 0.90 | -0.46 | 0.49 | -2.94 | 0.99 | -0.14 |
| 2018 | 0.13 | 1.05 | -0.11 | 1.81 | -1.09 | 0.57 | -0.41 |
| 2019 | -0.28 | 1.46 | 0.46 | -0.13 | -2.73 | 1.61 | 0.75 |
| 2020 | 0.43 | 1.96 | 1.60 | 1.96 | 1.28 | 1.96 | 1.61 |
| 2021 | 0.35 | 2.07 | 1.38 | 1.34 | -0.18 | 2.01 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.38% against 2.32%).
- Against the market: long side 1.21% a year (Sharpe 1.17), short side 1.11% (Sharpe 1.02; positive = its names lagged the market); long share 52%. Raw: long 9.09%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.63% | 0.72 | 0.33 |
| mid | 39% | 0.91% | 1.01 | 0.33 |
| high | 34% | 0.78% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.044% | -1.9% | 2006 |
| PTCT@2013-06-20 | PTCT | 0.028% | 1.2% | 1799 |
| WLL@2004-01-02 | WLL | -0.026% | -1.1% | 2031 |
| GKOS@2015-06-25 | GKOS | 0.026% | 1.1% | 1335 |
| INSM@2004-01-02 | INSM | 0.025% | 1.1% | 2055 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1616 |
| ASPS@2009-08-10 | ASPS | 0.025% | 1.1% | 2176 |
| TGI@2004-01-02 | TGI | 0.024% | 1.0% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.024% | -1.0% | 2049 |
| SEDG@2015-03-26 | SEDG | 0.023% | 1.0% | 1446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00116 | 281.1% | -0.3259% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00111 | 193.5% | -0.2141% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1640% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 130.4% | 0.1463% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1405% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1393% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1269% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1124% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00101 | 108.0% | -0.1092% | -0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00117 | 85.8% | -0.1003% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.61% against 2.52%).
- Against the market: long side 1.45% a year (Sharpe 1.18), short side 1.07% (Sharpe 0.78; positive = its names lagged the market); long share 58%. Raw: long 9.33%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.76% | 0.79 | 0.33 |
| mid | 37% | 0.93% | 0.85 | 0.33 |
| high | 33% | 0.83% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.4% | 2036 |
| ICPT@2012-10-11 | ICPT | -0.034% | -1.4% | 1964 |
| LL@2007-11-09 | LL | 0.030% | 1.2% | 1994 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.2% | 1681 |
| GBX@2004-01-02 | GBX | 0.027% | 1.1% | 2514 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.0% | 1614 |
| TK@2004-01-02 | TK | -0.024% | -1.0% | 1739 |
| GKOS@2015-06-25 | GKOS | 0.024% | 0.9% | 1319 |
| VPRT@2005-09-30 | CMPR | 0.024% | 0.9% | 2509 |
| KRYS@2017-09-20 | KRYS | 0.023% | 0.9% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00100 | 281.1% | -0.2818% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1642% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1614% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1523% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1297% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00106 | 121.7% | 0.1289% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1198% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1181% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1170% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00066 | 168.1% | -0.1102% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.09 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **7,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
