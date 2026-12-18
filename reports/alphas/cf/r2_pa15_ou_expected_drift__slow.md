# r2_pa15_ou_expected_drift__slow

Control for __fast: the distance only in the slower half (gated).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.26 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.35 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 15% / 28% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.35 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.16 | 0.29 |
| residual Sharpe after momentum and reversal | 0.26 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.33 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 0.98 | 1.31 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.44 |
| Sharpe, gross, best-net half-life | 0.23 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.26** | 0.22 | 0.04 | 0.29 |
| unsmoothed (h0) | 0.16 | 0.02 | 0.21 | 0.06 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.13 | 0.25 | 0.07 | -0.01 | -0.17 | 0.64 | 0.06 | 0.25 | 0.13 | -0.23 | -0.28 | -0.15 | -0.21 | 0.17 | 0.61 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.16 | -6.18% | 6.25% | 49.6% |
| 2 | -1.07 | 0.36 | -2.19% | 2.67% | 21.2% |
| 5 | -0.73 | 0.23 | -1.47% | 1.68% | 13.3% |
| 10 | -0.70 | 0.04 | -1.37% | 1.19% | 9.5% |
| 20 | -0.60 | -0.03 | -1.17% | 0.86% | 6.8% |
| 40 | -0.33 | 0.11 | -0.66% | 0.64% | 5.1% |
| 60 | -0.16 | 0.23 | -0.33% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.21 | 0.14 | 0.24 | 0.25 | 0.18 | 0.18 | 0.13 | 0.08 | 0.17 | 0.10 | 0.05 | 0.19 | 0.12 | 0.12 | -0.02 | -0.01 | 0.19 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.07 | -0.72 | -2.08 | -0.81 | -3.75 | 0.15 | -0.21 |
| 2023 | 0.32 | 1.62 | 0.08 | 1.31 | -2.05 | 0.34 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: -71% of the gross P&L (15% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.70% against 0.73%).
- Against the market: long side 0.94% a year (Sharpe 0.72), short side -0.21% (Sharpe -0.17; positive = its names lagged the market); long share 129%. Raw: long 1.88%, short -1.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 175% | 1.28% | 1.19 | 0.32 |
| mid | -40% | -0.30% | -0.27 | 0.33 |
| high | -35% | -0.25% | -0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBIX@2004-01-02 | EBIX | 0.139% | 19.0% | 482 |
| CVNA@2017-04-28 | CVNA | 0.122% | 16.7% | 413 |
| OSH@2020-08-06 |  | -0.116% | -15.8% | 355 |
| EYE@2017-10-26 | EYE | -0.115% | -15.7% | 501 |
| CLSK@2020-01-24 | CLSK | -0.104% | -14.2% | 125 |
| RETA@2016-05-26 |  | -0.102% | -13.9% | 439 |
| EVA@2015-04-29 | EVA | 0.099% | 13.6% | 326 |
| RNG@2013-09-27 | RNG | 0.098% | 13.3% | 501 |
| HYFM@2020-12-10 | HYFM | 0.095% | 12.9% | 80 |
| FCBP@2004-01-02 |  | 0.092% | 12.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00222 | -74.6% | 0.1659% | 11.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00123 | 109.2% | 0.1338% | 9.2% |  |
| 2022-07-13 | ATRA@2014-10-16 | ATRA | -0.00234 | -55.1% | 0.1288% | 8.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00156 | 75.9% | -0.1183% | -8.1% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00206 | -53.6% | -0.1104% | -7.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00086 | 124.8% | -0.1077% | -7.4% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.00252 | -42.7% | 0.1076% | 7.4% |  |
| 2023-06-06 | NVCR@2015-10-02 | NVCR | -0.00242 | -43.0% | 0.1040% | 7.1% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00207 | -49.4% | 0.1021% | 7.0% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00173 | 58.8% | -0.1018% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -192% of the gross P&L (10% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.18% against 0.33%).
- Against the market: long side 0.45% a year (Sharpe 0.32), short side -0.13% (Sharpe -0.10; positive = its names lagged the market); long share 138%. Raw: long 1.38%, short -1.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 404% | 1.32% | 1.15 | 0.32 |
| mid | -132% | -0.43% | -0.36 | 0.33 |
| high | -172% | -0.56% | -0.52 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBIX@2004-01-02 | EBIX | 0.225% | 68.7% | 207 |
| EYE@2017-10-26 | EYE | -0.143% | -43.6% | 383 |
| MSTR@2004-01-02 | MSTR | -0.135% | -41.4% | 335 |
| YMAB@2018-09-21 | YMAB | -0.122% | -37.1% | 133 |
| ARCT@2017-11-16 | ARCT | 0.117% | 35.7% | 232 |
| CVNA@2017-04-28 | CVNA | 0.112% | 34.1% | 249 |
| CLSK@2020-01-24 | CLSK | -0.108% | -33.0% | 82 |
| CYRX@2015-07-24 | CYRX | 0.106% | 32.4% | 261 |
| RNG@2013-09-27 | RNG | 0.099% | 30.2% | 195 |
| FMC@2004-01-02 | FMC | 0.099% | 30.2% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00164 | 109.2% | 0.1785% | 27.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00195 | -74.6% | 0.1456% | 22.4% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00240 | 58.8% | -0.1412% | -21.7% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00219 | -59.6% | -0.1303% | -20.0% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00189 | -63.8% | -0.1207% | -18.5% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00171 | -70.5% | 0.1206% | 18.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00137 | 87.5% | -0.1203% | -18.5% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | -0.00217 | -53.6% | 0.1161% | 17.8% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00213 | -53.6% | -0.1142% | -17.5% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00142 | 75.9% | -0.1078% | -16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.12 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **2,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
