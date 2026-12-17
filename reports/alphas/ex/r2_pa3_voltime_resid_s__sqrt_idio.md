# r2_pa3_voltime_resid_s__sqrt_idio

__sqrt with the volume ratio net of the market's: dv / Vbar10 over its cross-sectional median that day.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.42** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.22 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.50 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 1.08% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.42 | 1.33 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.25 | 1.15 |
| residual Sharpe after momentum and reversal | 1.22 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.42 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.31 | 1.41 |
| P&L t-stat, gross, unsmoothed | 3.15 | 3.19 |
| Sharpe, gross, best-net half-life | 1.28 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.46 |
| best-net half-life | 10 | 20 |
| style R² | 0.28 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.42 | **1.22** | -0.01 | 0.24 | 0.31 |
| unsmoothed (h0) | 1.25 | 0.99 | 0.01 | 0.27 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.31 | -0.01 | -0.08 | 0.05 | 0.16 | -0.10 | -0.43 | 0.01 | -0.19 | 0.06 | 0.15 | 0.11 | 0.04 | -0.03 | 0.28 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 1.25 | -2.45% | 4.33% | 34.4% |
| 2 | 0.02 | 1.42 | 0.03% | 1.99% | 15.8% |
| 5 | 0.32 | 1.39 | 0.50% | 1.41% | 11.2% |
| 10 | 0.39 | 1.28 | 0.61% | 1.16% | 9.2% |
| 20 | 0.38 | 1.13 | 0.64% | 0.99% | 7.9% |
| 40 | 0.34 | 0.96 | 0.62% | 0.86% | 6.9% |
| 60 | 0.31 | 0.85 | 0.59% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.18 | 0.17 | 0.17 | 0.15 | 0.13 | 0.14 | 0.12 | 0.13 | 0.13 | 0.08 | 0.06 | 0.01 | 0.04 | 0.04 | 0.04 | -0.02 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.23 | -0.75 | 1.27 | -2.90 | 1.70 | 0.54 |
| 2013 | 0.26 | 1.11 | -1.26 | 1.40 | -3.40 | 0.72 | -0.73 |
| 2014 | 0.28 | 0.90 | -0.86 | 0.80 | -2.63 | -0.39 | -1.44 |
| 2015 | 0.13 | 1.69 | -0.27 | 1.88 | -2.01 | 0.10 | -1.08 |
| 2016 | -0.16 | 0.50 | -1.09 | -0.03 | -3.28 | 1.39 | 0.37 |
| 2017 | 0.31 | 1.83 | -0.39 | 1.63 | -3.08 | 2.73 | 1.39 |
| 2018 | 0.33 | 2.34 | 0.56 | 3.11 | -0.47 | 0.94 | -0.18 |
| 2019 | -0.35 | 0.38 | -1.54 | -0.32 | -4.30 | 1.22 | 0.07 |
| 2020 | 0.13 | 1.75 | 1.05 | 1.52 | 0.26 | 1.65 | 1.19 |
| 2021 | 0.11 | 2.93 | 1.73 | 2.26 | -0.05 | 2.97 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.42

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.31% against 2.27%).
- Against the market: long side 1.14% a year (Sharpe 1.33), short side 1.13% (Sharpe 1.34; positive = its names lagged the market); long share 50%. Raw: long 8.99%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.69% | 0.84 | 0.34 |
| mid | 39% | 0.88% | 1.09 | 0.33 |
| high | 31% | 0.70% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 1.7% | 2050 |
| TGI@2004-01-02 | TGI | 0.034% | 1.5% | 2510 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.3% | 1616 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.2% | 2486 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.2% | 1310 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.2% | 2329 |
| WRLD@2004-01-02 | WRLD | 0.026% | 1.1% | 2475 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.1% | 1931 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.1% | 978 |
| ICPT@2004-01-02 | ICPT | -0.025% | -1.1% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00094 | 281.1% | -0.2643% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00084 | 229.0% | -0.1929% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1563% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1361% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1317% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1307% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00099 | 119.6% | 0.1189% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1123% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00048 | 230.9% | -0.1106% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00074 | 146.0% | 0.1083% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.21% against 2.14%).
- Against the market: long side 1.11% a year (Sharpe 1.21), short side 1.03% (Sharpe 1.14; positive = its names lagged the market); long share 52%. Raw: long 8.96%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.80% | 0.95 | 0.34 |
| mid | 30% | 0.64% | 0.76 | 0.33 |
| high | 33% | 0.70% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.7% | 2036 |
| SPWRA@2008-09-30 | SPWR | 0.034% | 1.6% | 2315 |
| SNTA@2007-02-06 | MDGL | 0.031% | 1.5% | 1283 |
| TGI@2004-01-02 | TGI | 0.030% | 1.4% | 2473 |
| NVAX@2004-01-02 | NVAX | 0.030% | 1.4% | 959 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.3% | 1695 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.3% | 1613 |
| SNCR@2006-06-15 | SNCR | -0.026% | -1.2% | 1599 |
| LYB@2010-10-14 | LYB | 0.026% | 1.2% | 2509 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.2% | 2426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00090 | 281.1% | -0.2533% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00069 | 229.0% | -0.1587% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1487% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1349% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1327% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1205% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00060 | 193.5% | -0.1156% | -0.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00141 | 76.6% | 0.1078% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00073 | 146.0% | 0.1065% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00061 | 171.6% | 0.1047% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **3,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
