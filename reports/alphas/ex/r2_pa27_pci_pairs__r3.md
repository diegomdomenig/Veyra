# r2_pa27_pci_pairs__r3

PA27 with the R2_MR floor at 0.3.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 11% / 14% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.40 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / -0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.84 |
| residual Sharpe after momentum and reversal | 1.11 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.83 |
| rank IC x 100 | -0.17 | -0.21 |
| IC t-stat | -1.40 | -1.53 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.43 |
| Sharpe, gross, best-net half-life | 0.29 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.21 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **1.11** | -0.31 | 0.29 | 0.60 |
| unsmoothed (h0) | 0.84 | 1.11 | -0.31 | 0.29 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.18 | -0.15 | -0.02 | 0.03 | 0.05 | -0.81 | -0.01 | -0.34 | -0.24 | 0.33 | 0.34 | 0.24 | 0.26 | -0.28 | 0.73 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.84 | -1.67% | 3.37% | 26.8% |
| 2 | -0.14 | 0.66 | -0.32% | 1.61% | 12.8% |
| 5 | -0.11 | 0.48 | -0.26% | 1.14% | 9.1% |
| 10 | -0.07 | 0.39 | -0.18% | 0.89% | 7.1% |
| 20 | -0.01 | 0.34 | -0.03% | 0.66% | 5.3% |
| 40 | 0.02 | 0.29 | 0.06% | 0.51% | 4.0% |
| 60 | -0.00 | 0.24 | -0.00% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.18 | -0.19 | -0.24 | -0.24 | -0.23 | -0.22 | -0.22 | -0.25 | -0.25 | -0.24 | -0.27 | -0.27 | -0.30 | -0.30 | -0.30 | -0.30 | -0.29 | -0.31 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.88 | 0.19 | 1.88 | 0.19 | 0.96 | 0.69 |
| 2013 | -0.06 | 1.06 | -2.35 | 1.06 | -2.35 | 0.77 | 0.25 |
| 2014 | -0.11 | 0.29 | -2.97 | 0.29 | -2.97 | 0.76 | 0.24 |
| 2015 | -0.91 | -1.17 | -3.34 | -1.17 | -3.34 | -1.50 | -1.85 |
| 2016 | 0.17 | 1.47 | -0.62 | 1.47 | -0.62 | 1.24 | 0.90 |
| 2017 | 0.18 | 2.42 | -0.42 | 2.42 | -0.42 | 0.49 | 0.04 |
| 2018 | -0.85 | -1.22 | -3.85 | -1.22 | -3.85 | -0.63 | -1.07 |
| 2019 | -0.14 | 0.44 | -1.32 | 0.44 | -1.32 | 1.13 | 0.84 |
| 2020 | 0.16 | 1.84 | 1.10 | 1.84 | 1.10 | 0.42 | 0.27 |
| 2021 | -0.27 | 0.82 | -0.82 | 0.82 | -0.82 | -0.30 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.92% against 1.95%).
- Against the market: long side 1.44% a year (Sharpe 0.87), short side 0.51% (Sharpe 0.35; positive = its names lagged the market); long share 74%. Raw: long 9.32%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.86% | 0.92 | 0.29 |
| mid | 23% | 0.45% | 0.44 | 0.32 |
| high | 33% | 0.64% | 0.56 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.065% | 3.3% | 1260 |
| PVAC@2016-12-28 | PVAC | 0.048% | 2.5% | 366 |
| SAH@2004-01-02 | SAH | 0.044% | 2.3% | 2321 |
| RRR@2016-04-27 | RRR | -0.037% | -1.9% | 981 |
| PUMP@2017-03-17 | PUMP | 0.037% | 1.9% | 431 |
| CLVS@2011-11-16 | CLVS | 0.037% | 1.9% | 932 |
| CENX@2004-01-02 | CENX | 0.036% | 1.8% | 1359 |
| CNO@2004-01-02 | CNO | 0.035% | 1.8% | 2496 |
| PDC@2004-01-05 | PES | 0.035% | 1.8% | 815 |
| X@2004-01-02 | X | -0.033% | -1.7% | 2488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00206 | 146.0% | 0.3007% | 1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00210 | 119.6% | 0.2517% | 1.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00194 | -82.8% | 0.1605% | 0.8% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00162 | 92.6% | -0.1504% | -0.8% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00377 | 38.1% | -0.1437% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1434% | 0.7% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00407 | 35.1% | 0.1431% | 0.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00216 | 66.0% | -0.1426% | -0.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00170 | 83.0% | 0.1407% | 0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00130 | 108.3% | -0.1404% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.09 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **67,461**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
