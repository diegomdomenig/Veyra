# r2_pa25_cluster_rel_rev__hl10

PA25 (a) at size ~12 with the half-life capped at 10.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.89 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.80% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.69 |
| residual Sharpe after momentum and reversal | 0.57 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.74 |
| rank IC x 100 | 0.12 | 0.08 |
| IC t-stat | 1.10 | 0.69 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.98 |
| Sharpe, gross, best-net half-life | 0.75 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.41 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.57** | -0.04 | 0.45 | 0.57 |
| unsmoothed (h0) | 0.93 | 0.57 | -0.04 | 0.45 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.00 | -0.11 | 0.06 | 0.24 | -0.31 | -0.42 | -0.07 | -0.31 | 0.17 | 0.25 | 0.15 | 0.16 | -0.05 | 0.41 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.93 | -4.21% | 6.03% | 47.8% |
| 2 | -0.47 | 0.88 | -1.04% | 2.74% | 21.7% |
| 5 | -0.18 | 0.82 | -0.38% | 1.85% | 14.6% |
| 10 | -0.02 | 0.75 | -0.05% | 1.31% | 10.4% |
| 20 | -0.14 | 0.39 | -0.30% | 0.88% | 7.0% |
| 40 | -0.25 | 0.11 | -0.58% | 0.59% | 4.7% |
| 60 | -0.32 | 0.00 | -0.77% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.09 | 0.04 | 0.09 | 0.10 | 0.08 | 0.02 | -0.01 | 0.02 | -0.02 | -0.10 | -0.10 | -0.15 | -0.08 | -0.08 | -0.08 | -0.10 | -0.16 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.63 | -1.81 | 2.63 | -1.81 | 2.43 | 1.36 |
| 2013 | -0.30 | -0.76 | -5.49 | -0.76 | -5.49 | -0.57 | -1.90 |
| 2014 | 0.08 | -0.29 | -4.30 | -0.29 | -4.30 | 0.72 | -0.27 |
| 2015 | 0.14 | 0.54 | -3.08 | 0.54 | -3.08 | -0.72 | -1.61 |
| 2016 | 0.22 | 0.63 | -2.90 | 0.63 | -2.90 | 2.08 | 1.15 |
| 2017 | 0.13 | 0.14 | -4.00 | 0.14 | -4.00 | 0.46 | -0.68 |
| 2018 | 0.03 | 1.27 | -2.52 | 1.27 | -2.52 | -1.04 | -2.08 |
| 2019 | 0.15 | -0.05 | -3.86 | -0.05 | -3.86 | 1.17 | 0.24 |
| 2020 | 0.55 | 2.72 | 1.34 | 2.72 | 1.34 | 1.35 | 0.97 |
| 2021 | -0.10 | 0.57 | -1.67 | 0.57 | -1.67 | 1.07 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.20% against 2.07%).
- Against the market: long side 0.95% a year (Sharpe 0.80), short side 1.12% (Sharpe 0.81; positive = its names lagged the market); long share 46%. Raw: long 8.83%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.75% | 0.68 | 0.34 |
| mid | 40% | 0.83% | 0.78 | 0.33 |
| high | 24% | 0.49% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.040% | 1.9% | 389 |
| TPX@2004-01-02 | TPX | 0.036% | 1.7% | 1285 |
| LCC@2005-09-27 | AAL | 0.035% | 1.7% | 1316 |
| LJPC@2004-01-02 | LJPC | 0.033% | 1.6% | 417 |
| HRTX@2014-01-23 | HRTX | 0.033% | 1.6% | 1019 |
| OCN@2004-01-02 | OCN | 0.033% | 1.6% | 606 |
| THO@2004-01-02 | THO | -0.032% | -1.6% | 1278 |
| ICHR@2016-12-09 | ICHR | 0.032% | 1.6% | 704 |
| KRYS@2017-09-20 | KRYS | 0.032% | 1.5% | 357 |
| ITMN@2004-01-02 | ITMN | 0.032% | 1.5% | 385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00210 | 145.0% | 0.3039% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00154 | 170.8% | 0.2636% | 1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00220 | 99.8% | 0.2192% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00175 | 121.7% | 0.2128% | 1.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00255 | 81.1% | -0.2070% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00149 | 130.0% | 0.1943% | 0.9% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00321 | 52.8% | -0.1697% | -0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00172 | 96.0% | -0.1650% | -0.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00200 | 81.6% | -0.1629% | -0.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00171 | 92.5% | 0.1584% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.22 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **49,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
