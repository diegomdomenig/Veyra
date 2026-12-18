# r2_pm42_signed_volume_co__daily_nov_raw

__daily_nov with the sign of the plain daily return.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.13 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -161% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 6.24 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 6.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.23 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.34 | 0.19 |
| residual Sharpe after momentum and reversal | 0.13 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.29 |
| rank IC x 100 | 0.90 | 1.16 |
| IC t-stat | 6.24 | 5.91 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.61 |
| Sharpe, gross, best-net half-life | 0.36 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.80 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.38 | **0.13** | 0.68 | -0.02 | 0.85 |
| unsmoothed (h0) | 0.34 | 0.00 | 0.68 | -0.01 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.12 | 0.04 | -0.05 | -0.05 | 0.84 | -0.02 | 0.46 | 0.16 | -0.35 | -0.37 | -0.22 | -0.28 | 0.32 | 0.80 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.34 | -0.60% | 1.49% | 11.9% |
| 2 | 0.09 | 0.37 | 0.31% | 0.67% | 5.3% |
| 5 | 0.16 | 0.38 | 0.54% | 0.48% | 3.8% |
| 10 | 0.18 | 0.37 | 0.60% | 0.40% | 3.1% |
| 20 | 0.18 | 0.35 | 0.59% | 0.34% | 2.7% |
| 40 | 0.18 | 0.35 | 0.60% | 0.31% | 2.5% |
| 60 | 0.19 | 0.36 | 0.65% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.90 | 0.90 | 0.91 | 0.92 | 0.92 | 0.94 | 0.95 | 0.94 | 0.94 | 0.94 | 0.93 | 0.93 | 0.92 | 0.91 | 0.91 | 0.91 | 0.90 | 0.90 | 0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -0.24 | -0.58 | -0.46 | -1.28 | 0.17 | -0.08 |
| 2013 | 0.60 | -0.15 | -0.52 | -0.08 | -0.98 | 0.00 | -0.28 |
| 2014 | 0.68 | -0.00 | -0.39 | 0.21 | -0.75 | -0.25 | -0.54 |
| 2015 | 1.79 | 1.88 | 1.69 | 1.81 | 1.37 | 1.79 | 1.64 |
| 2016 | 0.28 | -0.98 | -1.22 | -0.90 | -1.49 | -1.34 | -1.50 |
| 2017 | 0.99 | 0.56 | 0.28 | 0.49 | -0.20 | 0.89 | 0.68 |
| 2018 | 1.19 | 1.43 | 1.16 | 1.30 | 0.69 | 1.29 | 1.09 |
| 2019 | 0.63 | -0.46 | -0.69 | -0.40 | -0.94 | -0.49 | -0.64 |
| 2020 | 1.36 | 0.56 | 0.42 | 0.53 | 0.24 | 0.54 | 0.43 |
| 2021 | 1.32 | 0.54 | 0.35 | 0.32 | -0.14 | 0.70 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.38

- Top 1% of name-days: -161% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.36% against 1.28%).
- Against the market: long side 0.67% a year (Sharpe 0.36), short side 0.59% (Sharpe 0.36; positive = its names lagged the market); long share 53%. Raw: long 8.55%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.10% | -0.09 | 0.33 |
| mid | 68% | 0.87% | 0.57 | 0.34 |
| high | 40% | 0.52% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.050% | -3.9% | 2014 |
| ENPH@2012-03-30 | ENPH | 0.040% | 3.2% | 989 |
| AMC@2013-12-18 | AMC | -0.039% | -3.1% | 1491 |
| AXSM@2015-11-19 | AXSM | 0.038% | 3.0% | 695 |
| PCYC@2004-01-02 |  | 0.037% | 2.9% | 857 |
| PACB@2010-10-27 | PACB | 0.035% | 2.7% | 881 |
| CLVS@2011-11-16 | CLVS | 0.035% | 2.7% | 1913 |
| RUN@2015-08-05 | RUN | 0.035% | 2.7% | 1300 |
| BLUE@2013-06-19 | BLUE | 0.035% | 2.7% | 1868 |
| Z@2011-07-20 | Z | 0.034% | 2.6% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00105 | 281.1% | -0.2959% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2074% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00149 | 130.0% | -0.1935% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00112 | 140.1% | 0.1567% | 1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00186 | 77.5% | 0.1439% | 1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00145 | 97.6% | -0.1420% | -1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00201 | 70.5% | 0.1417% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00092 | 151.2% | -0.1386% | -1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00125 | 109.7% | -0.1372% | -1.1% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00179 | 70.5% | 0.1258% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -190% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.24% against 1.15%).
- Against the market: long side 0.70% a year (Sharpe 0.38), short side 0.44% (Sharpe 0.27; positive = its names lagged the market); long share 61%. Raw: long 8.57%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.15% | -0.12 | 0.33 |
| mid | 72% | 0.83% | 0.54 | 0.34 |
| high | 41% | 0.47% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.044% | -3.9% | 2014 |
| AXSM@2015-11-19 | AXSM | 0.038% | 3.3% | 695 |
| ENPH@2012-03-30 | ENPH | 0.038% | 3.3% | 989 |
| PCYC@2004-01-02 |  | 0.037% | 3.3% | 857 |
| AMC@2013-12-18 | AMC | -0.036% | -3.1% | 1491 |
| RUN@2015-08-05 | RUN | 0.034% | 3.0% | 1300 |
| Z@2011-07-20 | Z | 0.033% | 2.9% | 2391 |
| PACB@2010-10-27 | PACB | 0.032% | 2.8% | 881 |
| SIG@2004-11-16 | SIG | 0.031% | 2.7% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.031% | 2.7% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2787% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00120 | 170.8% | 0.2052% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00149 | 130.0% | -0.1939% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00106 | 151.2% | -0.1609% | -1.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00203 | 77.5% | 0.1573% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1514% | 1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00135 | 109.7% | -0.1479% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00139 | 97.6% | -0.1358% | -1.2% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00244 | -54.2% | -0.1320% | -1.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00179 | 70.5% | 0.1263% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.87 | 1.23 |

## Trials

Trials in this window, every evaluation counted: **38,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
