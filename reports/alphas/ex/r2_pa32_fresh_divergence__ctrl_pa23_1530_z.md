# r2_pa32_fresh_divergence__ctrl_pa23_1530_z

Control: __ctrl_pa23_1530 with the z transform (like-for-like with __1530_z).

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 13% / -23% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.02% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.35 |
| residual Sharpe after momentum and reversal | 0.57 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.37 |
| rank IC x 100 | -0.29 | -0.32 |
| IC t-stat | -1.70 | -1.61 |
| P&L t-stat, gross, unsmoothed | 1.05 | 1.04 |
| Sharpe, gross, best-net half-life | 0.24 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.00 |
| best-net half-life | 2 | 5 |
| style R² | 0.80 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.57** | -0.59 | 0.44 | 0.76 |
| unsmoothed (h0) | 0.36 | 0.57 | -0.59 | 0.44 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | -0.08 | -0.08 | 0.08 | 0.16 | -0.72 | -0.37 | -0.21 | -0.34 | 0.30 | 0.38 | 0.27 | 0.28 | -0.18 | 0.80 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.36 | -1.26% | 2.30% | 18.3% |
| 2 | -0.13 | 0.24 | -0.46% | 1.07% | 8.5% |
| 5 | -0.14 | 0.13 | -0.53% | 0.75% | 6.0% |
| 10 | -0.21 | 0.01 | -0.79% | 0.58% | 4.6% |
| 20 | -0.29 | -0.12 | -1.18% | 0.46% | 3.6% |
| 40 | -0.36 | -0.21 | -1.52% | 0.38% | 3.0% |
| 60 | -0.39 | -0.25 | -1.67% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.41 | -0.42 | -0.44 | -0.47 | -0.47 | -0.45 | -0.46 | -0.46 | -0.46 | -0.46 | -0.45 | -0.47 | -0.48 | -0.49 | -0.51 | -0.52 | -0.54 | -0.53 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.36 | 0.42 | 1.36 | 0.42 | 1.22 | 0.75 |
| 2013 | -0.26 | -0.25 | -1.49 | -0.25 | -1.49 | -0.36 | -0.98 |
| 2014 | -0.09 | 0.08 | -1.07 | 0.08 | -1.07 | -0.05 | -0.63 |
| 2015 | -1.32 | -1.44 | -2.24 | -1.44 | -2.24 | -1.51 | -1.92 |
| 2016 | 0.37 | 1.90 | 0.90 | 1.90 | 0.90 | 1.79 | 1.28 |
| 2017 | -0.38 | -0.37 | -1.36 | -0.37 | -1.36 | -0.36 | -0.85 |
| 2018 | -0.74 | -0.15 | -1.12 | -0.15 | -1.12 | -0.43 | -0.91 |
| 2019 | 0.23 | 0.88 | 0.08 | 0.88 | 0.08 | 0.89 | 0.49 |
| 2020 | -0.24 | 0.98 | 0.59 | 0.98 | 0.59 | 0.72 | 0.53 |
| 2021 | -0.62 | 0.09 | -0.63 | 0.09 | -0.63 | -0.02 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 152% of the gross P&L (13% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.38% against 1.29%).
- Against the market: long side 1.14% a year (Sharpe 0.61), short side 0.16% (Sharpe 0.08; positive = its names lagged the market); long share 88%. Raw: long 9.02%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.10% | 0.83 | 0.32 |
| mid | -2% | -0.03% | -0.02 | 0.34 |
| high | 17% | 0.23% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -4.6% | 2272 |
| IFSIA@2004-01-02 | TILE | 0.039% | 3.0% | 2499 |
| TLRY@2018-07-19 | TLRY | -0.039% | -3.0% | 549 |
| LL@2007-11-09 | LL | -0.039% | -3.0% | 1979 |
| SGMS@2004-01-02 | SGMS | -0.034% | -2.6% | 2473 |
| AMC@2013-12-18 | AMC | -0.034% | -2.6% | 1461 |
| LNG@2004-01-02 | LNG | -0.034% | -2.6% | 2477 |
| RH@2012-11-02 | RH | -0.033% | -2.6% | 2034 |
| TSLA@2010-06-29 | TSLA | -0.033% | -2.6% | 2496 |
| CHGG@2013-11-13 | CHGG | -0.033% | -2.5% | 1081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1828% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00148 | 119.6% | 0.1772% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00102 | 170.8% | 0.1747% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00179 | 95.2% | -0.1709% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1683% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1559% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00105 | 130.0% | 0.1364% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1336% | 1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00164 | -81.2% | 0.1334% | 1.0% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00041 | 281.1% | -0.1148% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.41 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **74,559**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
