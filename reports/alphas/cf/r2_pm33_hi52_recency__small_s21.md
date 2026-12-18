# r2_pm33_hi52_recency__small_s21

Recency as of t-22, less liquid half only.

Family PM, catalogue idea PM33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.85 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.42 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 13% / 54% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 1.75% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.67 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.59 | 0.59 |
| residual Sharpe after momentum and reversal | 0.85 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.54 |
| rank IC x 100 | 0.33 | 0.71 |
| IC t-stat | 1.52 | 2.24 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.95 |
| Sharpe, gross, best-net half-life | 0.68 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.54 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.68 | **0.85** | 0.50 | 0.05 | 0.67 |
| unsmoothed (h0) | 0.59 | 0.72 | 0.50 | 0.05 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | -0.02 | -0.01 | -0.06 | -0.20 | 0.77 | 0.06 | 0.05 | 0.23 | -0.04 | -0.01 | 0.18 | 0.04 | 0.11 | 0.65 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.59 | 0.60% | 0.95% | 7.5% |
| 2 | 0.34 | 0.64 | 1.04% | 0.65% | 5.1% |
| 5 | 0.38 | 0.64 | 1.14% | 0.55% | 4.3% |
| 10 | 0.41 | 0.65 | 1.25% | 0.48% | 3.8% |
| 20 | 0.46 | 0.68 | 1.43% | 0.43% | 3.4% |
| 40 | 0.40 | 0.61 | 1.27% | 0.39% | 3.1% |
| 60 | 0.32 | 0.52 | 1.02% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.35 | 0.35 | 0.35 | 0.41 | 0.39 | 0.40 | 0.40 | 0.39 | 0.35 | 0.37 | 0.35 | 0.37 | 0.38 | 0.39 | 0.44 | 0.42 | 0.45 | 0.42 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.55 | 1.29 | 1.08 | 1.09 | 0.74 | 1.29 | 1.08 |
| 2023 | 0.11 | -0.00 | -0.24 | 0.02 | -0.43 | -0.00 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.68

- Top 1% of name-days: 0% of the gross P&L (13% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.23% against 2.11%).
- Against the market: long side 0.39% a year (Sharpe 0.17), short side 1.75% (Sharpe 0.84; positive = its names lagged the market); long share 18%. Raw: long 1.28%, short 0.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.85% | 0.83 | 0.65 |
| mid | 10% | 0.21% | 0.14 | 0.35 |
| high | 3% | 0.06% | 0.75 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.275% | 13.0% | 80 |
| SNTA@2007-02-06 | MDGL | 0.243% | 11.5% | 501 |
| RXDX@2021-03-12 |  | 0.213% | 10.1% | 186 |
| EBIX@2004-01-02 | EBIX | -0.186% | -8.8% | 482 |
| CVAC@2020-08-14 | CVAC | 0.170% | 8.0% | 501 |
| XMTR@2021-06-30 | XMTR | -0.164% | -7.8% | 375 |
| CTRN@2005-05-18 | CTRN | 0.151% | 7.2% | 501 |
| TREE@2008-08-21 | TREE | 0.149% | 7.1% | 501 |
| AEHR@2004-01-02 | AEHR | 0.143% | 6.8% | 495 |
| HYFM@2020-12-10 | HYFM | 0.142% | 6.7% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00237 | 259.7% | 0.6155% | 14.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00303 | 165.7% | 0.5012% | 11.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00170 | 268.1% | 0.4568% | 10.9% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00282 | 66.3% | 0.1869% | 4.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00149 | 124.8% | 0.1855% | 4.4% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | 0.00315 | -54.4% | -0.1713% | -4.1% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00226 | -74.6% | -0.1689% | -4.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00084 | 198.9% | 0.1677% | 4.0% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00266 | 57.7% | 0.1533% | 3.7% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00248 | 60.7% | 0.1507% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.91% against 1.80%).
- Against the market: long side -0.05% a year (Sharpe -0.02), short side 1.88% (Sharpe 0.87; positive = its names lagged the market); long share -3%. Raw: long 0.82%, short 0.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 1.91% | 0.88 | 0.66 |
| mid | -6% | -0.11% | -0.07 | 0.34 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBIX@2004-01-02 | EBIX | -0.267% | -14.8% | 482 |
| XMTR@2021-06-30 | XMTR | -0.193% | -10.7% | 375 |
| RXDX@2021-03-12 | RXDX | 0.181% | 10.1% | 46 |
| EBS@2006-11-15 | EBS | 0.172% | 9.5% | 419 |
| TREE@2008-08-21 | TREE | 0.159% | 8.8% | 490 |
| GOSS@2019-02-08 | GOSS | -0.158% | -8.8% | 252 |
| SNTA@2007-02-06 | MDGL | 0.152% | 8.5% | 244 |
| PRVB@2018-07-24 | PRVB | 0.143% | 8.0% | 65 |
| CTRN@2005-05-18 | CTRN | 0.138% | 7.7% | 501 |
| PTAC@2020-01-13 | PRCH | -0.132% | -7.4% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00267 | 165.7% | 0.4425% | 12.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00129 | 259.7% | 0.3356% | 9.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00105 | 268.1% | 0.2814% | 7.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00118 | 198.9% | 0.2351% | 6.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00283 | 60.7% | 0.1718% | 4.8% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00257 | 66.3% | 0.1702% | 4.8% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00228 | -74.6% | -0.1697% | -4.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00122 | 124.8% | 0.1528% | 4.3% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00211 | -70.5% | 0.1489% | 4.2% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00214 | 69.3% | 0.1481% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | -0.01 | nan |

## Trials

Trials in this window, every evaluation counted: **1,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
