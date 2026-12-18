# r2_pr46_lottery_x_cgo__lotgain_hi

Minus Lot among names in the near-the-high half (252-session high).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 11% / 15% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.02 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.28.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | -0.01 |
| residual Sharpe after momentum and reversal | 0.22 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.03 |
| rank IC x 100 | 0.15 | 0.28 |
| IC t-stat | 2.71 | 3.17 |
| P&L t-stat, gross, unsmoothed | 1.51 | -0.04 |
| Sharpe, gross, best-net half-life | 0.34 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.44 |
| best-net half-life | 5 | 60 |
| style R² | 0.30 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.22** | -0.08 | 0.24 | 0.31 |
| unsmoothed (h0) | 0.51 | 0.22 | -0.08 | 0.24 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.16 | -0.20 | -0.01 | 0.01 | 0.03 | -0.30 | -0.25 | -0.06 | -0.19 | 0.22 | 0.24 | 0.24 | 0.22 | -0.12 | 0.30 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.51 | -1.78% | 2.41% | 19.2% |
| 2 | -0.56 | 0.43 | -0.89% | 1.31% | 10.4% |
| 5 | -0.46 | 0.34 | -0.68% | 0.94% | 7.4% |
| 10 | -0.47 | 0.21 | -0.65% | 0.69% | 5.5% |
| 20 | -0.51 | 0.04 | -0.70% | 0.51% | 4.0% |
| 40 | -0.56 | -0.09 | -0.76% | 0.38% | 3.0% |
| 60 | -0.56 | -0.12 | -0.75% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.12 | 0.12 | 0.13 | 0.12 | 0.11 | 0.13 | 0.13 | 0.09 | 0.10 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.06 | -2.41 | 0.06 | -2.41 | -0.34 | -1.40 |
| 2013 | 0.02 | -1.54 | -4.47 | -1.54 | -4.47 | -1.95 | -3.30 |
| 2014 | 0.21 | 0.91 | -1.78 | 0.91 | -1.78 | 1.25 | 0.01 |
| 2015 | 0.03 | -0.02 | -2.56 | -0.02 | -2.56 | 0.14 | -1.01 |
| 2016 | 0.39 | 1.42 | -0.86 | 1.42 | -0.86 | 1.24 | 0.20 |
| 2017 | 0.24 | 0.13 | -2.21 | 0.13 | -2.21 | -0.53 | -1.64 |
| 2018 | -0.05 | -0.03 | -2.05 | -0.03 | -2.05 | 0.22 | -0.74 |
| 2019 | 0.17 | 1.08 | -1.11 | 1.08 | -1.11 | 0.63 | -0.32 |
| 2020 | 0.16 | 1.40 | 0.74 | 1.40 | 0.74 | 1.04 | 0.65 |
| 2021 | 0.18 | 0.21 | -1.63 | 0.21 | -1.63 | 0.45 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 28% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.85% against 0.89%).
- Against the market: long side 0.48% a year (Sharpe 0.18), short side 0.40% (Sharpe 0.12; positive = its names lagged the market); long share 54%. Raw: long 8.35%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.04% | 0.06 | 0.28 |
| mid | 76% | 0.67% | 0.75 | 0.33 |
| high | 19% | 0.17% | 0.17 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.046% | 5.2% | 306 |
| AAPL@2004-01-02 | AAPL | -0.041% | -4.6% | 1964 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 3.9% | 473 |
| WTW@2004-01-02 | WW | -0.033% | -3.8% | 449 |
| OMI@2004-01-02 | OMI | 0.033% | 3.7% | 1373 |
| SNPS@2004-01-02 | SNPS | 0.032% | 3.6% | 2410 |
| GBX@2004-01-02 | GBX | 0.032% | 3.6% | 1123 |
| ACAD@2004-05-27 | ACAD | 0.032% | 3.6% | 626 |
| UNFI@2004-01-02 | UNFI | 0.031% | 3.5% | 856 |
| LOGI@2004-01-02 | LOGI | -0.031% | -3.5% | 1377 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00167 | 98.0% | -0.1641% | -1.9% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00333 | 47.3% | 0.1574% | 1.8% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00305 | 48.9% | 0.1493% | 1.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00296 | 47.2% | 0.1399% | 1.6% |  |
| 2018-08-10 | TTD@2016-09-21 | TTD | 0.00371 | 37.1% | 0.1379% | 1.6% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | 0.00357 | 37.5% | 0.1342% | 1.5% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | 0.00337 | -39.7% | -0.1339% | -1.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00198 | 63.2% | 0.1254% | 1.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00191 | 62.5% | 0.1193% | 1.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00163 | 71.5% | -0.1162% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.13 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **28,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
