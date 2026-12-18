# r2_ow38_cost_basis_overhang__p22

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; CGO against the close of t-22 (without the last month).

Family OW, catalogue idea OW38; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.91** |
| Sharpe, gross, unsmoothed | -1.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.97 / -1.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.89 / -1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 201% / 15% / 24% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.13 |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -3.30% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.55% / -1.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.91 | -0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.28 | -0.74 |
| residual Sharpe after momentum and reversal | -0.97 | -0.53 |
| Sharpe, gross, returns clipped at ±30% | -0.89 | -0.27 |
| rank IC x 100 | 0.08 | 0.44 |
| IC t-stat | 0.27 | 1.26 |
| P&L t-stat, gross, unsmoothed | -1.61 | -1.07 |
| Sharpe, gross, best-net half-life | -0.91 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.91 | **-0.97** | 0.06 | 0.09 | 0.02 |
| unsmoothed (h0) | -1.28 | -1.37 | 0.13 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.09 | -0.22 | 0.04 | -0.12 | -0.28 | 0.08 | -0.05 | 0.62 | 0.16 | -0.16 | -0.10 | 0.28 | -0.00 | 0.03 | 0.60 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | -1.28 | -5.47% | 1.29% | 10.2% |
| 2 | -1.60 | -1.30 | -4.90% | 0.67% | 5.3% |
| 5 | -1.54 | -1.29 | -4.67% | 0.52% | 4.1% |
| 10 | -1.54 | -1.31 | -4.60% | 0.45% | 3.6% |
| 20 | -1.49 | -1.27 | -4.39% | 0.41% | 3.2% |
| 40 | -1.30 | -1.08 | -3.80% | 0.38% | 3.0% |
| 60 | -1.13 | -0.91 | -3.30% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.10 | 0.12 | 0.17 | 0.14 | 0.18 | 0.20 | 0.22 | 0.22 | 0.25 | 0.24 | 0.26 | 0.26 | 0.21 | 0.28 | 0.32 | 0.33 | 0.31 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.47 | -1.16 | -1.36 | -1.51 | -1.98 | -1.16 | -1.36 |
| 2023 | 0.63 | -0.61 | -0.84 | -1.01 | -1.55 | -0.61 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.91

- Top 1% of name-days: 201% of the gross P&L (15% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe -0.89 (return a year -2.53% against -2.68%).
- Against the market: long side -1.55% a year (Sharpe -0.62), short side -1.14% (Sharpe -0.37; positive = its names lagged the market); long share 58%. Raw: long -0.65%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.20% | -0.13 | 0.37 |
| mid | 54% | -1.43% | -0.92 | 0.33 |
| high | 39% | -1.05% | -0.78 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | -0.220% | 8.2% | 20 |
| INGN@2014-02-14 | INGN | 0.174% | -6.5% | 461 |
| FRC@2010-12-09 |  | -0.163% | 6.1% | 333 |
| BBIO@2019-06-27 | BBIO | -0.162% | 6.0% | 501 |
| MARA@2014-07-28 | MARA | 0.145% | -5.4% | 481 |
| SNTA@2007-02-06 | MDGL | -0.141% | 5.3% | 501 |
| KRNT@2015-04-02 | KRNT | -0.133% | 5.0% | 501 |
| ROKU@2017-09-28 | ROKU | -0.130% | 4.8% | 501 |
| KOD@2018-10-04 | KOD | -0.129% | 4.8% | 40 |
| VTIQ@2018-06-11 | NKLA | 0.129% | -4.8% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00088 | 268.1% | -0.2354% | 4.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00231 | -83.1% | 0.1919% | -3.6% | yes |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00196 | 93.9% | -0.1843% | 3.5% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00187 | 97.0% | -0.1813% | 3.4% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00249 | -60.9% | 0.1516% | -2.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00187 | -80.4% | -0.1507% | 2.8% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00149 | 99.7% | -0.1490% | 2.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00109 | 135.8% | 0.1473% | -2.8% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00219 | 65.7% | -0.1439% | 2.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00164 | 87.5% | 0.1435% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.28

- Top 1% of name-days: 142% of the gross P&L (15% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -1.16 (return a year -3.47% against -3.93%).
- Against the market: long side -2.73% a year (Sharpe -1.05), short side -1.21% (Sharpe -0.33; positive = its names lagged the market); long share 69%. Raw: long -1.83%, short -2.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.22% | -0.13 | 0.37 |
| mid | 54% | -2.13% | -1.44 | 0.33 |
| high | 40% | -1.58% | -1.09 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.213% | 5.4% | 501 |
| CCXI@2012-02-08 |  | -0.206% | 5.2% | 209 |
| FRC@2010-12-09 |  | -0.186% | 4.7% | 333 |
| CVNA@2017-04-28 | CVNA | -0.160% | 4.1% | 481 |
| BYND@2019-05-02 | BYND | 0.155% | -3.9% | 501 |
| PSAC@2020-09-02 | FFIE | -0.140% | 3.6% | 20 |
| RYTM@2017-10-05 | RYTM | 0.139% | -3.5% | 437 |
| ARRY@2020-10-15 | ARRY | -0.137% | 3.5% | 501 |
| KRNT@2015-04-02 | KRNT | -0.137% | 3.5% | 501 |
| OM@2020-09-15 | OM | 0.135% | -3.4% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00181 | 109.2% | -0.1978% | 2.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00209 | 93.9% | -0.1958% | 2.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00227 | -83.1% | 0.1887% | -2.4% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00176 | 99.7% | -0.1755% | 2.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00064 | 259.7% | 0.1673% | -2.1% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00176 | 87.5% | 0.1536% | -2.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00056 | 268.1% | -0.1494% | 1.9% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00186 | -80.4% | -0.1492% | 1.9% | yes |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00075 | 198.9% | -0.1488% | 1.9% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00177 | 82.5% | 0.1465% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | -0.10 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **2,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
