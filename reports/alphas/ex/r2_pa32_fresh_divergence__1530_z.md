# r2_pa32_fresh_divergence__1530_z

__1530 with the z transform.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 14% / -4% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.51 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.04% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.73 |
| residual Sharpe after momentum and reversal | 0.85 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.76 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 1.00 | 0.67 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.04 |
| Sharpe, gross, best-net half-life | 0.26 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.71 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.85** | -0.26 | 0.51 | 0.62 |
| unsmoothed (h0) | 0.89 | 0.85 | -0.26 | 0.51 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.33 | -0.06 | -0.10 | 0.08 | 0.19 | -0.64 | -0.38 | -0.18 | -0.34 | 0.28 | 0.34 | 0.26 | 0.26 | -0.15 | 0.71 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 0.89 | -4.35% | 6.67% | 53.0% |
| 2 | -0.46 | 0.60 | -1.35% | 2.88% | 22.8% |
| 5 | -0.23 | 0.43 | -0.68% | 1.71% | 13.6% |
| 10 | -0.19 | 0.26 | -0.57% | 1.13% | 8.9% |
| 20 | -0.23 | 0.08 | -0.77% | 0.77% | 6.1% |
| 40 | -0.31 | -0.08 | -1.11% | 0.56% | 4.5% |
| 60 | -0.36 | -0.16 | -1.32% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.15 | -0.17 | -0.15 | -0.18 | -0.15 | -0.15 | -0.15 | -0.20 | -0.16 | -0.15 | -0.11 | -0.14 | -0.19 | -0.18 | -0.17 | -0.20 | -0.22 | -0.22 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.59 | -1.25 | 2.59 | -1.25 | 1.86 | 1.24 |
| 2013 | -0.01 | 0.23 | -4.79 | 0.23 | -4.79 | -0.31 | -1.13 |
| 2014 | 0.24 | 0.94 | -2.71 | 0.94 | -2.71 | 0.07 | -0.59 |
| 2015 | -0.32 | -0.79 | -4.12 | -0.79 | -4.12 | -1.49 | -2.04 |
| 2016 | 0.40 | 1.37 | -1.80 | 1.37 | -1.80 | 1.71 | 1.08 |
| 2017 | 0.12 | 0.46 | -3.65 | 0.46 | -3.65 | -0.33 | -0.96 |
| 2018 | -0.28 | 0.79 | -2.92 | 0.79 | -2.92 | -0.65 | -1.22 |
| 2019 | 0.23 | 0.96 | -2.43 | 0.96 | -2.43 | 0.85 | 0.33 |
| 2020 | 0.43 | 1.61 | 0.52 | 1.61 | 0.52 | 0.55 | 0.33 |
| 2021 | -0.13 | 0.84 | -1.44 | 0.84 | -1.44 | 0.24 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 45% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.62% against 2.57%).
- Against the market: long side 1.47% a year (Sharpe 0.94), short side 1.10% (Sharpe 0.70; positive = its names lagged the market); long share 57%. Raw: long 9.36%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.42% | 1.19 | 0.32 |
| mid | 24% | 0.61% | 0.53 | 0.33 |
| high | 21% | 0.54% | 0.46 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.065% | -2.5% | 2272 |
| AMC@2013-12-18 | AMC | -0.042% | -1.6% | 1461 |
| ESPR@2013-06-26 | ESPR | -0.038% | -1.5% | 1723 |
| TDSC@2004-01-02 | DDD | -0.036% | -1.4% | 2404 |
| TEX@2004-01-02 | TEX | 0.032% | 1.2% | 2517 |
| ITMN@2004-01-02 | ITMN | 0.031% | 1.2% | 671 |
| HDI@2004-01-02 | HOG | 0.031% | 1.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.2% | 1482 |
| FSLR@2006-11-17 | FSLR | -0.030% | -1.2% | 2517 |
| RH@2012-11-02 | RH | -0.029% | -1.1% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00129 | 170.8% | 0.2206% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00150 | 130.4% | 0.1951% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00145 | 121.7% | 0.1761% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1702% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00138 | 119.6% | 0.1648% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00056 | 281.1% | -0.1582% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00135 | 108.0% | 0.1462% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00138 | 95.2% | -0.1312% | -0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00203 | 62.9% | 0.1276% | 0.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00156 | -81.4% | -0.1272% | -0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.06 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **73,817**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
