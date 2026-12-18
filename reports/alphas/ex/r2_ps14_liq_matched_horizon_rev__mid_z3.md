# r2_ps14_liq_matched_horizon_rev__mid_z3

-Z_3 to t-1 only in the mid third of slow.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.21 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 15.4% |
| cost-model cost a year | 5.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 1.12% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.88 |
| residual Sharpe after momentum and reversal | 0.50 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.90 |
| rank IC x 100 | 0.10 | 0.19 |
| IC t-stat | 1.16 | 1.86 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.50 |
| Sharpe, gross, best-net half-life | 0.63 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.50** | -0.01 | 0.71 | 0.62 |
| unsmoothed (h0) | 0.92 | 0.50 | -0.01 | 0.71 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | -0.06 | -0.11 | 0.08 | 0.14 | -0.46 | -0.48 | -0.18 | -0.27 | 0.24 | 0.33 | 0.28 | 0.24 | -0.13 | 0.57 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | 0.92 | -7.41% | 10.24% | 81.2% |
| 2 | -0.90 | 0.85 | -3.10% | 5.79% | 45.9% |
| 5 | -0.42 | 0.81 | -1.43% | 3.91% | 31.0% |
| 10 | -0.16 | 0.77 | -0.53% | 2.78% | 22.1% |
| 20 | -0.06 | 0.63 | -0.19% | 1.94% | 15.4% |
| 40 | -0.08 | 0.42 | -0.27% | 1.38% | 11.0% |
| 60 | -0.13 | 0.29 | -0.43% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.02 | -0.01 | -0.01 | 0.03 | -0.09 | -0.10 | -0.13 | 0.04 | 0.20 | 0.06 | 0.01 | -0.11 | -0.02 | 0.06 | 0.02 | 0.05 | -0.06 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 3.35 | -2.58 | 3.35 | -2.58 | 1.37 | 0.37 |
| 2013 | 0.02 | 1.13 | -5.55 | 1.13 | -5.55 | 0.82 | -0.45 |
| 2014 | 0.09 | -0.49 | -5.86 | -0.49 | -5.86 | -0.67 | -1.52 |
| 2015 | 0.38 | 2.20 | -2.39 | 2.20 | -2.39 | -0.76 | -1.53 |
| 2016 | -0.42 | -0.30 | -5.02 | -0.30 | -5.02 | 1.34 | 0.33 |
| 2017 | 0.16 | 0.38 | -4.73 | 0.38 | -4.73 | 0.20 | -0.77 |
| 2018 | 0.07 | 0.13 | -4.36 | 0.13 | -4.36 | -0.02 | -0.85 |
| 2019 | -0.34 | -1.05 | -5.51 | -1.05 | -5.51 | 2.09 | 1.19 |
| 2020 | 0.56 | 2.24 | 0.84 | 2.24 | 0.84 | 0.84 | 0.51 |
| 2021 | 0.02 | 0.89 | -1.68 | 0.89 | -1.68 | 1.59 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.11% against 3.07%).
- Against the market: long side 1.35% a year (Sharpe 0.72), short side 1.72% (Sharpe 0.80; positive = its names lagged the market); long share 44%. Raw: long 9.23%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.59% | 0.40 | 0.35 |
| mid | 47% | 1.43% | 0.95 | 0.33 |
| high | 34% | 1.05% | 0.80 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.061% | -2.0% | 482 |
| CSTM@2013-05-23 | CSTM | 0.056% | 1.8% | 1527 |
| PBCT@2007-05-14 | PBCT | 0.051% | 1.7% | 1184 |
| AMG@2004-01-02 | AMG | 0.050% | 1.6% | 1342 |
| HOLI@2008-08-01 | HOLI | 0.049% | 1.6% | 1847 |
| AIR@2004-01-02 | AIR | -0.048% | -1.6% | 1703 |
| KMT@2004-01-02 | KMT | 0.047% | 1.5% | 1610 |
| DCPH@2017-09-28 | DCPH | 0.044% | 1.4% | 307 |
| SWIR@2004-01-02 | SWIR | -0.043% | -1.4% | 1298 |
| KBH@2004-01-02 | KBH | 0.043% | 1.4% | 1100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00391 | 71.6% | -0.2800% | -0.9% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00393 | 66.0% | 0.2595% | 0.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00287 | -89.9% | -0.2577% | -0.8% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00296 | 80.4% | -0.2379% | -0.8% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00363 | 62.4% | 0.2265% | 0.7% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | -0.00467 | -40.2% | 0.1878% | 0.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00238 | -75.5% | 0.1794% | 0.6% |  |
| 2020-03-18 | CZR@2012-02-08 | CZR | 0.00565 | -31.0% | -0.1750% | -0.6% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00210 | 82.0% | 0.1718% | 0.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00247 | 65.4% | 0.1615% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **12,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
