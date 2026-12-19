# r2_ps33_clv_resid__1530

Main on the 15:30 panel: u of t to 15:30, then full days t-1, t-2.

Family PS, catalogue idea PS33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.34 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.59 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 13% / 51% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 12.5% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 1.70% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.33 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | 0.26 | 0.01 |
| residual Sharpe after momentum and reversal | 1.34 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.16 |
| rank IC x 100 | -0.09 | -0.29 |
| IC t-stat | -0.52 | -1.18 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.01 |
| Sharpe, gross, best-net half-life | 0.96 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.52 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.96 | **1.34** | -0.25 | 0.04 | 0.36 |
| unsmoothed (h0) | 0.26 | 0.23 | -0.02 | 0.12 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.33 | 0.16 | 0.08 | 0.05 | 0.46 | -0.57 | -0.08 | -0.07 | -0.41 | -0.07 | -0.21 | -0.27 | -0.21 | -0.01 | 0.52 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.29 | 0.26 | -11.04% | 11.18% | 88.7% |
| 2 | -3.54 | 0.35 | -5.69% | 6.00% | 47.6% |
| 5 | -1.91 | 0.62 | -3.24% | 4.05% | 32.1% |
| 10 | -1.00 | 0.76 | -1.81% | 2.93% | 23.3% |
| 20 | -0.26 | 0.93 | -0.52% | 2.12% | 16.9% |
| 40 | 0.13 | 0.96 | 0.29% | 1.57% | 12.5% |
| 60 | 0.03 | 0.74 | 0.07% | 1.34% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.04 | -0.33 | -0.21 | -0.17 | 0.04 | -0.06 | 0.16 | -0.05 | -0.16 | -0.14 | -0.17 | -0.12 | -0.20 | -0.15 | -0.20 | -0.09 | -0.19 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.15 | 0.33 | -0.44 | -0.47 | -7.54 | 0.33 | -0.44 |
| 2023 | -0.03 | 1.71 | 0.82 | 1.12 | -7.04 | 1.71 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.96

- Top 1% of name-days: 126% of the gross P&L (13% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.22% against 2.11%).
- Against the market: long side 0.45% a year (Sharpe 0.30), short side 1.70% (Sharpe 1.54; positive = its names lagged the market); long share 21%. Raw: long 1.32%, short 0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.69% | 0.58 | 0.34 |
| mid | 49% | 1.03% | 0.87 | 0.34 |
| high | 18% | 0.39% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.338% | 16.0% | 210 |
| VKTX@2015-04-29 | VKTX | 0.312% | 14.8% | 192 |
| INDO@2019-12-19 | INDO | -0.172% | -8.1% | 169 |
| PSAC@2020-09-02 | FFIE | 0.145% | 6.9% | 20 |
| RXDX@2021-03-12 |  | 0.144% | 6.8% | 187 |
| CFVI@2021-04-14 | RUM | 0.129% | 6.1% | 251 |
| SIGA@2004-01-02 | SIGA | -0.127% | -6.0% | 274 |
| VTYX@2021-10-21 | VTYX | 0.104% | 5.0% | 230 |
| PRVB@2018-07-24 |  | 0.102% | 4.9% | 81 |
| UPST@2020-12-16 | UPST | 0.102% | 4.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00545 | 135.8% | 0.7395% | 17.7% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00735 | 69.3% | 0.5090% | 12.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00171 | 165.7% | 0.2840% | 6.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00078 | 259.7% | 0.2023% | 4.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00288 | 66.5% | 0.1914% | 4.6% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00201 | 82.0% | 0.1649% | 3.9% |  |
| 2022-05-09 | INDO@2019-12-19 | INDO | 0.00589 | -22.7% | -0.1339% | -3.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00049 | 268.1% | 0.1304% | 3.1% |  |
| 2022-05-16 | INDO@2019-12-19 | INDO | 0.00478 | 27.1% | 0.1295% | 3.1% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00220 | 57.5% | 0.1267% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 173% of the gross P&L (10% of the absolute contributions); top 10 names: -121%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.45% against 0.39%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side 0.37% (Sharpe 0.40; positive = its names lagged the market); long share 4%. Raw: long 0.95%, short -0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.07% | 0.08 | 0.34 |
| mid | -28% | -0.11% | -0.12 | 0.34 |
| high | 110% | 0.43% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | -0.096% | -24.4% | 501 |
| AEHR@2004-01-02 | AEHR | 0.087% | 22.1% | 501 |
| BYND@2019-05-02 | BYND | -0.084% | -21.3% | 501 |
| RLAY@2020-07-16 | RLAY | -0.083% | -21.2% | 397 |
| GNRC@2010-02-11 | GNRC | -0.080% | -20.3% | 501 |
| RETA@2016-05-26 |  | -0.079% | -20.2% | 435 |
| NFE@2019-01-31 | NFE | -0.073% | -18.5% | 501 |
| ZNTL@2020-04-03 | ZNTL | -0.071% | -17.9% | 480 |
| PTIE@2004-01-02 | SAVA | 0.070% | 17.8% | 500 |
| MBI@2004-01-02 | MBI | -0.069% | -17.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00060 | 268.1% | -0.1615% | -20.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00078 | 198.9% | -0.1553% | -19.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00047 | 259.7% | 0.1216% | 15.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00087 | 135.8% | 0.1182% | 15.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00086 | 124.8% | 0.1073% | 13.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00107 | 97.0% | -0.1041% | -13.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00117 | 87.5% | -0.1026% | -13.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00103 | 99.7% | -0.1025% | -13.1% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00113 | 79.2% | -0.0897% | -11.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00104 | 82.5% | 0.0855% | 10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.18 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **6,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
