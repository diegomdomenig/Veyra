# r2_fq53_multiple_residual_quality__p1530

As the main score with EV at 15:30 of the session (market cap from the 15:30 price) in the fits and the daily residual.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / -61% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.32 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.24 |
| residual Sharpe after momentum and reversal | 0.55 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.21 |
| rank IC x 100 | -0.22 | -0.41 |
| IC t-stat | -1.32 | -2.00 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.73 |
| Sharpe, gross, best-net half-life | 0.22 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.55** | -0.47 | 0.08 | 0.46 |
| unsmoothed (h0) | 0.22 | 0.55 | -0.47 | 0.08 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.09 | -0.34 | -0.06 | 0.07 | -0.03 | -0.65 | -0.10 | -0.49 | -0.03 | 0.38 | 0.44 | 0.50 | 0.46 | -0.29 | 0.71 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.22 | -0.05% | 0.52% | 4.1% |
| 2 | -0.06 | 0.13 | -0.19% | 0.34% | 2.7% |
| 5 | -0.11 | 0.07 | -0.35% | 0.31% | 2.4% |
| 10 | -0.14 | 0.03 | -0.46% | 0.29% | 2.3% |
| 20 | -0.18 | -0.01 | -0.57% | 0.28% | 2.2% |
| 40 | -0.20 | -0.03 | -0.63% | 0.27% | 2.1% |
| 60 | -0.21 | -0.04 | -0.65% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.27 | -0.27 | -0.30 | -0.31 | -0.31 | -0.32 | -0.33 | -0.32 | -0.33 | -0.34 | -0.34 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.42 | 0.05 | 0.42 | 0.05 | 0.42 | 0.05 |
| 2013 | 0.57 | 1.58 | 1.15 | 1.58 | 1.15 | 1.58 | 1.15 |
| 2014 | 0.71 | 2.07 | 1.70 | 2.07 | 1.70 | 2.07 | 1.70 |
| 2015 | -0.47 | 0.05 | -0.28 | 0.05 | -0.28 | 0.05 | -0.28 |
| 2016 | 0.72 | 2.34 | 2.02 | 2.34 | 2.02 | 2.34 | 2.02 |
| 2017 | -0.56 | -0.80 | -1.09 | -0.80 | -1.09 | -0.80 | -1.09 |
| 2018 | -0.90 | -1.14 | -1.40 | -1.14 | -1.40 | -1.14 | -1.40 |
| 2019 | -0.87 | -0.28 | -0.49 | -0.28 | -0.49 | -0.28 | -0.49 |
| 2020 | -1.43 | -1.06 | -1.22 | -1.06 | -1.22 | -1.06 | -1.22 |
| 2021 | 0.29 | 1.35 | 1.17 | 1.35 | 1.17 | 1.35 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.69% against 0.71%).
- Against the market: long side 0.83% a year (Sharpe 0.57), short side -0.12% (Sharpe -0.05; positive = its names lagged the market); long share 117%. Raw: long 8.72%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.59% | 0.58 | 0.31 |
| mid | 18% | 0.13% | 0.08 | 0.35 |
| high | -1% | -0.00% | -0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.084% | -11.8% | 564 |
| TWP@2004-01-02 | TREX | -0.054% | -7.6% | 2471 |
| EXAS@2004-01-02 | EXAS | -0.054% | -7.5% | 2468 |
| MPWR@2004-11-19 | MPWR | -0.053% | -7.5% | 2468 |
| TSLA@2010-06-29 | TSLA | -0.052% | -7.3% | 2478 |
| RGEN@2004-01-02 | RGEN | -0.049% | -6.8% | 1911 |
| DXCM@2005-04-14 | DXCM | -0.049% | -6.8% | 2479 |
| CLVS@2011-11-16 | CLVS | 0.046% | 6.5% | 993 |
| ENPH@2012-03-30 | ENPH | -0.044% | -6.2% | 989 |
| CWEI@2004-01-02 |  | -0.043% | -6.1% | 1292 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00200 | 151.2% | -0.3024% | -4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00152 | 170.8% | 0.2588% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1773% | 2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00143 | 120.1% | -0.1719% | -2.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00217 | 76.3% | -0.1658% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1546% | 2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 130.4% | 0.1541% | 2.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00172 | 86.9% | -0.1492% | -2.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00164 | 89.7% | -0.1473% | -2.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00166 | 87.0% | -0.1443% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.23 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **68,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
