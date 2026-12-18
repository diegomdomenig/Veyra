# r2_nw1_nonews_reversal__ctrl_1530_d4

Control for __1530_d4: minus (z1530[t] + sum of z over t-3 .. t-1) for every name, news or not.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 18.7% |
| cost-model cost a year | 5.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / 1.43% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.79 | 0.53 |
| residual Sharpe after momentum and reversal | 0.40 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.68 |
| rank IC x 100 | 0.44 | 0.57 |
| IC t-stat | 2.65 | 2.83 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.64 |
| Sharpe, gross, best-net half-life | 0.81 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.68 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.40** | -0.03 | 1.06 | 0.89 |
| unsmoothed (h0) | 0.79 | 0.26 | 0.01 | 0.88 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.37 | 0.04 | -0.10 | 0.07 | 0.24 | -0.22 | -0.73 | -0.02 | -0.29 | 0.13 | 0.26 | 0.16 | 0.18 | -0.01 | 0.68 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.79 | -5.92% | 8.93% | 70.9% |
| 2 | -0.34 | 0.86 | -1.44% | 4.80% | 38.1% |
| 5 | 0.00 | 0.85 | 0.02% | 3.25% | 25.8% |
| 10 | 0.18 | 0.81 | 0.73% | 2.36% | 18.7% |
| 20 | 0.16 | 0.62 | 0.65% | 1.72% | 13.6% |
| 40 | 0.00 | 0.34 | 0.00% | 1.28% | 10.2% |
| 60 | -0.10 | 0.19 | -0.46% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.10 | -0.02 | -0.01 | -0.11 | -0.03 | -0.08 | -0.15 | -0.09 | -0.02 | 0.15 | 0.09 | -0.02 | -0.04 | -0.09 | -0.04 | 0.05 | 0.05 | -0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.96 | -0.69 | 2.10 | -2.73 | 2.15 | 1.01 |
| 2013 | 0.31 | 1.16 | -2.02 | 0.60 | -5.02 | 0.12 | -1.25 |
| 2014 | 0.23 | -0.39 | -2.20 | -0.36 | -3.75 | -0.60 | -1.42 |
| 2015 | 0.72 | 0.38 | -1.32 | 0.96 | -2.28 | -0.58 | -1.34 |
| 2016 | 0.24 | 0.26 | -1.56 | 0.83 | -2.18 | 1.31 | 0.38 |
| 2017 | 0.76 | 0.91 | -1.41 | 0.74 | -3.56 | 1.06 | -0.04 |
| 2018 | 0.58 | 2.30 | 0.01 | 2.52 | -1.47 | 0.89 | -0.18 |
| 2019 | -0.28 | -0.34 | -2.19 | -1.05 | -4.46 | 1.55 | 0.57 |
| 2020 | 1.18 | 1.99 | 1.47 | 1.83 | 0.86 | 1.48 | 1.19 |
| 2021 | 0.02 | 0.72 | -0.22 | 0.19 | -1.50 | 1.14 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 55% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.65% against 3.61%).
- Against the market: long side 2.02% a year (Sharpe 0.87), short side 1.59% (Sharpe 0.77; positive = its names lagged the market); long share 56%. Raw: long 9.90%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.07% | 0.73 | 0.33 |
| mid | 40% | 1.44% | 0.85 | 0.34 |
| high | 30% | 1.09% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.038% | -1.1% | 1340 |
| GCO@2004-01-02 | GCO | 0.037% | 1.0% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.034% | -0.9% | 2181 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2055 |
| IPOA@2017-09-29 | SPCE | -0.032% | -0.9% | 545 |
| AMC@2013-12-18 | AMC | -0.032% | -0.9% | 1491 |
| OSG@2004-01-02 | OSG | -0.030% | -0.8% | 210 |
| VECO@2004-01-02 | VECO | 0.029% | 0.8% | 2517 |
| KOP@2006-02-01 | KOP | 0.029% | 0.8% | 2505 |
| PLNT@2015-08-06 | PLNT | 0.027% | 0.7% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00307 | 95.2% | -0.2925% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00069 | 281.1% | -0.1950% | -0.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00279 | -62.2% | -0.1736% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00188 | -84.5% | 0.1590% | 0.4% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00183 | 85.3% | -0.1563% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00138 | 112.4% | -0.1555% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1550% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00112 | 121.7% | 0.1368% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1354% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00141 | 95.1% | -0.1343% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.33% against 3.26%).
- Against the market: long side 1.29% a year (Sharpe 0.57), short side 1.97% (Sharpe 0.95; positive = its names lagged the market); long share 40%. Raw: long 9.18%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.72% | 1.12 | 0.33 |
| mid | 34% | 1.11% | 0.65 | 0.34 |
| high | 13% | 0.43% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.038% | -1.2% | 1336 |
| GCO@2004-01-02 | GCO | 0.037% | 1.1% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.036% | -1.1% | 2177 |
| KOP@2006-02-01 | KOP | 0.036% | 1.1% | 2501 |
| ICPT@2012-10-11 | ICPT | -0.034% | -1.1% | 2010 |
| RAD@2004-01-02 | RAD | -0.032% | -1.0% | 1488 |
| AMC@2013-12-18 | AMC | -0.031% | -0.9% | 1491 |
| ASPS@2009-08-10 | ASPS | -0.031% | -0.9% | 2185 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 0.9% | 1087 |
| EXAS@2004-01-02 | EXAS | -0.029% | -0.9% | 2513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00301 | 95.2% | -0.2865% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2676% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2023% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00160 | 121.7% | 0.1949% | 0.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00219 | 85.3% | -0.1867% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1794% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1534% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00165 | 92.6% | 0.1532% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00149 | 99.8% | 0.1484% | 0.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00240 | 61.6% | -0.1476% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.37 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **16,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
