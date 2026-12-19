# r2_an78_sr_defended_drop__resp_small

As ctrl_resp, ranks 1,001-2,000 only.

Family AN, catalogue idea AN78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.44** |
| Sharpe, gross, unsmoothed | -1.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.93 / -1.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.73 / -0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 17% / -34% |
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0086 / -1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.13 |
| Sharpe, net, traded one session later | 1.17 |
| Sharpe, net of the cost model ($100M) | 0.59 |
| annual return, net of 5 bps | 2.57% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 2.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.17 | -1.08 |
| residual Sharpe after momentum and reversal | 1.93 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 0.16 |
| rank IC x 100 | 1.03 | 0.24 |
| IC t-stat | 2.09 | 0.61 |
| P&L t-stat, gross, unsmoothed | -1.62 | -1.62 |
| Sharpe, gross, best-net half-life | 1.44 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.13 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.44 | **1.93** | -0.26 | -0.01 | 0.33 |
| unsmoothed (h0) | -1.17 | -1.17 | -0.11 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.03 | -0.19 | -0.21 | 0.19 | 0.04 | -0.58 | -0.05 | -0.19 | -0.06 | 0.15 | 0.18 | 0.03 | 0.14 | -0.17 | 0.48 | 0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | -1.17 | -5.94% | 1.81% | 14.4% |
| 2 | -1.29 | -0.79 | -4.02% | 1.32% | 10.5% |
| 5 | -0.66 | -0.19 | -1.84% | 1.07% | 8.5% |
| 10 | -0.07 | 0.37 | -0.16% | 0.81% | 6.4% |
| 20 | 0.45 | 0.83 | 1.01% | 0.63% | 5.0% |
| 40 | 0.74 | 1.08 | 1.63% | 0.51% | 4.0% |
| 60 | 1.13 | 1.44 | 2.57% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 1.01 | 0.97 | 0.97 | 1.02 | 1.14 | 1.21 | 1.30 | 1.26 | 1.40 | 1.35 | 1.25 | 1.22 | 1.21 | 1.19 | 1.15 | 1.08 | 1.04 | 0.99 | 1.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.22 | 2.15 | 1.80 | -0.84 | -1.54 | 2.15 | 1.80 |
| 2023 | 0.85 | 0.81 | 0.52 | -1.45 | -2.02 | 0.81 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.44

- Top 1% of name-days: 70% of the gross P&L (17% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 3.61% against 3.29%).
- Against the market: long side 0.60% a year (Sharpe 0.18), short side 2.69% (Sharpe 1.06; positive = its names lagged the market); long share 18%. Raw: long 1.51%, short 1.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.08% | 0.63 | 0.45 |
| mid | 64% | 2.11% | 1.23 | 0.36 |
| high | 3% | 0.09% | 0.05 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.410% | -12.5% | 314 |
| IMGN@2004-01-02 | IMGN | 0.347% | 10.6% | 210 |
| RYTM@2017-10-05 | RYTM | -0.339% | -10.3% | 437 |
| CRNCV@2019-09-16 | CRNC | -0.266% | -8.1% | 501 |
| TGTX@2013-05-30 | TGTX | -0.226% | -6.9% | 416 |
| BTAI@2018-03-08 | BTAI | -0.219% | -6.7% | 419 |
| AI@2020-12-09 | AI | -0.176% | -5.4% | 501 |
| MOTV@2021-02-01 | FRGE | 0.164% | 5.0% | 64 |
| MRTX@2013-07-15 | MRTX | 0.163% | 5.0% | 501 |
| VRM@2020-06-09 | VRM | -0.155% | -4.7% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00535 | 135.8% | 0.7270% | 11.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00318 | 81.7% | 0.2595% | 4.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00446 | -57.7% | -0.2577% | -3.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00089 | 259.7% | -0.2300% | -3.5% |  |
| 2022-01-27 | TGTX@2013-05-30 | TGTX | 0.00543 | -40.5% | -0.2201% | -3.4% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00289 | -63.8% | -0.1845% | -2.8% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00175 | 99.7% | -0.1744% | -2.7% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00187 | 92.9% | 0.1742% | 2.7% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00250 | 69.3% | -0.1734% | -2.7% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | 0.00335 | 51.2% | 0.1716% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.17

- Top 1% of name-days: 11% of the gross P&L (34% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.79 (return a year -2.39% against -3.89%).
- Against the market: long side -3.90% a year (Sharpe -0.90), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long -1.74%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | -1.29% | -0.55 | 0.44 |
| mid | 62% | -2.40% | -0.93 | 0.36 |
| high | 5% | -0.19% | -0.13 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKRO@2019-06-20 | AKRO | -0.529% | 13.6% | 291 |
| CHGG@2013-11-13 | CHGG | -0.399% | 10.3% | 490 |
| BTAI@2018-03-08 | BTAI | -0.399% | 10.3% | 408 |
| TGTX@2013-05-30 | TGTX | -0.394% | 10.1% | 405 |
| NVAX@2004-01-02 | NVAX | 0.386% | -9.9% | 490 |
| RYTM@2017-10-05 | RYTM | -0.374% | 9.6% | 426 |
| VSCO@2021-08-03 | VSCO | 0.360% | -9.3% | 356 |
| FATE@2013-10-01 | FATE | -0.354% | 9.1% | 365 |
| SMTC@2004-01-02 | SMTC | -0.353% | 9.1% | 490 |
| PTIE@2004-01-02 | SAVA | -0.342% | 8.8% | 490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.02034 | -61.5% | -1.2498% | 16.2% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.01226 | -62.6% | -0.7676% | 9.9% |  |
| 2022-01-11 | ACCD@2020-07-02 | ACCD | 0.02082 | 27.7% | 0.5764% | -7.5% |  |
| 2023-01-09 | FATE@2013-10-01 | FATE | 0.02089 | 24.3% | 0.5075% | -6.6% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | 0.01655 | 30.0% | 0.4965% | -6.4% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.00973 | -49.3% | -0.4795% | 6.2% |  |
| 2022-04-07 | NEO@2012-12-10 | NEO | 0.02082 | 21.6% | 0.4494% | -5.8% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | 0.01207 | -37.1% | -0.4474% | 5.8% |  |
| 2022-12-19 | GOSS@2019-02-08 | GOSS | 0.01610 | -25.6% | -0.4127% | 5.3% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | 0.00718 | -53.6% | -0.3851% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.40 | 0.81 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **7,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
