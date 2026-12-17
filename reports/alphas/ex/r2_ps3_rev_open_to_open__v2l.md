# r2_ps3_rev_open_to_open__v2l

Minus the residual move from the VWAP of t-1 to 15:30 of t over sigma: __v2o extended to the decision time.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.77 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.06 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 25.7% |
| cost-model cost a year | 8.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / 1.19% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.65 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.22 |
| residual Sharpe after momentum and reversal | 0.77 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.68 |
| rank IC x 100 | 0.57 | 0.58 |
| IC t-stat | 3.36 | 2.90 |
| P&L t-stat, gross, unsmoothed | 1.95 | 0.76 |
| Sharpe, gross, best-net half-life | 0.71 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.72 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.00 | **0.77** | -0.07 | 0.99 | 0.75 |
| unsmoothed (h0) | 0.65 | 0.36 | 0.04 | 0.36 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.39 | 0.07 | -0.11 | 0.07 | 0.23 | -0.37 | -0.70 | -0.12 | -0.29 | 0.16 | 0.29 | 0.18 | 0.07 | -0.07 | 0.72 | -1.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.00 | 0.65 | -13.38% | 15.31% | 121.5% |
| 2 | -1.26 | 0.99 | -5.15% | 8.95% | 71.0% |
| 5 | -0.48 | 1.00 | -2.05% | 6.11% | 48.5% |
| 10 | -0.17 | 0.93 | -0.72% | 4.46% | 35.4% |
| 20 | -0.10 | 0.71 | -0.42% | 3.24% | 25.7% |
| 40 | -0.17 | 0.43 | -0.73% | 2.38% | 18.9% |
| 60 | -0.24 | 0.26 | -1.08% | 2.02% | 16.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | -0.01 | 0.04 | 0.08 | -0.19 | -0.08 | -0.05 | -0.01 | -0.10 | -0.26 | -0.06 | 0.07 | 0.11 | 0.11 | -0.12 | -0.13 | 0.02 | 0.05 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 2.30 | -0.95 | 0.45 | -8.50 | 2.48 | 1.08 |
| 2013 | 0.39 | 1.59 | -2.14 | 0.85 | -9.06 | 0.81 | -0.88 |
| 2014 | 0.46 | -0.20 | -2.30 | -0.26 | -6.98 | -0.71 | -1.72 |
| 2015 | 0.98 | 0.90 | -1.21 | 1.24 | -5.12 | -0.34 | -1.27 |
| 2016 | 1.21 | 1.58 | -0.67 | 2.37 | -3.25 | 1.58 | 0.38 |
| 2017 | 0.98 | 1.19 | -1.77 | 1.37 | -6.56 | 0.61 | -0.75 |
| 2018 | 0.48 | 1.69 | -1.08 | 1.74 | -6.16 | 0.14 | -1.09 |
| 2019 | 0.01 | 0.36 | -2.03 | -0.98 | -7.76 | 1.55 | 0.31 |
| 2020 | 0.58 | 1.86 | 1.22 | 0.57 | -1.53 | 1.23 | 0.86 |
| 2021 | 0.55 | 0.54 | -0.64 | 0.59 | -3.10 | 0.72 | -0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.00

- Top 1% of name-days: 69% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 4.39% against 4.32%).
- Against the market: long side 2.37% a year (Sharpe 1.00), short side 1.95% (Sharpe 0.95; positive = its names lagged the market); long share 55%. Raw: long 10.21%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.60% | 0.99 | 0.34 |
| mid | 36% | 1.57% | 0.98 | 0.34 |
| high | 27% | 1.15% | 0.67 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.047% | -1.1% | 2014 |
| GME@2004-01-02 | GME | -0.042% | -1.0% | 2285 |
| AMC@2013-12-18 | AMC | -0.038% | -0.9% | 1491 |
| INSM@2004-01-02 | INSM | 0.037% | 0.9% | 2055 |
| CAKE@2004-01-02 | CAKE | 0.028% | 0.7% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.028% | 0.6% | 1638 |
| GLNG@2004-01-02 | GLNG | 0.028% | 0.6% | 2517 |
| NAHC@2005-04-21 | HOLI | 0.028% | 0.6% | 2390 |
| BZH@2004-01-02 | BZH | 0.027% | 0.6% | 2307 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.6% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00139 | 281.1% | -0.3910% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00309 | 110.5% | 0.3417% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00215 | 134.8% | -0.2894% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00263 | 95.2% | -0.2502% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00161 | 112.4% | -0.1812% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00142 | 119.6% | 0.1703% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1616% | 0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00534 | -29.0% | 0.1548% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00156 | 92.7% | -0.1450% | -0.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1430% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 2% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.28% against 2.18%).
- Against the market: long side 0.66% a year (Sharpe 0.37), short side 1.52% (Sharpe 0.91; positive = its names lagged the market); long share 30%. Raw: long 8.51%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 1.88% | 1.40 | 0.34 |
| mid | 16% | 0.36% | 0.25 | 0.34 |
| high | -3% | -0.06% | -0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.044% | -2.0% | 2012 |
| MBI@2004-01-02 | MBI | -0.034% | -1.6% | 2517 |
| GME@2004-01-02 | GME | -0.034% | -1.5% | 2285 |
| ASPS@2009-08-10 | ASPS | -0.033% | -1.5% | 2180 |
| BAS@2005-12-09 | BAS | -0.028% | -1.3% | 1383 |
| GES@2004-01-02 | GES | 0.028% | 1.3% | 2517 |
| HNI@2004-01-02 | HNI | 0.027% | 1.2% | 2517 |
| WTW@2004-01-02 | WW | -0.026% | -1.2% | 2411 |
| OCN@2004-01-02 | OCN | -0.026% | -1.2% | 1125 |
| RAD@2004-01-02 | RAD | -0.026% | -1.2% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2949% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00177 | 134.8% | -0.2383% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2000% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1700% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1439% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00128 | 108.0% | 0.1380% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1288% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1286% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00063 | 199.7% | 0.1250% | 0.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00231 | 53.7% | 0.1242% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.30 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **1,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
