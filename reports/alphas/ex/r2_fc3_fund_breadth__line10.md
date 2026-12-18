# r2_fc3_fund_breadth__line10

Diagnostic: signal 10 alone as a magnitude ((CFO - NI) / assets[1]), state from t_Q.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.62 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.75 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 14% / 6% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 3.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.55 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.62 | 0.54 |
| residual Sharpe after momentum and reversal | 0.62 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.51 |
| rank IC x 100 | 0.22 | 0.11 |
| IC t-stat | 3.07 | 1.33 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.68 |
| Sharpe, gross, best-net half-life | 0.72 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.62** | 0.12 | 0.01 | 0.10 |
| unsmoothed (h0) | 0.62 | 0.58 | 0.08 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | 0.21 | 0.01 | -0.01 | 0.06 | 0.25 | -0.06 | 0.10 | 0.03 | -0.26 | -0.24 | -0.28 | -0.25 | 0.19 | 0.21 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.62 | 0.01% | 0.65% | 5.1% |
| 2 | -0.15 | 0.38 | -0.22% | 0.54% | 4.3% |
| 5 | -0.14 | 0.35 | -0.21% | 0.50% | 4.0% |
| 10 | -0.01 | 0.45 | -0.01% | 0.47% | 3.7% |
| 20 | 0.20 | 0.62 | 0.32% | 0.43% | 3.4% |
| 40 | 0.35 | 0.73 | 0.60% | 0.38% | 3.0% |
| 60 | 0.37 | 0.72 | 0.66% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.14 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.15 | 0.16 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.59 | 0.10 | 0.59 | -0.12 | 0.70 | 0.22 |
| 2013 | 0.10 | -1.01 | -1.52 | -0.10 | -0.94 | -1.09 | -1.57 |
| 2014 | 0.37 | -0.20 | -0.67 | -0.16 | -0.95 | -0.13 | -0.56 |
| 2015 | 0.09 | -0.48 | -0.92 | -0.71 | -1.38 | -0.43 | -0.84 |
| 2016 | 0.08 | 1.09 | 0.69 | 0.96 | 0.30 | 1.09 | 0.73 |
| 2017 | 0.26 | 1.68 | 1.30 | 1.23 | 0.59 | 1.68 | 1.33 |
| 2018 | 0.88 | 3.27 | 2.94 | 2.81 | 2.22 | 3.05 | 2.75 |
| 2019 | -0.13 | -0.25 | -0.66 | -0.56 | -1.24 | -0.34 | -0.71 |
| 2020 | 0.22 | 0.37 | 0.11 | 0.77 | 0.34 | 0.45 | 0.21 |
| 2021 | 0.23 | 1.38 | 1.03 | 0.80 | 0.25 | 1.30 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: -0% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.23% against 1.24%).
- Against the market: long side 1.07% a year (Sharpe 0.68), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 85%. Raw: long 8.92%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.16% | 0.18 | 0.34 |
| mid | 58% | 0.72% | 0.75 | 0.33 |
| high | 29% | 0.36% | 0.43 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -6.0% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.064% | -5.2% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.060% | -4.8% | 903 |
| TSLA@2010-06-29 | TSLA | 0.059% | 4.8% | 2517 |
| W@2014-10-02 | W | 0.059% | 4.8% | 1574 |
| ADPT@2014-06-25 | ADPT | 0.058% | 4.7% | 442 |
| PANW@2012-07-20 | PANW | 0.053% | 4.3% | 2120 |
| RUN@2015-08-05 | RUN | -0.051% | -4.1% | 1300 |
| DXCM@2005-04-14 | DXCM | 0.049% | 3.9% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.049% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00162 | 168.1% | 0.2719% | 2.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00231 | 108.0% | 0.2494% | 2.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00239 | 95.9% | -0.2290% | -1.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00234 | 92.4% | -0.2162% | -1.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00242 | 86.9% | -0.2103% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00132 | 151.2% | 0.2003% | 1.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00229 | 85.8% | -0.1962% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00226 | 85.3% | -0.1931% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1858% | -1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00195 | 91.1% | -0.1778% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 0.99% against 0.91%).
- Against the market: long side 0.91% a year (Sharpe 0.71), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.77%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.47% | 0.58 | 0.35 |
| mid | 26% | 0.23% | 0.28 | 0.33 |
| high | 23% | 0.21% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -8.4% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.043% | -4.8% | 2181 |
| ANAC@2010-11-24 |  | 0.042% | 4.7% | 568 |
| NFLX@2004-01-02 | NFLX | -0.042% | -4.6% | 2517 |
| OMER@2009-10-08 | OMER | 0.041% | 4.6% | 1742 |
| TSLA@2010-06-29 | TSLA | 0.041% | 4.5% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.040% | -4.5% | 903 |
| ADPT@2014-06-25 | ADPT | 0.039% | 4.3% | 442 |
| PANW@2012-07-20 | PANW | 0.035% | 3.9% | 2120 |
| DXCM@2005-04-14 | DXCM | 0.033% | 3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3106% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2342% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00143 | 134.8% | -0.1930% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00107 | 168.1% | 0.1795% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00107 | 151.2% | 0.1625% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 130.4% | -0.1571% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00147 | 103.9% | -0.1532% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1526% | -1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00139 | 108.0% | 0.1502% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00117 | 124.5% | -0.1455% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.24 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **58,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
