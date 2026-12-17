# r2_pr2_lowrisk_short_leg_kink__max

Minus the largest of the three hinges (any one tail), kink at 0.8.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.58 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 11% / -19% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.11 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.11 |
| residual Sharpe after momentum and reversal | 0.41 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.22 |
| rank IC x 100 | 0.45 | 0.76 |
| IC t-stat | 4.86 | 5.66 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.33 |
| Sharpe, gross, best-net half-life | 0.22 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.54 | **0.41** | -0.08 | 0.15 | 0.13 |
| unsmoothed (h0) | 0.53 | 0.31 | -0.06 | 0.20 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.05 | -0.41 | -0.04 | 0.11 | -0.58 | -0.36 | -0.04 | -0.12 | 0.01 | 0.17 | 0.24 | 0.35 | 0.11 | -0.27 | 0.61 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.53 | -1.58% | 2.30% | 18.3% |
| 2 | -0.30 | 0.54 | -0.56% | 1.29% | 10.3% |
| 5 | -0.15 | 0.50 | -0.28% | 0.96% | 7.6% |
| 10 | -0.09 | 0.43 | -0.18% | 0.75% | 6.0% |
| 20 | -0.08 | 0.33 | -0.16% | 0.59% | 4.6% |
| 40 | -0.09 | 0.24 | -0.19% | 0.46% | 3.7% |
| 60 | -0.08 | 0.22 | -0.17% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.43 | 0.42 | 0.43 | 0.44 | 0.40 | 0.39 | 0.38 | 0.37 | 0.34 | 0.31 | 0.28 | 0.28 | 0.28 | 0.27 | 0.29 | 0.27 | 0.25 | 0.24 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.67 | 0.57 | 1.77 | -0.14 | 1.16 | 0.78 |
| 2013 | 0.30 | -0.34 | -1.57 | -0.35 | -2.52 | 0.19 | -0.24 |
| 2014 | 0.19 | 0.66 | -0.60 | 0.50 | -1.69 | 0.56 | 0.18 |
| 2015 | 0.34 | 0.82 | -0.31 | 0.90 | -0.95 | 0.92 | 0.54 |
| 2016 | 0.56 | 0.73 | -0.24 | 0.26 | -1.38 | 0.81 | 0.45 |
| 2017 | 0.49 | 0.22 | -0.82 | 0.08 | -1.69 | 0.54 | 0.17 |
| 2018 | 0.11 | -0.28 | -1.40 | 0.01 | -1.88 | -0.21 | -0.56 |
| 2019 | 0.67 | 1.32 | 0.42 | 1.39 | -0.20 | 0.78 | 0.46 |
| 2020 | 0.34 | 0.02 | -0.46 | 0.27 | -0.48 | -1.51 | -1.70 |
| 2021 | 0.78 | 1.18 | 0.50 | 1.03 | -0.15 | 0.99 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.54

- Top 1% of name-days: -93% of the gross P&L (11% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.07% against 0.99%).
- Against the market: long side 0.74% a year (Sharpe 0.73), short side 0.20% (Sharpe 0.18; positive = its names lagged the market); long share 79%. Raw: long 8.59%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 153% | 1.51% | 0.98 | 0.32 |
| mid | 26% | 0.25% | 0.31 | 0.33 |
| high | -79% | -0.78% | -0.69 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.055% | -5.5% | 2517 |
| AMD@2004-01-02 | AMD | -0.050% | -5.1% | 1532 |
| MU@2004-01-02 | MU | -0.038% | -3.9% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.038% | -3.9% | 2517 |
| TTD@2016-09-21 | TTD | -0.032% | -3.3% | 1024 |
| GPOR@2006-02-28 | GPOR | 0.032% | 3.2% | 1588 |
| ALXN@2004-01-02 |  | -0.031% | -3.1% | 2411 |
| BCEI@2011-12-15 |  | 0.031% | 3.1% | 1544 |
| TWLO@2016-06-23 | TWLO | -0.030% | -3.0% | 1087 |
| GME@2004-01-02 | GME | 0.030% | 3.0% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00178 | 112.2% | 0.1995% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1562% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00084 | 168.1% | -0.1410% | -1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00088 | 124.5% | -0.1099% | -1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00105 | 103.9% | 0.1088% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00120 | 89.7% | 0.1075% | 1.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00235 | -44.4% | 0.1042% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00128 | -81.4% | -0.1040% | -1.1% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00124 | 83.4% | 0.1035% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00070 | 146.0% | -0.1027% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -67% of the gross P&L (11% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.06% against 0.97%).
- Against the market: long side 0.70% a year (Sharpe 0.71), short side 0.22% (Sharpe 0.18; positive = its names lagged the market); long share 76%. Raw: long 8.55%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 1.36% | 0.96 | 0.32 |
| mid | 38% | 0.36% | 0.45 | 0.32 |
| high | -78% | -0.76% | -0.71 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.050% | -5.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.047% | -4.8% | 1532 |
| MU@2004-01-02 | MU | -0.035% | -3.7% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.035% | -3.6% | 2517 |
| GPOR@2006-02-28 | GPOR | 0.031% | 3.2% | 1588 |
| BCEI@2011-12-15 |  | 0.031% | 3.1% | 1544 |
| EXAS@2004-01-02 | EXAS | -0.031% | -3.1% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.030% | -3.0% | 1087 |
| GME@2004-01-02 | GME | 0.030% | 3.0% | 2285 |
| TTD@2016-09-21 | TTD | -0.029% | -3.0% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00162 | 112.2% | 0.1820% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1570% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1436% | -1.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00114 | 89.7% | 0.1020% | 1.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00120 | 83.9% | 0.1007% | 1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00094 | 103.9% | 0.0975% | 1.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00219 | -44.4% | 0.0974% | 1.0% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00228 | -42.7% | 0.0973% | 1.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00114 | 83.4% | 0.0954% | 1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00117 | -81.4% | -0.0953% | -1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.54 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **1,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
