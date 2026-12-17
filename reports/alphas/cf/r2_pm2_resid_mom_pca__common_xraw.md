# r2_pm2_resid_mom_pca__common_xraw

PCA factor part 12-1 with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.07 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.89 |
| Sharpe, net, traded one session later | 0.89 |
| Sharpe, net of the cost model ($100M) | 0.72 |
| annual return, net of 5 bps | 3.16% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 2.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.61 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.49 |
| residual Sharpe after momentum and reversal | 1.09 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.64 |
| rank IC x 100 | 0.45 | 1.24 |
| IC t-stat | 1.20 | 2.22 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.76 |
| Sharpe, gross, best-net half-life | 1.06 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.89 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.91 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.06 | **1.09** | -0.08 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.62 | -0.15 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.15 | -0.40 | -0.06 | -0.13 | -0.16 | -0.11 | -0.06 | -0.17 | 0.18 | 0.22 | 0.60 | 0.55 | 0.57 | -0.29 | 0.64 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.56 | 0.39% | 1.30% | 10.3% |
| 2 | 0.38 | 0.64 | 1.31% | 0.64% | 5.1% |
| 5 | 0.55 | 0.76 | 1.91% | 0.49% | 3.9% |
| 10 | 0.67 | 0.86 | 2.31% | 0.42% | 3.3% |
| 20 | 0.74 | 0.92 | 2.59% | 0.38% | 3.0% |
| 40 | 0.82 | 0.99 | 2.92% | 0.36% | 2.8% |
| 60 | 0.89 | 1.06 | 3.16% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.42 | 0.37 | 0.32 | 0.31 | 0.34 | 0.38 | 0.37 | 0.32 | 0.31 | 0.29 | 0.30 | 0.32 | 0.37 | 0.42 | 0.34 | 0.37 | 0.36 | 0.36 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.34 | 1.21 | 1.07 | 0.98 | 0.61 | 1.21 | 1.07 |
| 2023 | 0.57 | 0.87 | 0.65 | -0.03 | -0.61 | 0.87 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.06

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 3.76% against 3.76%).
- Against the market: long side 1.49% a year (Sharpe 0.97), short side 2.19% (Sharpe 0.99; positive = its names lagged the market); long share 41%. Raw: long 2.34%, short 1.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.35% | 0.21 | 0.34 |
| mid | 59% | 2.21% | 1.43 | 0.34 |
| high | 32% | 1.21% | 0.88 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.165% | -4.4% | 333 |
| PRVB@2018-07-24 |  | -0.128% | -3.4% | 81 |
| ENTA@2013-03-21 | ENTA | -0.123% | -3.3% | 501 |
| NAKD@2015-12-18 | CENN | 0.097% | 2.6% | 20 |
| EVA@2015-04-29 | EVA | 0.097% | 2.6% | 378 |
| RXDX@2021-03-12 |  | 0.096% | 2.6% | 157 |
| APP@2021-04-15 | APP | 0.096% | 2.6% | 261 |
| GMHI@2019-03-25 | LAZR | 0.096% | 2.5% | 400 |
| PTAC@2020-01-13 | PRCH | 0.095% | 2.5% | 83 |
| EGRX@2014-02-12 | EGRX | -0.093% | -2.5% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00110 | 259.7% | -0.2860% | -3.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00108 | 165.7% | 0.1792% | 2.4% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | -0.00172 | 82.0% | -0.1411% | -1.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00111 | 118.4% | 0.1310% | 1.8% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00192 | -62.6% | 0.1205% | 1.6% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00119 | 93.9% | 0.1121% | 1.5% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00220 | 50.3% | 0.1109% | 1.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00055 | 198.9% | 0.1097% | 1.5% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | 0.00249 | 42.0% | 0.1047% | 1.4% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00205 | 50.6% | -0.1040% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -35% of the gross P&L (12% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 2.29% against 1.94%).
- Against the market: long side 0.62% a year (Sharpe 0.39), short side 1.25% (Sharpe 0.59; positive = its names lagged the market); long share 33%. Raw: long 1.46%, short 0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.10% | -0.06 | 0.34 |
| mid | 71% | 1.38% | 0.92 | 0.33 |
| high | 34% | 0.67% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.180% | -9.3% | 333 |
| CVNA@2017-04-28 | CVNA | -0.137% | -7.0% | 481 |
| PRVB@2018-07-24 |  | -0.109% | -5.6% | 81 |
| ENTA@2013-03-21 | ENTA | -0.106% | -5.5% | 501 |
| RYTM@2017-10-05 | RYTM | -0.097% | -5.0% | 416 |
| MARA@2014-07-28 | MARA | -0.095% | -4.9% | 481 |
| EHTH@2006-10-13 | EHTH | -0.093% | -4.8% | 189 |
| NAKD@2015-12-18 | CENN | 0.092% | 4.7% | 20 |
| PRTA@2012-12-21 | PRTA | 0.091% | 4.7% | 501 |
| ZS@2018-03-16 | ZS | 0.087% | 4.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00095 | 259.7% | -0.2462% | -6.4% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | -0.00234 | 95.5% | -0.2229% | -5.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00119 | 118.4% | 0.1410% | 3.7% |  |
| 2022-07-25 | HCCHW@2018-07-18 | RDBX | -0.00139 | 82.0% | -0.1140% | -3.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00129 | 87.5% | 0.1132% | 2.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00126 | 82.8% | -0.1041% | -2.7% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00183 | 54.1% | -0.0990% | -2.6% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00108 | 87.8% | -0.0950% | -2.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00136 | 68.4% | -0.0928% | -2.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00137 | 67.7% | 0.0927% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.76 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
