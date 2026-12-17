# r2_pa1_etf_resid_s__1530

PA1 with the partial day t (15:30 stock and ETF returns) added to the cumulative residual; ETFs with a 15:30 price.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.75 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.13 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 1.05% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.88 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.76 | 0.64 |
| residual Sharpe after momentum and reversal | 0.75 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.93 |
| rank IC x 100 | 0.29 | 0.32 |
| IC t-stat | 2.36 | 2.44 |
| P&L t-stat, gross, unsmoothed | 2.04 | 1.86 |
| Sharpe, gross, best-net half-life | 1.06 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.39 |
| best-net half-life | 10 | 20 |
| style R² | 0.42 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.75** | 0.02 | 0.43 | 0.47 |
| unsmoothed (h0) | 0.76 | 0.25 | 0.06 | 0.55 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.32 | 0.06 | -0.10 | 0.05 | 0.22 | 0.01 | -0.58 | 0.12 | -0.17 | 0.00 | 0.14 | 0.07 | 0.02 | 0.05 | 0.42 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | 0.76 | -4.15% | 6.03% | 47.9% |
| 2 | 0.11 | 1.00 | 0.30% | 2.17% | 17.2% |
| 5 | 0.37 | 1.08 | 0.88% | 1.43% | 11.4% |
| 10 | 0.41 | 1.06 | 0.90% | 1.14% | 9.1% |
| 20 | 0.38 | 0.97 | 0.80% | 0.97% | 7.7% |
| 40 | 0.30 | 0.83 | 0.64% | 0.85% | 6.8% |
| 60 | 0.26 | 0.73 | 0.56% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.19 | 0.18 | 0.23 | 0.17 | 0.16 | 0.18 | 0.17 | 0.11 | 0.09 | 0.11 | 0.12 | 0.12 | 0.09 | 0.06 | 0.07 | 0.11 | 0.09 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 2.11 | 0.76 | 0.77 | -4.26 | 2.16 | 1.12 |
| 2013 | 0.06 | -1.11 | -2.69 | -0.79 | -6.58 | -0.97 | -2.26 |
| 2014 | 0.53 | -0.18 | -1.27 | 0.14 | -3.65 | -0.65 | -1.52 |
| 2015 | 0.20 | 0.09 | -1.04 | 0.61 | -3.49 | -0.31 | -1.20 |
| 2016 | 0.59 | 1.74 | 0.72 | 1.73 | -1.74 | 1.85 | 0.99 |
| 2017 | 0.38 | 1.04 | -0.36 | 0.75 | -4.40 | 1.18 | 0.04 |
| 2018 | 0.32 | 1.42 | 0.19 | 2.22 | -2.01 | 0.81 | -0.20 |
| 2019 | -0.13 | 1.18 | 0.09 | -0.66 | -4.32 | 1.51 | 0.59 |
| 2020 | 0.62 | 1.98 | 1.67 | 1.61 | 0.63 | 2.04 | 1.73 |
| 2021 | 0.34 | 1.90 | 1.25 | 0.74 | -1.21 | 1.90 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.63% against 2.57%).
- Against the market: long side 1.38% a year (Sharpe 1.17), short side 1.18% (Sharpe 0.92; positive = its names lagged the market); long share 54%. Raw: long 9.23%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.90% | 0.95 | 0.33 |
| mid | 39% | 1.00% | 1.04 | 0.33 |
| high | 26% | 0.67% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.045% | -1.8% | 2006 |
| PTCT@2013-06-20 | PTCT | 0.028% | 1.1% | 1799 |
| WLL@2004-01-02 | WLL | -0.027% | -1.0% | 2052 |
| GKOS@2015-06-25 | GKOS | 0.026% | 1.0% | 1335 |
| INSM@2004-01-02 | INSM | 0.026% | 1.0% | 2055 |
| UCO@2004-01-02 | AROC | 0.025% | 1.0% | 2011 |
| FOSL@2004-01-02 | FOSL | -0.024% | -0.9% | 2049 |
| HRTX@2014-01-23 | HRTX | 0.024% | 0.9% | 1616 |
| INGN@2014-02-14 | INGN | -0.023% | -0.9% | 1604 |
| TGI@2004-01-02 | TGI | 0.023% | 0.9% | 2509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00115 | 281.1% | -0.3237% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2094% | -0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00081 | 229.0% | -0.1857% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1604% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1514% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 130.4% | 0.1495% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1461% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00118 | 109.7% | 0.1294% | 0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00144 | 85.8% | -0.1234% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00085 | 140.1% | 0.1194% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 28% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.24% against 2.13%).
- Against the market: long side 1.23% a year (Sharpe 0.89), short side 0.90% (Sharpe 0.60; positive = its names lagged the market); long share 58%. Raw: long 9.09%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 1.25% | 1.09 | 0.33 |
| mid | 30% | 0.65% | 0.56 | 0.33 |
| high | 11% | 0.23% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.038% | -1.8% | 1963 |
| IDIX@2004-07-22 | IDIX | -0.029% | -1.4% | 248 |
| KRYS@2017-09-20 | KRYS | 0.029% | 1.3% | 588 |
| WLL@2004-01-02 | WLL | -0.028% | -1.3% | 1988 |
| GDOT@2010-07-22 | GDOT | 0.028% | 1.3% | 2512 |
| TK@2004-01-02 | TK | -0.027% | -1.3% | 1740 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.2% | 2507 |
| PAAS@2004-01-02 | PAAS | 0.026% | 1.2% | 2460 |
| OAS@2010-06-17 | OAS | -0.025% | -1.2% | 1817 |
| OMER@2009-10-08 | OMER | -0.025% | -1.2% | 1697 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00090 | 281.1% | -0.2538% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00090 | 229.0% | -0.2072% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1526% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1450% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1404% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1322% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00104 | 121.7% | 0.1264% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00066 | 168.1% | -0.1108% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00099 | 109.7% | 0.1088% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00108 | 99.8% | 0.1079% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.10 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **1,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
