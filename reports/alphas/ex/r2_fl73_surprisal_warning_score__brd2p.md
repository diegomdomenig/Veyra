# r2_fl73_surprisal_warning_score__brd2p

FL73 breadth bucket: -1 for a firm with 2 or more distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.09 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3145% / 18% / -695% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0060 / -2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | -0.01 |
| residual Sharpe after momentum and reversal | 0.01 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.11 |
| rank IC x 100 | -0.16 | 0.05 |
| IC t-stat | -1.50 | 0.57 |
| P&L t-stat, gross, unsmoothed | 0.15 | -0.04 |
| Sharpe, gross, best-net half-life | 0.02 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.01** | 0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.05 | 0.01 | 0.05 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.12 | 0.06 | -0.06 | -0.01 | 0.16 | 0.04 | 0.16 | -0.01 | -0.11 | -0.18 | -0.14 | -0.19 | 0.05 | 0.08 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.05 | -0.59% | 0.40% | 3.2% |
| 2 | -0.47 | -0.03 | -0.63% | 0.34% | 2.7% |
| 5 | -0.46 | -0.04 | -0.62% | 0.32% | 2.5% |
| 10 | -0.47 | -0.05 | -0.62% | 0.30% | 2.4% |
| 20 | -0.46 | -0.05 | -0.61% | 0.29% | 2.3% |
| 40 | -0.43 | -0.03 | -0.56% | 0.27% | 2.1% |
| 60 | -0.38 | 0.02 | -0.48% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.17 | -0.16 | -0.18 | -0.19 | -0.17 | -0.16 | -0.16 | -0.17 | -0.16 | -0.15 | -0.15 | -0.15 | -0.14 | -0.14 | -0.13 | -0.15 | -0.16 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -0.14 | -0.78 | -0.14 | -0.78 | -0.90 | -1.44 |
| 2013 | 0.02 | 1.00 | 0.37 | 1.00 | 0.37 | 1.06 | 0.55 |
| 2014 | -0.54 | -0.82 | -1.41 | -0.82 | -1.41 | -0.76 | -1.19 |
| 2015 | 0.07 | -0.55 | -1.05 | -0.55 | -1.05 | 0.28 | -0.12 |
| 2016 | 0.29 | -0.73 | -1.27 | -0.73 | -1.27 | -0.90 | -1.36 |
| 2017 | -0.37 | 2.01 | 1.51 | 2.01 | 1.51 | 1.26 | 0.87 |
| 2018 | 0.61 | 0.13 | -0.33 | 0.13 | -0.33 | 0.70 | 0.30 |
| 2019 | -0.23 | -0.09 | -0.55 | -0.09 | -0.55 | -0.25 | -0.64 |
| 2020 | -0.12 | -0.19 | -0.59 | -0.19 | -0.59 | -0.83 | -1.18 |
| 2021 | -0.80 | 0.03 | -0.36 | 0.03 | -0.36 | 0.70 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -3145% of the gross P&L (18% of the absolute contributions); top 10 names: -695%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.11% against 0.06%).
- Against the market: long side 0.10% a year (Sharpe 0.17), short side -0.10% (Sharpe -0.07; positive = its names lagged the market); long share 1826%. Raw: long 7.98%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 505% | 0.32% | 0.34 | 0.34 |
| mid | -642% | -0.41% | -0.47 | 0.33 |
| high | 237% | 0.15% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.082% | -128.6% | 547 |
| MU@2004-01-02 | MU | -0.056% | -88.3% | 2517 |
| MDV@2006-03-15 |  | -0.054% | -84.7% | 1196 |
| RUBI@2014-04-02 | MGNI | -0.053% | -83.9% | 944 |
| VG@2006-05-24 | VG | -0.053% | -83.2% | 1490 |
| TSLA@2010-06-29 | TSLA | -0.050% | -78.4% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.049% | 76.8% | 442 |
| RCII@2004-01-02 | RCII | -0.048% | -76.0% | 2517 |
| SAM@2004-01-02 | SAM | -0.048% | -74.6% | 2517 |
| PI@2016-07-21 | PI | -0.047% | -74.2% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00265 | 146.0% | -0.3869% | -60.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00270 | 79.9% | -0.2162% | -34.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00268 | -75.9% | 0.2031% | 31.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00266 | 72.5% | -0.1930% | -30.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00247 | -73.9% | 0.1824% | 28.7% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00308 | 59.0% | -0.1819% | -28.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00260 | 69.2% | -0.1797% | -28.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00266 | 64.9% | -0.1728% | -27.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00274 | 62.4% | -0.1711% | -26.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00246 | -68.0% | 0.1676% | 26.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.31 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **63,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
