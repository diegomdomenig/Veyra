# r2_pa27_pci_pairs__wt

PA8's weighted form: no R2_MR floor, each pair's z weighted by its R2_MR (5 best pairs).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 11% / 14% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.48 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / -0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.80 |
| residual Sharpe after momentum and reversal | 1.07 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.79 |
| rank IC x 100 | -0.18 | -0.22 |
| IC t-stat | -1.48 | -1.61 |
| P&L t-stat, gross, unsmoothed | 2.22 | 2.32 |
| Sharpe, gross, best-net half-life | 0.26 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **1.07** | -0.32 | 0.28 | 0.61 |
| unsmoothed (h0) | 0.80 | 1.07 | -0.32 | 0.28 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.18 | -0.15 | -0.02 | 0.03 | 0.06 | -0.81 | -0.02 | -0.34 | -0.24 | 0.32 | 0.34 | 0.24 | 0.26 | -0.28 | 0.73 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.80 | -1.62% | 3.20% | 25.4% |
| 2 | -0.15 | 0.62 | -0.36% | 1.54% | 12.2% |
| 5 | -0.12 | 0.45 | -0.29% | 1.10% | 8.7% |
| 10 | -0.08 | 0.37 | -0.20% | 0.86% | 6.8% |
| 20 | -0.04 | 0.30 | -0.11% | 0.64% | 5.1% |
| 40 | -0.01 | 0.26 | -0.02% | 0.50% | 3.9% |
| 60 | -0.04 | 0.21 | -0.10% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.21 | -0.26 | -0.26 | -0.24 | -0.24 | -0.24 | -0.26 | -0.25 | -0.25 | -0.28 | -0.27 | -0.30 | -0.30 | -0.29 | -0.30 | -0.28 | -0.31 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.78 | 0.14 | 1.78 | 0.14 | 0.91 | 0.64 |
| 2013 | -0.08 | 0.99 | -2.36 | 0.99 | -2.36 | 0.56 | 0.05 |
| 2014 | -0.14 | 0.27 | -2.83 | 0.27 | -2.83 | 0.73 | 0.21 |
| 2015 | -0.89 | -1.12 | -3.21 | -1.12 | -3.21 | -1.56 | -1.91 |
| 2016 | 0.13 | 1.31 | -0.69 | 1.31 | -0.69 | 1.09 | 0.75 |
| 2017 | 0.19 | 2.37 | -0.36 | 2.37 | -0.36 | 0.59 | 0.14 |
| 2018 | -0.86 | -1.43 | -3.93 | -1.43 | -3.93 | -0.63 | -1.07 |
| 2019 | -0.12 | 0.46 | -1.24 | 0.46 | -1.24 | 1.13 | 0.84 |
| 2020 | 0.16 | 1.82 | 1.10 | 1.82 | 1.10 | 0.41 | 0.26 |
| 2021 | -0.28 | 0.80 | -0.79 | 0.80 | -0.79 | -0.30 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 86% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.80% against 1.83%).
- Against the market: long side 1.36% a year (Sharpe 0.81), short side 0.47% (Sharpe 0.32; positive = its names lagged the market); long share 74%. Raw: long 9.24%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.80% | 0.88 | 0.29 |
| mid | 23% | 0.42% | 0.41 | 0.32 |
| high | 33% | 0.61% | 0.54 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.059% | 3.2% | 1281 |
| PVAC@2016-12-28 | PVAC | 0.048% | 2.6% | 387 |
| SAH@2004-01-02 | SAH | 0.041% | 2.2% | 2352 |
| PDC@2004-01-05 | PES | 0.038% | 2.1% | 815 |
| CLVS@2011-11-16 | CLVS | 0.037% | 2.0% | 953 |
| RRR@2016-04-27 | RRR | -0.036% | -1.9% | 1002 |
| X@2004-01-02 | X | -0.035% | -1.9% | 2509 |
| CENX@2004-01-02 | CENX | 0.034% | 1.9% | 1443 |
| CNO@2004-01-02 | CNO | 0.033% | 1.8% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.033% | 1.8% | 431 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00215 | 146.0% | 0.3138% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00207 | 119.6% | 0.2474% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2325% | 1.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00165 | 92.6% | -0.1524% | -0.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00182 | -82.8% | 0.1505% | 0.8% | yes |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00219 | 66.0% | -0.1446% | -0.8% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00374 | 38.1% | -0.1423% | -0.8% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00403 | 35.1% | 0.1417% | 0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00214 | -64.1% | -0.1375% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00156 | 83.0% | 0.1293% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.09 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **67,769**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
