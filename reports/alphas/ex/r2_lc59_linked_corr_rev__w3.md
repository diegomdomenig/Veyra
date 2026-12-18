# r2_lc59_linked_corr_rev__w3

Contrast: minus own 3-session residual move vs correlated peers inside its SIC2.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 11% / 0% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.04 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.69 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.93% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.99 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 0.98 |
| residual Sharpe after momentum and reversal | 0.97 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.03 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 0.99 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.62 |
| Sharpe, gross, best-net half-life | 0.82 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **0.97** | -0.00 | 0.48 | 0.60 |
| unsmoothed (h0) | 1.22 | 0.97 | -0.00 | 0.48 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | -0.03 | -0.11 | 0.08 | 0.22 | -0.42 | -0.49 | -0.11 | -0.32 | 0.18 | 0.28 | 0.19 | 0.21 | -0.06 | 0.54 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | 1.22 | -6.99% | 9.54% | 75.7% |
| 2 | -1.17 | 1.21 | -2.92% | 5.71% | 45.3% |
| 5 | -0.53 | 1.16 | -1.35% | 4.05% | 32.1% |
| 10 | -0.29 | 1.02 | -0.73% | 3.06% | 24.3% |
| 20 | -0.15 | 0.82 | -0.40% | 2.27% | 18.0% |
| 40 | -0.19 | 0.53 | -0.51% | 1.70% | 13.5% |
| 60 | -0.26 | 0.34 | -0.74% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | -0.07 | -0.11 | -0.06 | 0.03 | -0.06 | -0.09 | -0.08 | 0.05 | 0.09 | 0.03 | -0.06 | -0.10 | -0.02 | 0.01 | -0.01 | -0.09 | -0.17 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 3.11 | -4.46 | 3.11 | -4.46 | 2.21 | 0.94 |
| 2013 | 0.26 | 2.61 | -6.43 | 2.61 | -6.43 | 0.70 | -0.84 |
| 2014 | -0.15 | 0.09 | -6.29 | 0.09 | -6.29 | 0.45 | -1.08 |
| 2015 | 0.13 | 0.44 | -6.58 | 0.44 | -6.58 | -1.57 | -2.72 |
| 2016 | -0.22 | 0.52 | -6.13 | 0.52 | -6.13 | 2.07 | 0.80 |
| 2017 | 0.55 | 3.20 | -4.68 | 3.20 | -4.68 | 1.44 | -0.07 |
| 2018 | 0.14 | 2.15 | -4.49 | 2.15 | -4.49 | 0.25 | -1.00 |
| 2019 | -0.30 | -0.08 | -6.90 | -0.08 | -6.90 | 0.12 | -0.95 |
| 2020 | 0.34 | 1.95 | 0.18 | 1.95 | 0.18 | 1.37 | 0.90 |
| 2021 | -0.31 | 0.69 | -3.25 | 0.69 | -3.25 | 1.29 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.77% against 2.80%).
- Against the market: long side 1.35% a year (Sharpe 0.98), short side 1.45% (Sharpe 1.00; positive = its names lagged the market); long share 48%. Raw: long 9.23%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.88% | 0.88 | 0.30 |
| mid | 35% | 0.98% | 0.93 | 0.34 |
| high | 34% | 0.94% | 0.90 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.044% | 1.6% | 1953 |
| HA@2004-01-02 | HA | -0.040% | -1.4% | 2355 |
| HZNP@2011-07-28 | HZNP | 0.040% | 1.4% | 1956 |
| FIZ@2004-01-02 | FIZZ | -0.038% | -1.4% | 1053 |
| INSM@2004-01-02 | INSM | 0.037% | 1.3% | 2040 |
| WYNw@2006-07-19 | TNL | 0.036% | 1.3% | 2391 |
| CVI@2007-10-23 | CVI | -0.035% | -1.3% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.034% | 1.2% | 2328 |
| OSG@2004-01-02 | OSG | -0.033% | -1.2% | 210 |
| AMBA@2012-10-10 | AMBA | -0.032% | -1.1% | 1788 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00129 | 295.4% | 0.3812% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00143 | 172.2% | 0.2471% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00131 | 171.6% | 0.2245% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1905% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00125 | 151.2% | 0.1891% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00153 | 121.7% | 0.1861% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00187 | 95.1% | -0.1781% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00119 | 145.0% | 0.1727% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00164 | 99.8% | 0.1640% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1570% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.08 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **9,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
