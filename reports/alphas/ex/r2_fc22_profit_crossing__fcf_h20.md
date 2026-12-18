# r2_fc22_profit_crossing__fcf_h20

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 20 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 46% / 8% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0245 / 5.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 9.0% |
| cost-model cost a year | 7.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 1.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 1.04 |
| residual Sharpe after momentum and reversal | 1.04 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 1.01 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 1.11 | 1.22 |
| P&L t-stat, gross, unsmoothed | 3.41 | 3.09 |
| Sharpe, gross, best-net half-life | 1.14 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.04** | 0.09 | 0.03 | 0.05 |
| unsmoothed (h0) | 1.14 | 1.04 | 0.09 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.13 | 0.06 | -0.02 | 0.01 | -0.06 | 0.19 | -0.12 | 0.03 | 0.05 | -0.03 | -0.09 | -0.02 | -0.04 | 0.11 | 0.11 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.53 | 1.14 | 1.07% | 1.13% | 9.0% |
| 2 | 0.47 | 0.94 | 1.00% | 0.87% | 6.9% |
| 5 | 0.32 | 0.75 | 0.70% | 0.80% | 6.4% |
| 10 | 0.45 | 0.87 | 1.05% | 0.81% | 6.4% |
| 20 | 0.49 | 0.84 | 1.31% | 0.69% | 5.5% |
| 40 | 0.32 | 0.60 | 0.78% | 0.46% | 3.6% |
| 60 | 0.30 | 0.58 | 0.76% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.27 | 0.30 | 0.38 | 0.39 | 0.32 | 0.08 | -0.18 | -0.11 | -0.13 | -0.08 | -0.04 | -0.23 | -0.29 | -0.38 | -0.47 | -0.51 | -0.43 | -0.47 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.84 | 0.84 | 1.84 | 0.84 | 1.84 | 0.84 |
| 2013 | -0.57 | 2.42 | 1.57 | 2.42 | 1.57 | 2.42 | 1.57 |
| 2014 | -0.65 | 2.11 | 1.19 | 2.11 | 1.19 | 2.11 | 1.19 |
| 2015 | 0.49 | 1.19 | 0.47 | 1.19 | 0.47 | 1.19 | 0.47 |
| 2016 | 0.67 | 0.64 | -0.07 | 0.64 | -0.07 | 0.64 | -0.07 |
| 2017 | -0.32 | 2.42 | 1.68 | 2.42 | 1.68 | 2.42 | 1.68 |
| 2018 | 0.79 | 2.58 | 1.90 | 2.58 | 1.90 | 2.58 | 1.90 |
| 2019 | 0.86 | 3.59 | 2.90 | 3.59 | 2.90 | 3.59 | 2.90 |
| 2020 | 0.69 | -0.73 | -1.02 | -0.73 | -1.02 | -0.73 | -1.02 |
| 2021 | 0.56 | -0.00 | -0.63 | -0.00 | -0.63 | -0.00 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 57% of the gross P&L (46% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.19% against 2.30%).
- Against the market: long side 1.15% a year (Sharpe 0.71), short side 1.15% (Sharpe 0.66; positive = its names lagged the market); long share 50%. Raw: long 3.77%, short -1.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.73% | 1.10 | 0.15 |
| mid | 11% | 0.24% | 0.20 | 0.12 |
| high | 14% | 0.33% | 0.33 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.122% | 5.3% | 768 |
| SAH@2004-01-02 | SAH | -0.120% | -5.2% | 932 |
| GTT@2013-06-17 | GTT | 0.116% | 5.0% | 299 |
| FOXF@2013-08-08 | FOXF | -0.100% | -4.4% | 414 |
| OII@2004-01-02 | OII | -0.084% | -3.7% | 776 |
| NNBR@2004-02-06 | NNBR | 0.084% | 3.7% | 415 |
| PRO@2007-06-28 | PRO | 0.084% | 3.7% | 271 |
| LPI@2011-12-15 | LPI | -0.084% | -3.7% | 606 |
| MRNA@2018-12-07 | MRNA | 0.083% | 3.6% | 182 |
| WYNN@2004-01-02 | WYNN | 0.083% | 3.6% | 932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.01146 | 62.9% | 0.7210% | 3.1% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01005 | -60.5% | 0.6085% | 2.6% |  |
| 2021-03-01 | GRPN@2011-11-04 | GRPN | -0.01657 | 32.6% | -0.5395% | -2.3% |  |
| 2020-03-24 | OII@2004-01-02 | OII | 0.01185 | 41.7% | 0.4939% | 2.1% |  |
| 2020-03-25 | CMN@2004-01-02 | CMD | 0.01337 | 35.5% | 0.4743% | 2.1% |  |
| 2021-03-26 | MX@2011-03-11 | MX | -0.01712 | 27.4% | -0.4697% | -2.0% |  |
| 2020-03-09 | OII@2004-01-02 | OII | 0.01124 | -41.1% | -0.4621% | -2.0% |  |
| 2020-03-20 | GCA@2005-09-23 | EVRI | -0.00990 | 45.3% | -0.4483% | -1.9% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.01145 | -38.6% | -0.4422% | -1.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | 0.01087 | 38.8% | 0.4213% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.21 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **68,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
