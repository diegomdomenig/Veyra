# r2_ps3_rev_open_to_open__v2l

Minus the residual move from the VWAP of t-1 to 15:30 of t over sigma: __v2o extended to the decision time.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.71 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.06 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.28 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 25.7% |
| cost-model cost a year | 8.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / 1.18% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.64 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.21 |
| residual Sharpe after momentum and reversal | 0.71 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.68 |
| rank IC x 100 | 0.55 | 0.56 |
| IC t-stat | 3.28 | 2.82 |
| P&L t-stat, gross, unsmoothed | 1.92 | 0.73 |
| Sharpe, gross, best-net half-life | 0.72 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.72 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.00 | **0.71** | -0.07 | 0.99 | 0.75 |
| unsmoothed (h0) | 0.65 | 0.35 | 0.04 | 0.35 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.07 | -0.11 | 0.08 | 0.25 | -0.36 | -0.69 | -0.10 | -0.31 | 0.18 | 0.30 | 0.18 | 0.20 | -0.05 | 0.72 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.03 | 0.65 | -13.39% | 15.29% | 121.4% |
| 2 | -1.28 | 0.98 | -5.21% | 8.94% | 70.9% |
| 5 | -0.48 | 1.00 | -2.07% | 6.10% | 48.4% |
| 10 | -0.17 | 0.93 | -0.71% | 4.45% | 35.3% |
| 20 | -0.10 | 0.72 | -0.42% | 3.23% | 25.7% |
| 40 | -0.17 | 0.42 | -0.76% | 2.38% | 18.9% |
| 60 | -0.24 | 0.26 | -1.10% | 2.01% | 16.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | -0.03 | 0.03 | 0.08 | -0.19 | -0.08 | -0.05 | -0.00 | -0.09 | -0.26 | -0.06 | 0.08 | 0.12 | 0.11 | -0.11 | -0.13 | 0.01 | 0.05 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 2.23 | -1.03 | 0.23 | -8.82 | 2.58 | 1.18 |
| 2013 | 0.35 | 1.56 | -2.21 | 0.77 | -9.12 | 0.70 | -1.00 |
| 2014 | 0.42 | -0.25 | -2.35 | -0.30 | -7.05 | -0.74 | -1.74 |
| 2015 | 1.00 | 0.84 | -1.25 | 1.30 | -5.01 | -0.46 | -1.39 |
| 2016 | 1.20 | 1.59 | -0.64 | 2.35 | -3.22 | 1.69 | 0.49 |
| 2017 | 0.96 | 1.21 | -1.76 | 1.41 | -6.52 | 0.59 | -0.78 |
| 2018 | 0.46 | 1.72 | -1.05 | 1.71 | -6.11 | 0.20 | -1.04 |
| 2019 | 0.00 | 0.39 | -1.99 | -1.00 | -7.76 | 1.63 | 0.40 |
| 2020 | 0.61 | 1.89 | 1.24 | 0.62 | -1.50 | 1.26 | 0.89 |
| 2021 | 0.50 | 0.53 | -0.65 | 0.57 | -3.15 | 0.66 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.00

- Top 1% of name-days: 67% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 4.37% against 4.29%).
- Against the market: long side 2.36% a year (Sharpe 1.00), short side 1.93% (Sharpe 0.95; positive = its names lagged the market); long share 55%. Raw: long 10.23%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.52% | 0.97 | 0.33 |
| mid | 37% | 1.58% | 0.98 | 0.34 |
| high | 28% | 1.19% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.048% | -1.1% | 2014 |
| GME@2004-01-02 | GME | -0.044% | -1.0% | 2285 |
| AMC@2013-12-18 | AMC | -0.040% | -0.9% | 1491 |
| INSM@2004-01-02 | INSM | 0.037% | 0.9% | 2055 |
| STRP@2013-08-01 |  | -0.029% | -0.7% | 565 |
| CAKE@2004-01-02 | CAKE | 0.028% | 0.7% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.028% | 0.7% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.028% | 0.7% | 1638 |
| HOLI@2008-08-01 | HOLI | 0.028% | 0.6% | 2390 |
| BZH@2004-01-02 | BZH | 0.028% | 0.6% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00145 | 281.1% | -0.4070% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00310 | 110.5% | 0.3426% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00217 | 134.8% | -0.2921% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00266 | 95.2% | -0.2529% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00164 | 112.4% | -0.1848% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00143 | 119.6% | 0.1710% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1674% | 0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00530 | -29.0% | 0.1535% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1499% | 0.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1467% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.25% against 2.15%).
- Against the market: long side 0.65% a year (Sharpe 0.36), short side 1.51% (Sharpe 0.91; positive = its names lagged the market); long share 30%. Raw: long 8.53%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.79% | 1.36 | 0.33 |
| mid | 19% | 0.42% | 0.29 | 0.34 |
| high | -2% | -0.05% | -0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -2.1% | 2012 |
| GME@2004-01-02 | GME | -0.036% | -1.7% | 2285 |
| ASPS@2009-08-10 | ASPS | -0.035% | -1.6% | 2185 |
| MBI@2004-01-02 | MBI | -0.034% | -1.6% | 2517 |
| BAS@2005-12-09 | BAS | -0.029% | -1.3% | 1383 |
| GES@2004-01-02 | GES | 0.028% | 1.3% | 2517 |
| HNI@2004-01-02 | HNI | 0.028% | 1.3% | 2517 |
| AMC@2013-12-18 | AMC | -0.027% | -1.3% | 1491 |
| WTW@2004-01-02 | WW | -0.027% | -1.2% | 2411 |
| RAD@2004-01-02 | RAD | -0.026% | -1.2% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3036% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00180 | 134.8% | -0.2420% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2160% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1748% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00157 | 95.2% | -0.1491% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00133 | 108.0% | 0.1439% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1306% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1294% | -0.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00235 | 53.7% | 0.1261% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00058 | 199.7% | 0.1158% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.32 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **7,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
