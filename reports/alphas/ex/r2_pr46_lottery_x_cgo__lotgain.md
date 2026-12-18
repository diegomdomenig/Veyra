# r2_pr46_lottery_x_cgo__lotgain

Minus Lot among names with CGO above the median (double sort).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.32 |
| residual Sharpe after momentum and reversal | 0.44 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.39 |
| rank IC x 100 | 0.26 | 0.42 |
| IC t-stat | 4.57 | 4.40 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.00 |
| Sharpe, gross, best-net half-life | 0.60 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.25 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.44** | -0.06 | 0.24 | 0.28 |
| unsmoothed (h0) | 0.71 | 0.44 | -0.06 | 0.24 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.16 | -0.14 | -0.02 | 0.02 | 0.01 | -0.24 | -0.24 | 0.03 | -0.21 | 0.19 | 0.19 | 0.20 | 0.15 | -0.10 | 0.25 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.71 | -1.45% | 2.47% | 19.6% |
| 2 | -0.30 | 0.70 | -0.48% | 1.36% | 10.8% |
| 5 | -0.21 | 0.60 | -0.32% | 0.97% | 7.7% |
| 10 | -0.27 | 0.41 | -0.38% | 0.72% | 5.7% |
| 20 | -0.37 | 0.18 | -0.52% | 0.53% | 4.2% |
| 40 | -0.48 | -0.01 | -0.66% | 0.40% | 3.2% |
| 60 | -0.51 | -0.07 | -0.69% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.20 | 0.20 | 0.20 | 0.17 | 0.15 | 0.12 | 0.12 | 0.13 | 0.10 | 0.08 | 0.07 | 0.04 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.72 | -3.32 | -0.72 | -3.32 | -0.85 | -2.00 |
| 2013 | 0.07 | -0.53 | -3.20 | -0.53 | -3.20 | -1.15 | -2.41 |
| 2014 | 0.33 | 1.23 | -1.33 | 1.23 | -1.33 | 1.50 | 0.36 |
| 2015 | 0.08 | 0.05 | -2.11 | 0.05 | -2.11 | 0.73 | -0.29 |
| 2016 | 0.72 | 3.04 | 0.89 | 3.04 | 0.89 | 2.78 | 1.72 |
| 2017 | 0.37 | 0.01 | -2.20 | 0.01 | -2.20 | -0.32 | -1.41 |
| 2018 | 0.02 | 0.05 | -2.06 | 0.05 | -2.06 | 0.21 | -0.80 |
| 2019 | 0.27 | 0.35 | -1.74 | 0.35 | -1.74 | -0.01 | -0.98 |
| 2020 | 0.44 | 1.91 | 1.21 | 1.91 | 1.21 | 1.59 | 1.18 |
| 2021 | 0.22 | 0.12 | -1.42 | 0.12 | -1.42 | 0.22 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.27% against 1.27%).
- Against the market: long side 0.54% a year (Sharpe 0.25), short side 0.73% (Sharpe 0.25; positive = its names lagged the market); long share 43%. Raw: long 8.42%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.24% | 0.27 | 0.30 |
| mid | 61% | 0.77% | 0.81 | 0.33 |
| high | 21% | 0.27% | 0.27 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.047% | 3.7% | 1014 |
| TSLA@2010-06-29 | TSLA | -0.042% | -3.3% | 1230 |
| SPWRA@2008-09-30 | SPWR | 0.041% | 3.2% | 887 |
| TREE@2008-08-21 | TREE | 0.039% | 3.1% | 857 |
| GNRC@2010-02-11 | GNRC | -0.039% | -3.0% | 1717 |
| LOGI@2004-01-02 | LOGI | -0.038% | -3.0% | 2005 |
| GBX@2004-01-02 | GBX | 0.037% | 2.9% | 1250 |
| LNG@2004-01-02 | LNG | -0.035% | -2.7% | 1615 |
| CREE@2004-01-02 | WOLF | -0.034% | -2.7% | 1214 |
| OFG@2004-01-02 | OFG | -0.034% | -2.6% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2069% | -1.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00205 | 92.4% | 0.1891% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00177 | 98.0% | -0.1734% | -1.4% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00340 | 48.9% | 0.1664% | 1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1450% | -1.1% |  |
| 2016-06-01 | DWRE@2012-03-15 | DWRE | 0.00257 | 55.9% | 0.1437% | 1.1% |  |
| 2021-05-24 | NGM@2019-04-04 | NGM | 0.00330 | -40.8% | -0.1346% | -1.1% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.00291 | -45.5% | -0.1325% | -1.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00208 | 63.2% | 0.1315% | 1.0% |  |
| 2018-08-10 | TTD@2016-09-21 | TTD | 0.00351 | 37.1% | 0.1302% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.26 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **27,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
