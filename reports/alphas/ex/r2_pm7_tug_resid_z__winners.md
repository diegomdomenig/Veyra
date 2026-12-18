# r2_pm7_tug_resid_z__winners

Main among past winners only (12-1 total T-stat above the median).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.13 | -0.55 |
| residual Sharpe after momentum and reversal | 0.35 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.03 |
| rank IC x 100 | 0.01 | -0.02 |
| IC t-stat | 0.10 | -0.22 |
| P&L t-stat, gross, unsmoothed | -0.38 | -1.56 |
| Sharpe, gross, best-net half-life | 0.35 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.35** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.13 | -0.12 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | -0.16 | 0.02 | -0.05 | -0.25 | 0.09 | 0.06 | 0.02 | 0.10 | -0.01 | -0.04 | 0.06 | 0.04 | -0.12 | 0.13 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | -0.13 | -2.32% | 1.86% | 14.8% |
| 2 | -0.81 | -0.08 | -1.25% | 0.87% | 6.9% |
| 5 | -0.60 | -0.05 | -0.92% | 0.60% | 4.7% |
| 10 | -0.45 | 0.02 | -0.68% | 0.46% | 3.6% |
| 20 | -0.30 | 0.10 | -0.46% | 0.36% | 2.9% |
| 40 | -0.13 | 0.24 | -0.19% | 0.31% | 2.4% |
| 60 | -0.01 | 0.35 | -0.02% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | -0.01 | -0.00 | 0.01 | 0.02 | 0.01 | 0.02 | 0.04 | 0.03 | 0.02 | 0.03 | 0.03 | 0.07 | 0.04 | 0.08 | 0.07 | 0.06 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 2.17 | 1.77 | 1.20 | -0.40 | 2.17 | 1.77 |
| 2013 | -0.04 | 1.04 | 0.55 | 0.15 | -1.61 | 1.04 | 0.55 |
| 2014 | -0.36 | -1.04 | -1.48 | -1.68 | -3.46 | -1.04 | -1.48 |
| 2015 | -0.16 | -0.82 | -1.24 | -0.39 | -1.93 | -0.82 | -1.24 |
| 2016 | -0.01 | 2.80 | 2.39 | 1.64 | 0.13 | 2.80 | 2.39 |
| 2017 | -0.31 | -0.47 | -0.94 | -0.98 | -2.75 | -0.47 | -0.94 |
| 2018 | 0.65 | 3.69 | 3.31 | 2.89 | 1.55 | 3.69 | 3.31 |
| 2019 | 0.38 | -0.84 | -1.15 | 0.50 | -0.72 | -0.84 | -1.15 |
| 2020 | -0.03 | -0.10 | -0.42 | -1.19 | -2.07 | -0.10 | -0.42 |
| 2021 | -0.20 | -1.56 | -1.85 | -2.44 | -3.67 | -1.56 | -1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 4% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.50% against 0.52%).
- Against the market: long side 0.40% a year (Sharpe 0.18), short side 0.11% (Sharpe 0.05; positive = its names lagged the market); long share 79%. Raw: long 8.27%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | 0.74% | 0.94 | 0.30 |
| mid | 20% | 0.10% | 0.12 | 0.34 |
| high | -61% | -0.32% | -0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | 13.2% | 2285 |
| CVNA@2017-04-28 | CVNA | 0.056% | 10.7% | 903 |
| MRNA@2018-12-07 | MRNA | -0.048% | -9.2% | 446 |
| TDSC@2004-01-02 | DDD | -0.046% | -8.8% | 2434 |
| NVAX@2004-01-02 | NVAX | -0.044% | -8.4% | 965 |
| NTRA@2015-07-02 | NTRA | 0.041% | 7.9% | 838 |
| ARQL@2004-01-02 |  | -0.039% | -7.6% | 169 |
| MOXC@2016-11-15 | MOXC | -0.039% | -7.5% | 85 |
| DW@2004-01-02 | LCII | 0.036% | 6.9% | 2517 |
| TEAM@2015-12-10 | TEAM | 0.036% | 6.8% | 1212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00275 | 103.9% | -0.2859% | -5.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00322 | 74.3% | -0.2390% | -4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2051% | -3.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00214 | -91.8% | 0.1962% | 3.8% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00130 | 134.8% | 0.1750% | 3.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00214 | -81.2% | 0.1738% | 3.3% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00189 | 91.1% | -0.1725% | -3.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00182 | 87.3% | -0.1593% | -3.1% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00268 | -55.7% | 0.1493% | 2.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00233 | -62.9% | 0.1467% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 167% of the gross P&L (12% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.20% against -0.21%).
- Against the market: long side 0.19% a year (Sharpe 0.07), short side -0.44% (Sharpe -0.17; positive = its names lagged the market); long share -76%. Raw: long 8.06%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | 0.31% | 0.36 | 0.30 |
| mid | -56% | 0.12% | 0.12 | 0.34 |
| high | 306% | -0.64% | -0.70 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.058% | 27.6% | 1003 |
| MRNA@2018-12-07 | MRNA | -0.057% | 27.0% | 421 |
| TGH@2007-10-10 | TGH | 0.052% | -24.9% | 855 |
| CVNA@2017-04-28 | CVNA | 0.048% | -22.8% | 777 |
| NVAX@2004-01-02 | NVAX | -0.044% | 21.1% | 644 |
| GME@2004-01-02 | GME | 0.043% | -20.4% | 718 |
| NTRA@2015-07-02 | NTRA | 0.042% | -20.1% | 771 |
| VIR@2019-10-11 | VIR | -0.042% | 20.1% | 96 |
| TSLA@2010-06-29 | TSLA | -0.041% | 19.6% | 1530 |
| MOXC@2016-11-15 | MOXC | -0.040% | 19.1% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00333 | 74.3% | -0.2475% | 11.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00232 | 103.9% | -0.2405% | 11.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00206 | -91.8% | 0.1892% | -9.0% | yes |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | -0.00272 | 57.2% | -0.1556% | 7.4% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | -0.00276 | -55.7% | 0.1540% | -7.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00172 | -81.2% | 0.1396% | -6.7% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00155 | 87.3% | -0.1355% | 6.5% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | -0.00229 | 58.5% | -0.1339% | 6.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00212 | -62.9% | 0.1335% | -6.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00226 | -57.8% | 0.1308% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.02 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **18,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
