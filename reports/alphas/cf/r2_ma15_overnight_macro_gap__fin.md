# r2_ma15_overnight_macro_gap__fin

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR, CRD and USD terms only (exposures the stock's investors do not watch), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.89** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.87 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.82 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 11% / 22% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 15.7% |
| cost-model cost a year | 4.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.50 |
| residual Sharpe after momentum and reversal | 0.87 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.63 |
| rank IC x 100 | -0.19 | -0.25 |
| IC t-stat | -0.68 | -0.78 |
| P&L t-stat, gross, unsmoothed | -0.54 | -0.73 |
| Sharpe, gross, best-net half-life | 0.89 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.89 | **0.87** | 0.20 | 0.02 | 0.18 |
| unsmoothed (h0) | -0.37 | -0.34 | -0.02 | -0.12 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | -0.03 | -0.15 | -0.13 | -0.11 | 0.45 | -0.02 | 0.01 | 0.27 | 0.20 | 0.41 | 0.30 | 0.37 | -0.07 | 0.44 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.23 | -0.37 | -16.81% | 15.56% | 123.5% |
| 2 | -3.87 | 0.50 | -9.66% | 10.65% | 84.5% |
| 5 | -2.61 | 0.48 | -6.35% | 7.25% | 57.5% |
| 10 | -1.87 | 0.47 | -4.44% | 5.31% | 42.1% |
| 20 | -1.32 | 0.32 | -3.16% | 3.66% | 29.1% |
| 40 | -0.27 | 0.86 | -0.65% | 2.48% | 19.7% |
| 60 | -0.03 | 0.89 | -0.07% | 1.98% | 15.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | 0.16 | 0.12 | 0.22 | 0.42 | -0.20 | 0.53 | -0.53 | -0.32 | 0.23 | 0.27 | 0.55 | 0.62 | -0.39 | -0.46 | -0.11 | 0.04 | 0.35 | 0.38 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.05 | 1.17 | 0.23 | 0.13 | -4.65 | 1.17 | 0.23 |
| 2023 | -0.33 | 0.56 | -0.35 | -1.27 | -9.34 | 0.56 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.89

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.99% against 2.16%).
- Against the market: long side 1.88% a year (Sharpe 1.04), short side 0.28% (Sharpe 0.21; positive = its names lagged the market); long share 87%. Raw: long 2.79%, short -0.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.43% | 1.15 | 0.31 |
| mid | 47% | 1.02% | 0.88 | 0.32 |
| high | -13% | -0.29% | -0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.168% | 7.8% | 81 |
| CENX@2004-01-02 | CENX | 0.134% | 6.2% | 480 |
| COIN@2021-04-14 | COIN | -0.103% | -4.8% | 120 |
| FMCI@2018-09-12 | TTCF | 0.097% | 4.5% | 123 |
| ASAN@2020-09-30 | ASAN | 0.094% | 4.3% | 246 |
| NSTG@2013-06-26 | NSTG | 0.087% | 4.0% | 376 |
| ZNTL@2020-04-03 | ZNTL | 0.087% | 4.0% | 162 |
| CRK@2004-01-02 | CRK | -0.083% | -3.8% | 501 |
| CYTK@2004-04-29 | CYTK | 0.082% | 3.8% | 501 |
| SI@2019-11-07 | SI | -0.080% | -3.7% | 227 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.01447 | 24.5% | -0.3545% | -8.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00112 | 259.7% | 0.2899% | 6.8% |  |
| 2022-05-09 | OVV@2020-01-27 | OVV | -0.00928 | -14.9% | 0.1387% | 3.2% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00130 | 93.9% | 0.1221% | 2.8% |  |
| 2022-02-02 | MGI@2004-07-01 | MGI | -0.01227 | 9.3% | -0.1144% | -2.7% |  |
| 2022-03-09 | BILL@2019-12-12 | BILL | 0.01286 | 8.9% | 0.1140% | 2.7% |  |
| 2022-02-03 | MGI@2004-07-01 | MGI | -0.01261 | -8.8% | 0.1115% | 2.6% |  |
| 2022-02-08 | CENX@2004-01-02 | CENX | 0.00918 | 11.9% | 0.1089% | 2.5% |  |
| 2023-03-21 | VKTX@2015-04-29 | VKTX | -0.00538 | -19.3% | 0.1041% | 2.4% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00127 | 81.8% | -0.1040% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 45% of the gross P&L (9% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.08% against -1.00%).
- Against the market: long side 0.63% a year (Sharpe 0.33), short side -1.65% (Sharpe -0.85; positive = its names lagged the market); long share -62%. Raw: long 1.57%, short -2.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -112% | 1.12% | 0.88 | 0.31 |
| mid | 83% | -0.83% | -0.62 | 0.32 |
| high | 129% | -1.29% | -0.99 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.080% | 8.0% | 80 |
| FATE@2013-10-01 | FATE | 0.078% | -7.8% | 376 |
| EXPE@2005-08-09 | EXPE | -0.075% | 7.5% | 501 |
| SDGR@2020-02-06 | SDGR | 0.073% | -7.4% | 414 |
| TEN@2004-01-02 |  | 0.073% | -7.3% | 223 |
| YETI@2018-10-25 | YETI | 0.072% | -7.2% | 501 |
| BAND@2017-11-10 | BAND | 0.071% | -7.1% | 501 |
| NVRO@2014-11-06 | NVRO | -0.071% | 7.1% | 501 |
| AL@2011-04-19 | AL | -0.071% | 7.1% | 501 |
| SNTA@2007-02-06 | MDGL | 0.067% | -6.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00056 | 259.7% | -0.1445% | 7.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00140 | 93.9% | 0.1313% | -6.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00045 | 268.1% | 0.1197% | -6.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00106 | 82.5% | -0.0873% | 4.4% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00124 | 58.8% | 0.0728% | -3.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00036 | 198.9% | 0.0711% | -3.6% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00120 | 52.2% | 0.0627% | -3.2% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00072 | -80.4% | 0.0580% | -2.9% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00043 | 118.4% | -0.0514% | 2.6% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | -0.00110 | -46.2% | 0.0508% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.01 | -0.68 |

## Trials

Trials in this window, every evaluation counted: **1,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
