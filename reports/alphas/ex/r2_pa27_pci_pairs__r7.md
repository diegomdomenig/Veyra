# r2_pa27_pci_pairs__r7

PA27 with the R2_MR floor at 0.7.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / 19% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.78 |
| residual Sharpe after momentum and reversal | 1.06 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.75 |
| rank IC x 100 | -0.20 | -0.25 |
| IC t-stat | -1.62 | -1.75 |
| P&L t-stat, gross, unsmoothed | 2.20 | 2.26 |
| Sharpe, gross, best-net half-life | 0.25 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **1.06** | -0.33 | 0.27 | 0.60 |
| unsmoothed (h0) | 0.77 | 1.06 | -0.33 | 0.27 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.18 | -0.15 | -0.02 | 0.03 | 0.05 | -0.81 | -0.02 | -0.34 | -0.23 | 0.33 | 0.34 | 0.23 | 0.26 | -0.28 | 0.73 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.77 | -1.59% | 3.13% | 24.9% |
| 2 | -0.15 | 0.61 | -0.36% | 1.54% | 12.2% |
| 5 | -0.15 | 0.43 | -0.36% | 1.12% | 8.9% |
| 10 | -0.13 | 0.34 | -0.31% | 0.89% | 7.0% |
| 20 | -0.08 | 0.26 | -0.22% | 0.66% | 5.2% |
| 40 | -0.02 | 0.25 | -0.05% | 0.50% | 4.0% |
| 60 | -0.07 | 0.18 | -0.18% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.21 | -0.22 | -0.27 | -0.26 | -0.25 | -0.26 | -0.26 | -0.28 | -0.28 | -0.26 | -0.30 | -0.30 | -0.32 | -0.33 | -0.32 | -0.32 | -0.30 | -0.33 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.77 | 0.18 | 1.77 | 0.18 | 0.86 | 0.59 |
| 2013 | -0.12 | 0.87 | -2.14 | 0.87 | -2.14 | 0.67 | 0.14 |
| 2014 | -0.20 | 0.45 | -2.44 | 0.45 | -2.44 | 0.73 | 0.23 |
| 2015 | -0.88 | -1.06 | -3.03 | -1.06 | -3.03 | -1.17 | -1.52 |
| 2016 | 0.12 | 1.19 | -0.73 | 1.19 | -0.73 | 0.95 | 0.62 |
| 2017 | 0.15 | 2.21 | -0.35 | 2.21 | -0.35 | 0.46 | 0.02 |
| 2018 | -0.87 | -1.49 | -3.82 | -1.49 | -3.82 | -1.09 | -1.52 |
| 2019 | -0.13 | 0.44 | -1.19 | 0.44 | -1.19 | 1.05 | 0.76 |
| 2020 | 0.11 | 1.75 | 1.03 | 1.75 | 1.03 | 0.42 | 0.26 |
| 2021 | -0.25 | 0.91 | -0.63 | 0.91 | -0.63 | -0.17 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.74% against 1.79%).
- Against the market: long side 1.31% a year (Sharpe 0.77), short side 0.48% (Sharpe 0.32; positive = its names lagged the market); long share 73%. Raw: long 9.20%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.80% | 0.85 | 0.29 |
| mid | 23% | 0.41% | 0.40 | 0.33 |
| high | 32% | 0.57% | 0.50 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.063% | 3.5% | 1239 |
| PVAC@2016-12-28 | PVAC | 0.046% | 2.6% | 366 |
| SAH@2004-01-02 | SAH | 0.041% | 2.3% | 2163 |
| CENX@2004-01-02 | CENX | 0.039% | 2.2% | 1202 |
| X@2004-01-02 | X | -0.039% | -2.2% | 2461 |
| CNO@2004-01-02 | CNO | 0.039% | 2.1% | 2475 |
| CLVS@2011-11-16 | CLVS | 0.038% | 2.1% | 890 |
| PDC@2004-01-05 | PES | 0.036% | 2.0% | 815 |
| PUMP@2017-03-17 | PUMP | 0.034% | 1.9% | 428 |
| GPRE@2006-03-15 | GPRE | 0.034% | 1.9% | 684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00122 | 295.4% | 0.3601% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00218 | 146.0% | 0.3179% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00232 | 119.6% | 0.2772% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00199 | -82.8% | 0.1650% | 0.9% | yes |
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.00449 | 35.1% | 0.1579% | 0.9% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00236 | 66.0% | -0.1555% | -0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00167 | 92.6% | -0.1544% | -0.9% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | -0.00396 | 38.1% | -0.1510% | -0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00224 | -64.1% | -0.1438% | -0.8% |  |
| 2020-03-25 | ROLL@2005-08-10 | ROLL | 0.00561 | 25.2% | 0.1414% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.06 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **67,489**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
