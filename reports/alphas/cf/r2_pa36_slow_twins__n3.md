# r2_pa36_slow_twins__n3

PA36 with the gap summed over 3 sessions.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.76 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.84 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 15% / -25% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / 0.84% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 1.12 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 1.12 |
| residual Sharpe after momentum and reversal | 1.76 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 1.08 |
| rank IC x 100 | -0.08 | 0.13 |
| IC t-stat | -0.28 | 0.36 |
| P&L t-stat, gross, unsmoothed | 0.55 | 1.63 |
| Sharpe, gross, best-net half-life | 0.82 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.82 | **1.76** | -0.51 | 0.25 | 0.71 |
| unsmoothed (h0) | 0.41 | 0.46 | 0.00 | 0.55 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.47 | 0.41 | -0.07 | 0.01 | -0.00 | 0.40 | -0.73 | -0.30 | 0.05 | -0.41 | 0.08 | 0.07 | -0.10 | 0.04 | -0.07 | 0.72 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.31 | 0.41 | -9.10% | 9.98% | 79.2% |
| 2 | -1.69 | 0.26 | -5.25% | 5.79% | 45.9% |
| 5 | -1.04 | 0.29 | -3.39% | 4.10% | 32.5% |
| 10 | -0.54 | 0.48 | -1.79% | 3.12% | 24.8% |
| 20 | -0.10 | 0.65 | -0.35% | 2.28% | 18.1% |
| 40 | 0.14 | 0.68 | 0.46% | 1.61% | 12.8% |
| 60 | 0.37 | 0.82 | 1.27% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.23 | -0.40 | -0.09 | -0.22 | -0.05 | -0.21 | -0.07 | 0.00 | 0.05 | -0.07 | -0.05 | 0.02 | 0.28 | 0.28 | -0.01 | -0.39 | -0.24 | 0.14 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.32 | 0.62 | 0.23 | -0.29 | -3.52 | 0.62 | 0.23 |
| 2023 | 0.15 | 1.14 | 0.57 | 1.42 | -3.13 | 1.14 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.82

- Top 1% of name-days: 90% of the gross P&L (15% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.85% against 2.83%).
- Against the market: long side 2.01% a year (Sharpe 1.12), short side 0.84% (Sharpe 0.44; positive = its names lagged the market); long share 70%. Raw: long 2.91%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.88% | 0.69 | 0.33 |
| mid | 41% | 1.16% | 0.79 | 0.32 |
| high | 28% | 0.80% | 0.39 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.276% | -9.8% | 333 |
| CYTK@2004-04-29 | CYTK | 0.173% | 6.1% | 495 |
| APAT@2004-01-02 | CLFD | -0.163% | -5.8% | 225 |
| KRTX@2019-06-28 | KRTX | -0.160% | -5.7% | 393 |
| RDWR@2004-01-02 | RDWR | 0.160% | 5.6% | 501 |
| QURE@2014-02-05 | QURE | -0.159% | -5.6% | 387 |
| MCRB@2015-06-26 | MCRB | 0.155% | 5.5% | 83 |
| CHRS@2014-11-06 | CHRS | -0.149% | -5.3% | 264 |
| INMD@2019-08-08 | INMD | -0.149% | -5.3% | 435 |
| KOD@2018-10-04 | KOD | -0.146% | -5.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00470 | 46.5% | 0.2185% | 3.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00248 | 82.5% | 0.2045% | 3.6% |  |
| 2023-08-10 | APP@2021-04-15 | APP | -0.00744 | 26.5% | -0.1971% | -3.5% |  |
| 2022-11-10 | PTC@2004-01-02 | PAR | 0.00788 | 24.0% | 0.1891% | 3.4% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00215 | -80.4% | -0.1728% | -3.1% | yes |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00272 | -61.5% | -0.1672% | -3.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00123 | 135.8% | 0.1671% | 3.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00195 | -83.1% | 0.1622% | 2.9% | yes |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00216 | 71.8% | -0.1549% | -2.8% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00218 | 67.7% | 0.1475% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 56% of the gross P&L (10% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.98% against 1.13%).
- Against the market: long side 1.14% a year (Sharpe 0.65), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 2.06%, short -0.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -92% | -1.04% | -1.03 | 0.27 |
| mid | 106% | 1.20% | 1.02 | 0.32 |
| high | 85% | 0.97% | 0.63 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | 0.170% | 15.0% | 433 |
| APPY@2007-08-28 | RIOT | -0.123% | -10.8% | 410 |
| FVRR@2019-06-13 | FVRR | 0.121% | 10.7% | 501 |
| NOVA@2019-07-25 | NOVA | 0.113% | 10.0% | 501 |
| SD@2016-10-04 | SD | -0.100% | -8.8% | 393 |
| PCR@2004-01-02 | TPC | 0.099% | 8.8% | 413 |
| EGO@2004-01-02 | EGO | -0.096% | -8.5% | 501 |
| SILK@2019-04-04 | SILK | -0.095% | -8.4% | 366 |
| ERI@2014-09-22 | CZR | 0.095% | 8.4% | 459 |
| AYX@2017-03-24 | AYX | 0.093% | 8.2% | 433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00210 | 56.0% | 0.1177% | 5.2% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00167 | 67.7% | 0.1134% | 5.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00119 | 92.9% | 0.1104% | 4.9% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00215 | -45.7% | -0.0981% | -4.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00142 | 68.5% | 0.0973% | 4.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00101 | 93.9% | -0.0944% | -4.2% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00167 | 49.9% | 0.0834% | 3.7% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00136 | 60.7% | 0.0825% | 3.7% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00160 | -49.4% | 0.0792% | 3.5% |  |
| 2023-08-03 | UPWK@2018-10-03 | UPWK | 0.00175 | 44.2% | 0.0773% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.71 | 0.08 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **5,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
