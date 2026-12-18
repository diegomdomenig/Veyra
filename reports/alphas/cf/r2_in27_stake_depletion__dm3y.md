# r2_in27_stake_depletion__dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples) (variant e), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.32 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 11% / -10% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.87 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | 0.15 |
| residual Sharpe after momentum and reversal | 1.32 | 1.59 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.72 |
| rank IC x 100 | -0.19 | -0.29 |
| IC t-stat | -1.10 | -1.21 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.24 |
| Sharpe, gross, best-net half-life | 0.89 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.89 | **1.32** | -0.20 | -0.03 | 0.38 |
| unsmoothed (h0) | 0.09 | 0.37 | -0.27 | 0.01 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.18 | -0.12 | 0.15 | 0.07 | 0.11 | -0.65 | -0.03 | -0.18 | -0.09 | -0.15 | -0.21 | -0.18 | -0.11 | -0.14 | 0.53 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.09 | -0.55% | 0.46% | 3.7% |
| 2 | -0.22 | 0.11 | -0.41% | 0.37% | 3.0% |
| 5 | -0.16 | 0.17 | -0.29% | 0.35% | 2.7% |
| 10 | -0.05 | 0.27 | -0.09% | 0.33% | 2.6% |
| 20 | 0.15 | 0.47 | 0.27% | 0.32% | 2.5% |
| 40 | 0.38 | 0.71 | 0.66% | 0.31% | 2.5% |
| 60 | 0.56 | 0.89 | 0.95% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.18 | -0.19 | -0.19 | -0.20 | -0.18 | -0.18 | -0.16 | -0.16 | -0.15 | -0.15 | -0.16 | -0.17 | -0.17 | -0.16 | -0.15 | -0.15 | -0.16 | -0.16 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.43 | 0.87 | 0.56 | -0.32 | -0.66 | 0.87 | 0.56 |
| 2023 | 0.06 | 0.92 | 0.56 | 0.69 | 0.23 | 0.92 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.89

- Top 1% of name-days: 82% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.13% against 1.50%).
- Against the market: long side 1.00% a year (Sharpe 0.86), short side 0.50% (Sharpe 0.49; positive = its names lagged the market); long share 67%. Raw: long 1.91%, short -0.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.27% | 1.40 | 0.31 |
| mid | 4% | 0.06% | 0.06 | 0.34 |
| high | 12% | 0.18% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.201% | 13.4% | 501 |
| PRVB@2018-07-24 |  | -0.125% | -8.3% | 81 |
| CDLX@2018-02-09 | CDLX | -0.118% | -7.9% | 293 |
| SFIX@2017-11-17 | SFIX | -0.116% | -7.7% | 188 |
| VTYX@2021-10-21 | VTYX | 0.108% | 7.2% | 48 |
| AMC@2013-12-18 | AMC | 0.106% | 7.1% | 417 |
| APP@2021-04-15 | APP | -0.103% | -6.8% | 199 |
| TMDX@2019-05-02 | TMDX | -0.101% | -6.8% | 501 |
| OPHT@2013-09-25 |  | -0.098% | -6.5% | 375 |
| CUTR@2004-03-31 | CUTR | 0.094% | 6.3% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00151 | 268.1% | 0.4040% | 13.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00108 | 259.7% | -0.2798% | -9.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00139 | 109.2% | 0.1519% | 5.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00065 | 198.9% | 0.1302% | 4.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00148 | 87.5% | -0.1297% | -4.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00128 | 92.9% | 0.1188% | 4.0% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00140 | 69.7% | -0.0975% | -3.3% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00117 | -80.6% | 0.0942% | 3.2% | yes |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00139 | 65.7% | 0.0910% | 3.0% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00135 | 66.3% | -0.0897% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 458% of the gross P&L (10% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.09% against 0.16%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.13% (Sharpe 0.12; positive = its names lagged the market); long share 17%. Raw: long 0.95%, short -0.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 450% | 0.72% | 0.82 | 0.31 |
| mid | -137% | -0.22% | -0.22 | 0.33 |
| high | -213% | -0.34% | -0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.160% | 100.6% | 501 |
| ELF@2016-09-22 | ELF | -0.112% | -70.2% | 501 |
| PRVB@2018-07-24 |  | -0.101% | -63.4% | 80 |
| VTYX@2021-10-21 | VTYX | 0.098% | 61.6% | 48 |
| TPTX@2019-04-17 |  | 0.097% | 60.7% | 168 |
| TRHC@2016-09-29 | TRHC | 0.093% | 58.5% | 83 |
| SFIX@2017-11-17 | SFIX | -0.092% | -57.8% | 188 |
| TMDX@2019-05-02 | TMDX | -0.088% | -55.4% | 501 |
| AMC@2013-12-18 | AMC | 0.087% | 54.7% | 417 |
| GSAH@2018-07-30 | VRT | -0.087% | -54.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00119 | 268.1% | 0.3183% | 100.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00088 | 259.7% | -0.2280% | -72.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00113 | 109.2% | 0.1230% | 38.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00058 | 198.9% | 0.1158% | 36.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00130 | 87.5% | -0.1141% | -36.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00094 | 118.4% | 0.1109% | 35.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00107 | 92.9% | 0.0993% | 31.4% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00111 | 82.8% | -0.0915% | -28.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00093 | 97.0% | -0.0903% | -28.5% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00106 | -80.6% | 0.0851% | 26.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.01 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **4,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
