# r2_ps56_rev_gate_ac_lag__1530_w21_zr

__1530_w21 with rho_1 on clip(x/sigma, +-3).

Family PS, catalogue idea PS56; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.19 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.03 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.17 |
| Sharpe, net, traded one session later | -1.23 |
| Sharpe, net of the cost model ($100M) | -3.93 |
| annual return, net of 5 bps | -2.84% |
| daily turnover | 18.5% |
| cost-model cost a year | 6.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 0.15% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.23 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.09 | -0.08 |
| residual Sharpe after momentum and reversal | 0.19 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.11 |
| rank IC x 100 | 0.25 | 0.23 |
| IC t-stat | 1.90 | 1.25 |
| P&L t-stat, gross, unsmoothed | 0.12 | -0.14 |
| Sharpe, gross, best-net half-life | -0.14 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.54 | -0.82 |
| best-net half-life | 60 | 40 |
| style R² | 0.33 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.18 | **0.19** | -0.07 | 0.15 | 0.21 |
| unsmoothed (h0) | 0.09 | 0.05 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.39 | 0.17 | 0.00 | 0.06 | 0.26 | -0.41 | -0.21 | 0.07 | -0.35 | -0.06 | -0.09 | -0.21 | -0.17 | 0.16 | 0.33 | -1.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.10 | 0.09 | -16.26% | 16.13% | 128.0% |
| 2 | -7.62 | -0.56 | -11.26% | 10.19% | 80.9% |
| 5 | -5.08 | -0.41 | -7.83% | 6.95% | 55.1% |
| 10 | -3.41 | -0.07 | -5.41% | 5.05% | 40.1% |
| 20 | -2.17 | 0.18 | -3.61% | 3.67% | 29.1% |
| 40 | -1.62 | 0.04 | -2.90% | 2.72% | 21.6% |
| 60 | -1.54 | -0.14 | -2.84% | 2.33% | 18.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.14 | -0.04 | -0.11 | 0.01 | -0.07 | -0.05 | -0.04 | -0.12 | 0.04 | 0.02 | -0.14 | 0.09 | 0.08 | -0.04 | 0.10 | 0.20 | 0.03 | 0.01 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.20 | -1.03 | -3.22 | 0.76 | -10.56 | -1.22 | -2.50 |
| 2023 | 0.31 | 1.62 | -0.95 | -0.70 | -13.99 | 1.24 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.18

- Top 1% of name-days: 108% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.04% against 0.31%).
- Against the market: long side 0.47% a year (Sharpe 0.41), short side -0.15% (Sharpe -0.17; positive = its names lagged the market); long share 148%. Raw: long 1.37%, short -1.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 257% | 0.79% | 0.76 | 0.34 |
| mid | 32% | 0.10% | 0.11 | 0.33 |
| high | -189% | -0.58% | -0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.227% | 73.8% | 187 |
| VKTX@2015-04-29 | VKTX | -0.180% | -58.7% | 192 |
| CVNA@2017-04-28 | CVNA | -0.178% | -57.8% | 481 |
| HMST@2012-02-10 | HMST | -0.127% | -41.3% | 461 |
| PRVB@2018-07-24 |  | 0.115% | 37.3% | 81 |
| CENX@2004-01-02 | CENX | 0.113% | 36.9% | 480 |
| CDLX@2018-02-09 | CDLX | 0.110% | 35.9% | 293 |
| AFRM@2021-01-13 | AFRM | -0.103% | -33.7% | 500 |
| IMGN@2004-01-02 | IMGN | 0.100% | 32.6% | 210 |
| PSAC@2020-09-02 | FFIE | -0.097% | -31.5% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00265 | 165.7% | 0.4389% | 71.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00122 | 259.7% | 0.3172% | 51.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00186 | 135.8% | 0.2522% | 41.3% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00319 | 69.3% | -0.2214% | -36.2% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | 0.00603 | -23.7% | -0.1430% | -23.4% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00210 | -67.2% | -0.1408% | -23.0% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00146 | -80.6% | 0.1179% | 19.3% | yes |
| 2022-05-03 | HRMY@2020-08-19 | HRMY | 0.00615 | -17.6% | -0.1081% | -17.7% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | 0.00557 | -18.5% | -0.1031% | -16.9% |  |
| 2023-11-09 | VERX@2020-07-29 | VERX | 0.00474 | 21.0% | 0.0996% | 16.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -691% of the gross P&L (10% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.41% against 0.12%).
- Against the market: long side 0.03% a year (Sharpe 0.03), short side 0.09% (Sharpe 0.12; positive = its names lagged the market); long share 23%. Raw: long 0.96%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 503% | 0.60% | 0.79 | 0.33 |
| mid | -151% | -0.18% | -0.22 | 0.34 |
| high | -252% | -0.30% | -0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCBP@2004-01-02 |  | -0.141% | -118.1% | 482 |
| RETA@2016-05-26 |  | -0.135% | -113.2% | 435 |
| TREE@2008-08-21 | TREE | 0.114% | 95.6% | 501 |
| BBBY@2004-01-02 | BBBY | 0.108% | 90.3% | 190 |
| MSTR@2004-01-02 | MSTR | 0.099% | 82.6% | 501 |
| TGI@2004-01-02 | TGI | -0.095% | -79.4% | 501 |
| IPOE@2020-11-30 | SOFI | 0.092% | 77.0% | 439 |
| CUBI@2013-05-16 | CUBI | -0.084% | -70.6% | 501 |
| CDLX@2018-02-09 | CDLX | 0.081% | 68.0% | 293 |
| DMYI@2021-01-04 | IONQ | -0.076% | -63.5% | 418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00082 | 198.9% | -0.1629% | -68.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00055 | 268.1% | -0.1482% | -62.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00057 | 165.7% | 0.0951% | 40.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00063 | 135.8% | 0.0859% | 36.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00090 | 93.9% | 0.0849% | 35.7% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00107 | -74.6% | 0.0796% | 33.5% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00121 | 65.6% | -0.0794% | -33.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00090 | 81.7% | -0.0737% | -31.0% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00117 | -61.8% | -0.0723% | -30.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00102 | 67.7% | 0.0690% | 29.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.33 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **4,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
