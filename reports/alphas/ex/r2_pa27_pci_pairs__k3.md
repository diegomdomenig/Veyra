# r2_pa27_pci_pairs__k3

PA27 with each stock's 3 best pairs.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.77 |
| residual Sharpe after momentum and reversal | 1.02 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.75 |
| rank IC x 100 | -0.18 | -0.23 |
| IC t-stat | -1.58 | -1.73 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.26 |
| Sharpe, gross, best-net half-life | 0.25 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **1.02** | -0.30 | 0.26 | 0.60 |
| unsmoothed (h0) | 0.77 | 1.02 | -0.30 | 0.26 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.18 | -0.15 | -0.02 | 0.03 | 0.05 | -0.80 | -0.01 | -0.34 | -0.24 | 0.33 | 0.34 | 0.23 | 0.26 | -0.28 | 0.73 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.77 | -1.87% | 3.28% | 26.0% |
| 2 | -0.28 | 0.57 | -0.61% | 1.60% | 12.7% |
| 5 | -0.24 | 0.39 | -0.53% | 1.15% | 9.1% |
| 10 | -0.18 | 0.31 | -0.42% | 0.90% | 7.1% |
| 20 | -0.11 | 0.26 | -0.26% | 0.67% | 5.3% |
| 40 | -0.04 | 0.25 | -0.10% | 0.51% | 4.1% |
| 60 | -0.05 | 0.21 | -0.13% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.18 | -0.19 | -0.23 | -0.24 | -0.23 | -0.22 | -0.22 | -0.25 | -0.25 | -0.25 | -0.29 | -0.29 | -0.31 | -0.33 | -0.31 | -0.32 | -0.31 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.60 | -0.22 | 1.60 | -0.22 | 0.80 | 0.52 |
| 2013 | -0.13 | 0.97 | -2.33 | 0.97 | -2.33 | 0.61 | 0.08 |
| 2014 | -0.12 | 0.48 | -2.74 | 0.48 | -2.74 | 0.77 | 0.26 |
| 2015 | -0.86 | -1.31 | -3.47 | -1.31 | -3.47 | -1.45 | -1.81 |
| 2016 | 0.12 | 0.95 | -1.10 | 0.95 | -1.10 | 1.09 | 0.73 |
| 2017 | 0.15 | 2.36 | -0.45 | 2.36 | -0.45 | 0.56 | 0.10 |
| 2018 | -0.80 | -1.51 | -4.08 | -1.51 | -4.08 | -0.98 | -1.43 |
| 2019 | -0.11 | 0.49 | -1.35 | 0.49 | -1.35 | 1.22 | 0.91 |
| 2020 | 0.14 | 1.90 | 1.09 | 1.90 | 1.09 | 0.36 | 0.20 |
| 2021 | -0.28 | 0.87 | -0.85 | 0.87 | -0.85 | -0.19 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.62% against 1.66%).
- Against the market: long side 1.22% a year (Sharpe 0.76), short side 0.43% (Sharpe 0.30; positive = its names lagged the market); long share 74%. Raw: long 9.10%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.68% | 0.80 | 0.28 |
| mid | 20% | 0.34% | 0.34 | 0.33 |
| high | 38% | 0.63% | 0.56 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.068% | 4.1% | 1240 |
| PETD@2004-01-02 | PDCE | -0.057% | -3.4% | 2506 |
| CLVS@2011-11-16 | CLVS | 0.041% | 2.5% | 911 |
| CENX@2004-01-02 | CENX | 0.040% | 2.4% | 1254 |
| SAH@2004-01-02 | SAH | 0.040% | 2.4% | 2310 |
| WAL@2005-06-30 | WAL | -0.037% | -2.3% | 2456 |
| CNO@2004-01-02 | CNO | 0.036% | 2.2% | 2475 |
| CREE@2004-01-02 | WOLF | -0.036% | -2.2% | 1613 |
| X@2004-01-02 | X | -0.033% | -2.0% | 2459 |
| IBP@2014-02-13 | IBP | -0.032% | -2.0% | 1164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00105 | 295.4% | 0.3108% | 1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00215 | 119.6% | 0.2570% | 1.6% |  |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00488 | 35.1% | 0.1717% | 1.0% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00239 | 66.0% | -0.1576% | -1.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00185 | -82.8% | 0.1535% | 0.9% | yes |
| 2020-04-06 | ICHR@2016-12-09 | ICHR | 0.00505 | 29.7% | 0.1500% | 0.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00196 | 72.0% | 0.1410% | 0.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00201 | 66.3% | -0.1331% | -0.8% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00348 | 38.1% | -0.1326% | -0.8% |  |
| 2020-03-26 | TGI@2004-01-02 | TGI | 0.00415 | 31.7% | 0.1315% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.14 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **67,517**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
