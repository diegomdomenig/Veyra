# r2_ps56_rev_gate_ac_lag__1530_w21_zr_bot

__1530_w21_zr within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.70 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.32 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 15% / 99% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.82 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -3.87 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 18.0% |
| cost-model cost a year | 9.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.75 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.51 | 0.51 |
| residual Sharpe after momentum and reversal | 0.70 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.46 |
| rank IC x 100 | 0.28 | 0.29 |
| IC t-stat | 2.54 | 2.19 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.75 |
| Sharpe, gross, best-net half-life | 0.42 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.46 |
| best-net half-life | 60 | 40 |
| style R² | 0.17 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.67 | **0.70** | -0.06 | 0.12 | 0.09 |
| unsmoothed (h0) | 0.51 | 0.50 | -0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.25 | 0.11 | -0.01 | 0.05 | 0.21 | -0.28 | -0.12 | 0.07 | -0.20 | 0.00 | -0.01 | -0.11 | -0.13 | 0.14 | 0.17 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.68 | 0.51 | -15.59% | 16.24% | 128.9% |
| 2 | -5.32 | 0.05 | -10.25% | 10.11% | 80.2% |
| 5 | -3.36 | 0.27 | -6.58% | 6.85% | 54.4% |
| 10 | -2.06 | 0.53 | -4.13% | 4.96% | 39.3% |
| 20 | -1.15 | 0.67 | -2.41% | 3.58% | 28.4% |
| 40 | -0.75 | 0.55 | -1.67% | 2.64% | 20.9% |
| 60 | -0.71 | 0.42 | -1.58% | 2.26% | 18.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.04 | -0.03 | -0.18 | 0.06 | 0.01 | 0.18 | 0.02 | -0.03 | 0.07 | 0.01 | -0.29 | -0.05 | -0.00 | -0.02 | -0.17 | 0.14 | -0.06 | 0.08 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.30 | -1.33 | -3.23 | 1.11 | -7.49 | -1.37 | -2.44 |
| 2023 | 0.26 | 2.59 | 0.81 | -0.19 | -10.10 | 2.48 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.67

- Top 1% of name-days: 100% of the gross P&L (15% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.62% against 1.42%).
- Against the market: long side 1.66% a year (Sharpe 0.77), short side -0.24% (Sharpe -0.14; positive = its names lagged the market); long share 117%. Raw: long 2.57%, short -1.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.10% | 0.63 | 0.64 |
| mid | 20% | 0.29% | 0.24 | 0.36 |
| high | 2% | 0.03% | 0.18 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | 0.417% | 29.4% | 186 |
| IMGN@2004-01-02 | IMGN | 0.270% | 19.1% | 208 |
| HMST@2012-02-10 | HMST | -0.233% | -16.5% | 461 |
| PRVB@2018-07-24 |  | 0.225% | 15.9% | 80 |
| VTYX@2021-10-21 | VTYX | 0.202% | 14.3% | 229 |
| CDLX@2018-02-09 | CDLX | 0.193% | 13.6% | 292 |
| OM@2020-09-15 | OM | -0.180% | -12.7% | 146 |
| ACMR@2017-11-03 | ACMR | 0.176% | 12.4% | 501 |
| AERI@2013-10-25 |  | 0.171% | 12.1% | 231 |
| LPSN@2004-01-02 | LPSN | 0.165% | 11.6% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00537 | 165.7% | 0.8888% | 31.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00216 | 259.7% | 0.5609% | 19.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00411 | 135.8% | 0.5580% | 19.8% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00395 | -67.2% | -0.2654% | -9.4% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00293 | -80.6% | 0.2359% | 8.4% | yes |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00375 | -49.9% | -0.1874% | -6.7% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00319 | -57.7% | 0.1843% | 6.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00068 | 268.1% | -0.1820% | -6.5% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | 0.00734 | -23.7% | -0.1741% | -6.2% |  |
| 2023-05-08 | NSSC@2004-02-24 | NSSC | 0.00677 | 23.6% | 0.1601% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -87% of the gross P&L (10% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.35% against 0.91%).
- Against the market: long side 0.48% a year (Sharpe 0.26), short side 0.43% (Sharpe 0.23; positive = its names lagged the market); long share 53%. Raw: long 1.40%, short -0.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.79% | 0.56 | 0.66 |
| mid | 13% | 0.12% | 0.10 | 0.34 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.277% | -30.5% | 291 |
| TREE@2008-08-21 | TREE | 0.215% | 23.8% | 490 |
| TGI@2004-01-02 | TGI | -0.183% | -20.2% | 501 |
| CDLX@2018-02-09 | CDLX | 0.171% | 18.8% | 292 |
| CUBI@2013-05-16 | CUBI | -0.169% | -18.6% | 501 |
| CRMT@2004-01-02 | CRMT | 0.139% | 15.3% | 501 |
| TPIC@2016-07-22 | TPIC | -0.138% | -15.3% | 439 |
| GOSS@2019-02-08 | GOSS | 0.137% | 15.2% | 252 |
| RILY@2015-07-16 | RILY | -0.134% | -14.8% | 396 |
| LBIO@2015-02-26 | IOVA | 0.133% | 14.7% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00162 | 198.9% | -0.3227% | -17.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00105 | 268.1% | -0.2825% | -15.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00229 | 93.9% | 0.2152% | 11.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00112 | 165.7% | 0.1861% | 10.3% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00219 | -74.6% | 0.1633% | 9.1% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00249 | 65.6% | -0.1632% | -9.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00117 | 135.8% | 0.1592% | 8.8% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00209 | -70.5% | -0.1474% | -8.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00165 | 87.5% | -0.1444% | -8.0% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00189 | 71.8% | -0.1359% | -7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.45 | nan |

## Trials

Trials in this window, every evaluation counted: **4,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
