# r2_pr46_lottery_x_cgo__hi_xrev

As __hi252, after removing the 5- and 21-session returns.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.70 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.00 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -132% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.86 |
| IC t-stat (Newey-West, 10 lags) | 5.44 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 5.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.91 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.72 | 0.61 |
| residual Sharpe after momentum and reversal | 0.70 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 1.06 |
| rank IC x 100 | 0.34 | 0.32 |
| IC t-stat | 5.44 | 4.96 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.91 |
| Sharpe, gross, best-net half-life | 0.77 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.83 | **0.70** | 0.13 | 0.03 | 0.14 |
| unsmoothed (h0) | 0.72 | 0.58 | 0.10 | 0.03 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.32 | 0.09 | 0.01 | -0.22 | 0.30 | -0.09 | 0.18 | 0.31 | -0.05 | -0.04 | 0.27 | 0.06 | -0.01 | 0.41 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 0.72 | -1.93% | 2.72% | 21.6% |
| 2 | -0.32 | 0.74 | -0.48% | 1.32% | 10.4% |
| 5 | -0.03 | 0.75 | -0.04% | 0.92% | 7.3% |
| 10 | 0.20 | 0.80 | 0.30% | 0.70% | 5.6% |
| 20 | 0.35 | 0.83 | 0.56% | 0.53% | 4.2% |
| 40 | 0.40 | 0.80 | 0.67% | 0.42% | 3.3% |
| 60 | 0.41 | 0.77 | 0.70% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.33 | 0.32 | 0.30 | 0.31 | 0.29 | 0.28 | 0.29 | 0.29 | 0.32 | 0.30 | 0.29 | 0.28 | 0.29 | 0.33 | 0.31 | 0.31 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.72 | 1.14 | 1.95 | -0.30 | 1.76 | 1.30 |
| 2013 | 0.62 | 0.77 | 0.09 | 1.66 | -1.81 | 0.78 | 0.30 |
| 2014 | 0.52 | 0.76 | 0.15 | 1.92 | -0.73 | 0.86 | 0.43 |
| 2015 | 0.19 | 1.60 | 0.99 | 0.56 | -1.79 | 1.52 | 1.06 |
| 2016 | 0.38 | 1.49 | 0.99 | 1.18 | -0.81 | 1.30 | 0.92 |
| 2017 | 0.07 | -0.32 | -0.88 | -0.54 | -2.97 | 0.08 | -0.31 |
| 2018 | 0.09 | 0.86 | 0.30 | 0.57 | -1.97 | 0.96 | 0.56 |
| 2019 | 0.40 | 0.98 | 0.48 | 1.15 | -1.14 | 0.49 | 0.11 |
| 2020 | 0.06 | 0.32 | -0.05 | -0.60 | -1.90 | 0.18 | -0.15 |
| 2021 | 0.55 | 0.88 | 0.55 | 1.06 | -0.70 | 0.66 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.83

- Top 1% of name-days: -132% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.55% against 1.34%).
- Against the market: long side 0.76% a year (Sharpe 0.98), short side 0.59% (Sharpe 0.51; positive = its names lagged the market); long share 56%. Raw: long 8.62%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.59% | 0.51 | 0.32 |
| mid | 32% | 0.43% | 0.50 | 0.33 |
| high | 24% | 0.32% | 0.39 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.041% | -3.0% | 1560 |
| STRP@2013-08-01 |  | -0.038% | -2.9% | 383 |
| BLUE@2013-06-19 | BLUE | 0.037% | 2.8% | 1690 |
| X@2004-01-02 | X | -0.036% | -2.7% | 2517 |
| AMC@2013-12-18 | AMC | -0.036% | -2.7% | 1310 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.6% | 636 |
| ABMD@2004-01-02 | ABMD | 0.031% | 2.3% | 2516 |
| RNG@2013-09-27 | RNG | 0.029% | 2.2% | 1435 |
| NAV@2004-01-02 |  | -0.029% | -2.2% | 2411 |
| OAS@2010-06-17 | OAS | -0.028% | -2.1% | 1875 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 230.9% | -0.3186% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00128 | 151.2% | -0.1942% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00124 | 145.0% | -0.1800% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00182 | 98.0% | 0.1781% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00128 | 121.7% | -0.1558% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1473% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00122 | 120.1% | -0.1470% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00147 | 97.6% | -0.1434% | -1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00148 | 95.9% | -0.1422% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00083 | 168.1% | -0.1393% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -142% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.20% against 1.04%).
- Against the market: long side 0.71% a year (Sharpe 0.90), short side 0.33% (Sharpe 0.33; positive = its names lagged the market); long share 68%. Raw: long 8.59%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.22% | 0.21 | 0.32 |
| mid | 44% | 0.46% | 0.58 | 0.33 |
| high | 35% | 0.37% | 0.48 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -0.039% | -3.8% | 1308 |
| EQT@2004-01-02 | EQT | -0.036% | -3.5% | 2517 |
| SWB@2004-01-02 |  | -0.032% | -3.0% | 2034 |
| OMER@2009-10-08 | OMER | -0.031% | -3.0% | 1560 |
| BKS@2004-01-02 | BKS | -0.031% | -3.0% | 1654 |
| WLL@2004-01-02 | WLL | 0.030% | 2.9% | 2077 |
| IMMU@2004-01-02 |  | 0.030% | 2.9% | 742 |
| FLR@2004-01-02 | FLR | -0.029% | -2.8% | 2517 |
| LCI@2004-01-02 | LCI | 0.029% | 2.8% | 1460 |
| NFLX@2004-01-02 | NFLX | -0.029% | -2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2753% | -2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00106 | 172.2% | -0.1819% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1506% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1411% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1350% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00135 | 98.0% | 0.1327% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00091 | 145.0% | -0.1315% | -1.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00196 | 65.2% | -0.1275% | -1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00145 | 85.3% | 0.1239% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00129 | 95.1% | -0.1227% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.45 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **28,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
