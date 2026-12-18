# r2_fq16_loss_firm_rd_driven__blend

Loss firms: mean of the ranks of the main score and __share (R&D's share of the loss).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -513% / 11% / -360% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.34% / 2.03% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.53 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.53 |
| residual Sharpe after momentum and reversal | 0.16 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.73 |
| rank IC x 100 | 0.68 | 1.41 |
| IC t-stat | 2.20 | 3.33 |
| P&L t-stat, gross, unsmoothed | 0.16 | 0.75 |
| Sharpe, gross, best-net half-life | 0.17 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.40 |
| best-net half-life | 60 | 0 |
| style R² | 0.14 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.16** | 0.06 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.11 | 0.11 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.15 | -0.09 | 0.03 | -0.01 | -0.14 | 0.04 | 0.07 | -0.00 | 0.11 | -0.12 | -0.17 | 0.23 | -0.11 | -0.03 | 0.14 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.11 | -0.30% | 0.58% | 4.6% |
| 2 | -0.06 | 0.11 | -0.29% | 0.53% | 4.2% |
| 5 | -0.07 | 0.09 | -0.34% | 0.51% | 4.1% |
| 10 | -0.12 | 0.04 | -0.56% | 0.50% | 4.0% |
| 20 | -0.11 | 0.05 | -0.53% | 0.50% | 3.9% |
| 40 | -0.01 | 0.16 | -0.03% | 0.49% | 3.9% |
| 60 | 0.00 | 0.17 | 0.01% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.69 | 0.69 | 0.73 | 0.71 | 0.69 | 0.71 | 0.71 | 0.71 | 0.68 | 0.69 | 0.64 | 0.66 | 0.65 | 0.64 | 0.62 | 0.63 | 0.60 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.83 | -0.10 | -0.27 | -0.28 | -0.47 | -0.10 | -0.27 |
| 2023 | 0.53 | 0.48 | 0.32 | 0.59 | 0.41 | 0.48 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -513% of the gross P&L (11% of the absolute contributions); top 10 names: -360%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.84% against 0.74%).
- Against the market: long side -1.34% a year (Sharpe -0.16), short side 2.03% (Sharpe 0.23; positive = its names lagged the market); long share -196%. Raw: long -0.50%, short 1.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 140% | 1.04% | 0.37 | 0.41 |
| mid | -122% | -0.90% | -0.32 | 0.36 |
| high | 82% | 0.61% | 0.29 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -1.065% | -143.4% | 501 |
| NVAX@2004-01-02 | NVAX | -0.716% | -96.5% | 501 |
| CDXS@2010-04-22 | CDXS | -0.475% | -63.9% | 252 |
| PRVB@2018-07-24 |  | -0.447% | -60.2% | 81 |
| GDRX@2020-09-23 | GDRX | 0.401% | 54.1% | 161 |
| ACVA@2021-03-24 | ACVA | -0.399% | -53.7% | 376 |
| IMGN@2004-01-02 | IMGN | 0.394% | 53.1% | 210 |
| PTAC@2020-01-13 | PRCH | 0.384% | 51.7% | 83 |
| AXSM@2015-11-19 | AXSM | -0.384% | -51.7% | 501 |
| ENTA@2013-03-21 | ENTA | -0.365% | -49.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00739 | 268.1% | -1.9801% | -134.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00387 | 259.7% | -1.0040% | -68.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00717 | 87.5% | 0.6279% | 42.5% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00749 | -74.6% | 0.5584% | 37.8% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00648 | 79.2% | 0.5129% | 34.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00735 | 68.4% | -0.5030% | -34.1% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00740 | 65.7% | -0.4861% | -32.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00316 | 135.8% | 0.4291% | 29.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00573 | 68.5% | 0.3925% | 26.6% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | -0.00747 | -47.9% | 0.3576% | 24.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -1164% of the gross P&L (11% of the absolute contributions); top 10 names: -517%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.79% against 0.53%).
- Against the market: long side -2.30% a year (Sharpe -0.24), short side 2.74% (Sharpe 0.28; positive = its names lagged the market); long share -532%. Raw: long -1.44%, short 1.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 251% | 1.32% | 0.44 | 0.42 |
| mid | -444% | -2.33% | -0.81 | 0.36 |
| high | 293% | 1.54% | 0.68 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.991% | -188.6% | 501 |
| NVAX@2004-01-02 | NVAX | -0.665% | -126.5% | 490 |
| CDXS@2010-04-22 | CDXS | -0.558% | -106.2% | 252 |
| PRVB@2018-07-24 |  | -0.442% | -84.1% | 81 |
| IMGN@2004-01-02 | IMGN | 0.412% | 78.5% | 210 |
| ENTA@2013-03-21 | ENTA | -0.410% | -78.0% | 501 |
| AXSM@2015-11-19 | AXSM | -0.408% | -77.6% | 501 |
| ACVA@2021-03-24 | ACVA | -0.403% | -76.7% | 376 |
| PTAC@2020-01-13 | PRCH | 0.389% | 74.1% | 83 |
| ARQT@2020-01-31 | ARQT | 0.360% | 68.4% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00691 | 268.1% | -1.8516% | -177.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00385 | 259.7% | -0.9990% | -95.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00773 | 87.5% | 0.6761% | 64.7% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00856 | 65.7% | -0.5625% | -53.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00736 | -74.6% | 0.5493% | 52.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00764 | 68.4% | -0.5223% | -50.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00629 | 82.8% | 0.5203% | 49.8% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00641 | 79.2% | 0.5081% | 48.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00423 | 109.2% | -0.4623% | -44.3% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00583 | 68.5% | 0.3993% | 38.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.49 | 1.00 |

## Trials

Trials in this window, every evaluation counted: **2,066**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
