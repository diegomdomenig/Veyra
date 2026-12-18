# r2_fc3_fund_breadth__tenq

Breadth over the five lines only the 10-Q shows: CFO change, asset turnover, receivables and inventory vs revenue, CFO > NI (at least 3).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 2.37 |
| IC t-stat (Newey-West, 10 lags) | 6.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.57 |
| residual Sharpe after momentum and reversal | 0.54 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.62 |
| rank IC x 100 | 0.55 | 0.59 |
| IC t-stat | 6.84 | 6.67 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.71 |
| Sharpe, gross, best-net half-life | 0.64 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.54** | 0.21 | 0.00 | 0.36 |
| unsmoothed (h0) | 0.66 | 0.54 | 0.21 | 0.00 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.02 | 0.02 | -0.01 | -0.06 | 0.52 | -0.07 | 0.16 | 0.16 | -0.24 | -0.23 | -0.08 | -0.11 | 0.40 | 0.43 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.66 | 0.24% | 0.55% | 4.4% |
| 2 | 0.02 | 0.47 | 0.03% | 0.47% | 3.7% |
| 5 | -0.01 | 0.41 | -0.02% | 0.44% | 3.5% |
| 10 | 0.03 | 0.43 | 0.05% | 0.41% | 3.3% |
| 20 | 0.14 | 0.52 | 0.23% | 0.38% | 3.0% |
| 40 | 0.26 | 0.61 | 0.44% | 0.34% | 2.7% |
| 60 | 0.30 | 0.64 | 0.51% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.49 | 0.46 | 0.46 | 0.45 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 | 0.42 | 0.41 | 0.42 | 0.42 | 0.41 | 0.40 | 0.40 | 0.41 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 2.55 | 1.88 | 2.55 | 1.88 | 2.62 | 2.16 |
| 2013 | 0.35 | 1.11 | 0.33 | 1.11 | 0.33 | 0.49 | 0.02 |
| 2014 | 0.63 | 1.46 | 0.71 | 1.46 | 0.71 | 1.56 | 1.07 |
| 2015 | 0.80 | 1.13 | 0.55 | 1.13 | 0.55 | 1.29 | 0.90 |
| 2016 | 0.47 | -0.93 | -1.51 | -0.93 | -1.51 | -0.85 | -1.19 |
| 2017 | 1.21 | 3.19 | 2.64 | 3.19 | 2.64 | 2.15 | 1.84 |
| 2018 | 0.64 | 1.67 | 1.04 | 1.67 | 1.04 | 1.16 | 0.77 |
| 2019 | -0.05 | -0.17 | -0.81 | -0.17 | -0.81 | -1.50 | -1.92 |
| 2020 | -0.12 | -1.65 | -1.95 | -1.65 | -1.95 | -1.10 | -1.34 |
| 2021 | 0.81 | 1.75 | 1.31 | 1.75 | 1.31 | 2.19 | 1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -76% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.10% against 1.05%).
- Against the market: long side 0.92% a year (Sharpe 0.86), short side 0.12% (Sharpe 0.13; positive = its names lagged the market); long share 89%. Raw: long 8.79%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.30% | 0.37 | 0.32 |
| mid | 45% | 0.47% | 0.58 | 0.33 |
| high | 26% | 0.28% | 0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -5.1% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.048% | 4.5% | 985 |
| NFLX@2004-01-02 | NFLX | -0.031% | -3.0% | 2517 |
| SM@2004-01-02 | SM | -0.029% | -2.8% | 2307 |
| NVCR@2015-10-02 | NVCR | 0.029% | 2.8% | 1113 |
| IMGN@2004-01-02 | IMGN | 0.029% | 2.7% | 1340 |
| TUP@2004-01-02 | TUP | 0.028% | 2.7% | 2368 |
| ADPT@2014-06-25 | ADPT | 0.028% | 2.7% | 442 |
| CWH@2016-10-07 | CWH | 0.028% | 2.6% | 1070 |
| TLRY@2018-07-19 | TLRY | 0.027% | 2.6% | 586 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00130 | 172.2% | 0.2232% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1510% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1355% | 1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00130 | 103.9% | -0.1350% | -1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00126 | -92.8% | 0.1169% | 1.1% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00121 | 88.3% | 0.1068% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 130.4% | -0.1036% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00111 | 92.7% | -0.1032% | -1.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00108 | 92.8% | -0.1002% | -1.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00141 | 69.2% | 0.0975% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.59 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **22,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
