# r2_pa32_fresh_divergence__1530_z_exj

__1530_z leaving out pairs with a JUMP day on either leg in the last 5 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 12% / -21% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.92 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.89% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.53 |
| residual Sharpe after momentum and reversal | 0.52 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.53 |
| rank IC x 100 | -0.17 | -0.17 |
| IC t-stat | -0.69 | -0.53 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.90 |
| Sharpe, gross, best-net half-life | 0.20 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.03 |
| best-net half-life | 60 | 20 |
| style R² | 0.88 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.52** | -0.26 | 0.54 | 0.67 |
| unsmoothed (h0) | 0.33 | 0.52 | -0.26 | 0.54 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.44 | 0.35 | -0.11 | -0.02 | -0.00 | 0.32 | -0.86 | -0.18 | -0.05 | -0.40 | 0.16 | 0.15 | -0.05 | 0.09 | -0.09 | 0.88 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 0.33 | -6.34% | 7.18% | 57.0% |
| 2 | -0.66 | 0.31 | -2.25% | 3.06% | 24.3% |
| 5 | -0.31 | 0.27 | -1.05% | 1.72% | 13.7% |
| 10 | -0.13 | 0.26 | -0.47% | 1.15% | 9.1% |
| 20 | -0.02 | 0.25 | -0.07% | 0.79% | 6.3% |
| 40 | 0.02 | 0.22 | 0.06% | 0.60% | 4.7% |
| 60 | 0.02 | 0.20 | 0.07% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.33 | -0.15 | -0.32 | -0.28 | -0.32 | -0.15 | -0.22 | -0.28 | -0.26 | -0.18 | -0.20 | -0.15 | -0.17 | -0.23 | -0.16 | -0.09 | -0.25 | -0.24 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.26 | 0.11 | -1.91 | 0.11 | -1.91 | 0.37 | 0.20 |
| 2023 | -0.08 | 0.62 | -1.96 | 0.62 | -1.96 | -0.01 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 156% of the gross P&L (12% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.09% against 1.08%).
- Against the market: long side 0.46% a year (Sharpe 0.23), short side 0.62% (Sharpe 0.37; positive = its names lagged the market); long share 43%. Raw: long 1.39%, short -0.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.41% | -0.32 | 0.32 |
| mid | 123% | 1.33% | 1.06 | 0.33 |
| high | 15% | 0.16% | 0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.111% | -10.2% | 410 |
| BIGC@2020-08-05 | BIGC | 0.110% | 10.2% | 486 |
| TMDX@2019-05-02 | TMDX | -0.109% | -10.0% | 466 |
| MRTX@2013-07-15 | MRTX | -0.107% | -9.9% | 409 |
| APP@2021-04-15 | APP | -0.107% | -9.9% | 392 |
| ASAN@2020-09-30 | ASAN | 0.105% | 9.7% | 476 |
| LASR@2018-04-26 | LASR | -0.103% | -9.5% | 471 |
| NVAX@2004-01-02 | NVAX | -0.099% | -9.1% | 475 |
| LPSN@2004-01-02 | LPSN | 0.096% | 8.8% | 292 |
| NCNO@2020-07-14 | NCNO | 0.094% | 8.7% | 491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00147 | 124.8% | 0.1833% | 8.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00157 | 87.5% | -0.1375% | -6.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00051 | 268.1% | 0.1368% | 6.3% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00152 | 81.7% | 0.1240% | 5.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00160 | 65.6% | 0.1050% | 4.9% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00140 | 69.4% | 0.0974% | 4.5% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00148 | 65.7% | -0.0971% | -4.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00123 | -74.6% | -0.0921% | -4.3% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00131 | 66.3% | 0.0868% | 4.0% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00166 | 50.7% | 0.0839% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.18 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **5,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
