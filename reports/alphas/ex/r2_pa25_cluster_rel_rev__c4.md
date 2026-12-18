# r2_pa25_cluster_rel_rev__c4

PA25 (a) (OU s-score, half-life <= 15) with clusters of about 4 names.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.57** |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.45 / 1.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.96 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.57 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.57 | 1.15 |
| residual Sharpe after momentum and reversal | 1.45 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.16 |
| rank IC x 100 | 0.16 | 0.12 |
| IC t-stat | 1.60 | 1.08 |
| P&L t-stat, gross, unsmoothed | 3.96 | 3.27 |
| Sharpe, gross, best-net half-life | 1.28 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.34 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.57 | **1.45** | -0.02 | 0.35 | 0.47 |
| unsmoothed (h0) | 1.57 | 1.45 | -0.02 | 0.35 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.02 | -0.10 | 0.06 | 0.23 | -0.25 | -0.37 | -0.04 | -0.30 | 0.14 | 0.24 | 0.15 | 0.16 | -0.04 | 0.34 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 1.57 | -2.67% | 5.42% | 43.0% |
| 2 | -0.06 | 1.42 | -0.11% | 2.59% | 20.6% |
| 5 | 0.16 | 1.39 | 0.27% | 1.86% | 14.7% |
| 10 | 0.25 | 1.28 | 0.40% | 1.44% | 11.4% |
| 20 | 0.16 | 0.90 | 0.26% | 0.96% | 7.7% |
| 40 | -0.03 | 0.47 | -0.06% | 0.65% | 5.2% |
| 60 | 0.04 | 0.46 | 0.07% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.11 | 0.11 | 0.07 | 0.06 | 0.10 | 0.10 | 0.09 | 0.11 | 0.09 | 0.03 | -0.01 | -0.00 | -0.00 | -0.00 | 0.05 | 0.04 | -0.03 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.83 | -1.43 | 2.83 | -1.43 | 1.68 | 0.48 |
| 2013 | 0.04 | 0.11 | -4.98 | 0.11 | -4.98 | 0.28 | -1.37 |
| 2014 | 0.08 | -0.04 | -4.21 | -0.04 | -4.21 | 0.64 | -0.60 |
| 2015 | 0.15 | 1.59 | -2.26 | 1.59 | -2.26 | -0.12 | -1.32 |
| 2016 | 0.26 | 0.96 | -2.79 | 0.96 | -2.79 | 1.88 | 0.63 |
| 2017 | 0.21 | 2.16 | -1.98 | 2.16 | -1.98 | 1.92 | 0.50 |
| 2018 | -0.33 | 0.44 | -3.96 | 0.44 | -3.96 | 0.29 | -1.08 |
| 2019 | 0.16 | 2.23 | -1.73 | 2.23 | -1.73 | 2.08 | 0.83 |
| 2020 | 0.66 | 2.89 | 1.44 | 2.89 | 1.44 | 2.11 | 1.57 |
| 2021 | 0.05 | 1.86 | -0.65 | 1.86 | -0.65 | 1.68 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.57

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 2.97% against 3.00%).
- Against the market: long side 1.37% a year (Sharpe 1.06), short side 1.63% (Sharpe 1.18; positive = its names lagged the market); long share 46%. Raw: long 9.25%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.76% | 0.82 | 0.29 |
| mid | 30% | 0.90% | 0.90 | 0.33 |
| high | 44% | 1.33% | 1.38 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.050% | 1.7% | 1698 |
| ARMK@2013-12-12 | ARMK | 0.046% | 1.5% | 358 |
| UAUA@2006-02-02 | UAL | 0.045% | 1.5% | 1857 |
| MUR@2004-01-02 | MUR | 0.041% | 1.4% | 1269 |
| PHM@2004-01-02 | PHM | 0.041% | 1.4% | 1617 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 1.3% | 1602 |
| ARVN@2018-09-27 | ARVN | -0.039% | -1.3% | 52 |
| DATA@2013-05-17 | DATA | 0.038% | 1.3% | 810 |
| SEDG@2015-03-26 | SEDG | 0.037% | 1.2% | 1069 |
| TEX@2004-01-02 | TEX | 0.036% | 1.2% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00253 | 95.1% | -0.2404% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00176 | 114.4% | 0.2012% | 0.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00278 | 64.9% | 0.1806% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00217 | -81.4% | -0.1764% | -0.6% | yes |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00226 | -73.9% | 0.1669% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00152 | 108.0% | -0.1639% | -0.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00173 | 92.5% | 0.1602% | 0.5% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00218 | 72.4% | -0.1574% | -0.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00165 | -89.9% | 0.1480% | 0.5% | yes |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00299 | -49.4% | 0.1478% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.12 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **46,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
