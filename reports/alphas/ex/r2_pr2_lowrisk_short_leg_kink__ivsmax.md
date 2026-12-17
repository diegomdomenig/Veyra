# r2_pr2_lowrisk_short_leg_kink__ivsmax

The iv63 and SMAX hinges summed (no turnover), kink at 0.8.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.67 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.83 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -85% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.21 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.21 |
| residual Sharpe after momentum and reversal | 0.67 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.34 |
| rank IC x 100 | 0.45 | 0.76 |
| IC t-stat | 4.94 | 6.49 |
| P&L t-stat, gross, unsmoothed | 2.10 | 0.66 |
| Sharpe, gross, best-net half-life | 0.61 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.05 |
| best-net half-life | 20 | 60 |
| style R² | 0.41 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.67** | -0.09 | 0.15 | 0.14 |
| unsmoothed (h0) | 0.72 | 0.44 | -0.04 | 0.25 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.15 | -0.39 | 0.07 | 0.01 | -0.20 | -0.33 | -0.16 | -0.09 | -0.08 | 0.11 | 0.25 | 0.37 | 0.12 | -0.20 | 0.41 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.72 | -1.50% | 2.58% | 20.4% |
| 2 | -0.17 | 0.76 | -0.31% | 1.46% | 11.6% |
| 5 | 0.04 | 0.77 | 0.08% | 1.08% | 8.6% |
| 10 | 0.12 | 0.71 | 0.22% | 0.86% | 6.8% |
| 20 | 0.15 | 0.61 | 0.30% | 0.67% | 5.3% |
| 40 | 0.14 | 0.50 | 0.31% | 0.53% | 4.2% |
| 60 | 0.14 | 0.45 | 0.32% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.42 | 0.41 | 0.44 | 0.44 | 0.40 | 0.40 | 0.39 | 0.39 | 0.35 | 0.31 | 0.28 | 0.28 | 0.28 | 0.27 | 0.28 | 0.26 | 0.24 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.87 | 0.82 | 2.13 | -0.31 | 1.46 | 0.82 |
| 2013 | 0.26 | 0.19 | -0.91 | -0.24 | -2.89 | 0.83 | 0.17 |
| 2014 | 0.25 | 0.43 | -0.62 | 0.07 | -2.32 | 0.40 | -0.19 |
| 2015 | 0.32 | 0.34 | -0.67 | 0.59 | -1.49 | 0.48 | -0.12 |
| 2016 | 0.60 | 1.23 | 0.45 | 0.76 | -0.99 | 1.10 | 0.62 |
| 2017 | 0.39 | -0.29 | -1.14 | -0.65 | -2.59 | -0.22 | -0.74 |
| 2018 | 0.23 | 0.13 | -0.80 | 0.55 | -1.55 | 0.17 | -0.39 |
| 2019 | 0.60 | 1.01 | 0.29 | 1.33 | -0.44 | 0.68 | 0.24 |
| 2020 | 0.70 | 1.16 | 0.74 | 1.24 | 0.45 | 0.39 | 0.08 |
| 2021 | 0.58 | 1.24 | 0.67 | 1.04 | -0.25 | 1.09 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: -85% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.55% against 1.41%).
- Against the market: long side 1.05% a year (Sharpe 1.08), short side 0.34% (Sharpe 0.27; positive = its names lagged the market); long share 76%. Raw: long 8.89%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.93% | 1.00 | 0.33 |
| mid | 25% | 0.36% | 0.41 | 0.33 |
| high | 9% | 0.12% | 0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.046% | -3.2% | 2307 |
| TSLA@2010-06-29 | TSLA | -0.041% | -2.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.040% | -2.9% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.037% | 2.6% | 985 |
| CVNA@2017-04-28 | CVNA | -0.031% | -2.2% | 857 |
| APA@2004-01-02 | APA | 0.030% | 2.2% | 2496 |
| CROX@2006-02-08 | CROX | -0.030% | -2.1% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.030% | 2.1% | 1528 |
| XEC@2004-01-02 |  | 0.030% | 2.1% | 2475 |
| TRGP@2010-12-07 | TRGP | -0.029% | -2.1% | 2491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00159 | 112.2% | 0.1779% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1740% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00115 | 146.0% | -0.1674% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1634% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1509% | 1.1% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00062 | 229.0% | -0.1413% | -1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00143 | -81.4% | -0.1161% | -0.8% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00070 | 151.2% | -0.1052% | -0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00117 | 89.7% | 0.1051% | 0.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00124 | 83.4% | 0.1030% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -60% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.46% against 1.33%).
- Against the market: long side 1.01% a year (Sharpe 1.10), short side 0.30% (Sharpe 0.21; positive = its names lagged the market); long share 77%. Raw: long 8.86%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.73% | 0.83 | 0.33 |
| mid | 37% | 0.49% | 0.56 | 0.33 |
| high | 8% | 0.11% | 0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.039% | -2.9% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.037% | -2.8% | 2517 |
| SM@2004-01-02 | SM | -0.033% | -2.5% | 2307 |
| SKYW@2004-01-02 | SKYW | -0.032% | -2.4% | 2517 |
| CROX@2006-02-08 | CROX | -0.032% | -2.4% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.027% | 2.1% | 985 |
| VECO@2004-01-02 | VECO | 0.026% | 2.0% | 2517 |
| UAUA@2006-02-02 | UAL | 0.026% | 2.0% | 2517 |
| GBX@2004-01-02 | GBX | 0.026% | 1.9% | 2517 |
| SCS@2004-01-02 | SCS | 0.025% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1805% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00148 | 112.2% | 0.1656% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1604% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1386% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00107 | 120.1% | 0.1289% | 1.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00055 | 229.0% | -0.1256% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00084 | 146.0% | -0.1232% | -0.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00215 | -44.4% | 0.0955% | 0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00106 | 89.7% | 0.0955% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00077 | 124.5% | -0.0954% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.50 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **2,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
