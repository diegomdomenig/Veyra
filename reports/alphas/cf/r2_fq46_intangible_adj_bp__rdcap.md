# r2_fq46_intangible_adj_bp__rdcap

R&D capital yield: ind(R&D capital / market cap), 0 for firms without R&D.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 372% / 12% / -16% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -1.01 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 43% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.61% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.03 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | -0.03 |
| residual Sharpe after momentum and reversal | 0.16 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.10 |
| rank IC x 100 | -0.38 | -0.79 |
| IC t-stat | -1.64 | -2.34 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.06 |
| Sharpe, gross, best-net half-life | 0.08 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.16 |
| best-net half-life | 60 | 0 |
| style R² | 0.42 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **0.16** | -0.14 | -0.08 | 0.06 |
| unsmoothed (h0) | 0.05 | 0.13 | -0.18 | -0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.12 | 0.19 | 0.06 | 0.16 | 0.15 | -0.25 | 0.06 | -0.32 | -0.20 | -0.20 | -0.32 | -0.40 | -0.39 | -0.03 | 0.42 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.05 | -0.55% | 0.44% | 3.5% |
| 2 | -0.20 | -0.00 | -0.61% | 0.36% | 2.9% |
| 5 | -0.21 | -0.02 | -0.64% | 0.34% | 2.7% |
| 10 | -0.20 | -0.02 | -0.63% | 0.33% | 2.6% |
| 20 | -0.18 | 0.01 | -0.55% | 0.32% | 2.5% |
| 40 | -0.14 | 0.05 | -0.42% | 0.32% | 2.5% |
| 60 | -0.11 | 0.08 | -0.32% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.37 | -0.40 | -0.41 | -0.42 | -0.43 | -0.45 | -0.42 | -0.41 | -0.44 | -0.44 | -0.44 | -0.45 | -0.44 | -0.45 | -0.46 | -0.49 | -0.49 | -0.49 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.28 | -0.25 | -0.44 | -0.36 | -0.57 | -0.25 | -0.44 |
| 2023 | -0.48 | 0.46 | 0.27 | 0.52 | 0.29 | 0.46 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: 372% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.11% against 0.24%).
- Against the market: long side -0.61% a year (Sharpe -0.20), short side 0.90% (Sharpe 0.51; positive = its names lagged the market); long share -213%. Raw: long 0.25%, short -0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -224% | -0.54% | -0.27 | 0.35 |
| mid | -3% | -0.01% | -0.01 | 0.32 |
| high | 328% | 0.80% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.200% | -82.2% | 501 |
| RETA@2016-05-26 |  | 0.164% | 67.4% | 439 |
| PRVB@2018-07-24 |  | 0.113% | 46.6% | 81 |
| ELF@2016-09-22 | ELF | -0.112% | -46.2% | 501 |
| IMGN@2004-01-02 | IMGN | 0.111% | 45.5% | 210 |
| ENTA@2013-03-21 | ENTA | -0.110% | -45.2% | 501 |
| EGRX@2014-02-12 | EGRX | -0.110% | -45.2% | 501 |
| BLNK@2018-02-14 | BLNK | 0.106% | 43.4% | 419 |
| NVAX@2004-01-02 | NVAX | -0.104% | -42.7% | 501 |
| BBIO@2019-06-27 | BBIO | 0.102% | 42.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00142 | 268.1% | -0.3803% | -78.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00099 | 259.7% | 0.2563% | 53.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00100 | 198.9% | 0.1983% | 41.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00135 | 124.8% | -0.1682% | -34.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00109 | 135.8% | 0.1479% | 30.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00075 | 165.7% | -0.1246% | -25.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00119 | 93.9% | 0.1119% | 23.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00140 | -74.6% | 0.1043% | 21.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00124 | -83.1% | -0.1030% | -21.3% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00078 | 118.4% | 0.0921% | 19.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 1084% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.08% against 0.14%).
- Against the market: long side -0.70% a year (Sharpe -0.22), short side 0.84% (Sharpe 0.48; positive = its names lagged the market); long share -500%. Raw: long 0.23%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -548% | -0.79% | -0.40 | 0.35 |
| mid | -30% | -0.04% | -0.03 | 0.32 |
| high | 678% | 0.98% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.193% | -133.8% | 501 |
| RETA@2016-05-26 |  | 0.163% | 112.7% | 436 |
| PRVB@2018-07-24 |  | 0.115% | 79.9% | 80 |
| VICR@2004-01-02 | VICR | 0.111% | 77.0% | 501 |
| ELF@2016-09-22 | ELF | -0.108% | -75.3% | 501 |
| BLNK@2018-02-14 | BLNK | 0.105% | 72.7% | 419 |
| IMGN@2004-01-02 | IMGN | 0.104% | 71.9% | 210 |
| EGRX@2014-02-12 | EGRX | -0.103% | -71.3% | 501 |
| ENTA@2013-03-21 | ENTA | -0.102% | -70.9% | 501 |
| NVAX@2004-01-02 | NVAX | -0.100% | -69.4% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00137 | 268.1% | -0.3678% | -128.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00101 | 259.7% | 0.2635% | 91.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00101 | 198.9% | 0.2001% | 69.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00135 | 124.8% | -0.1680% | -58.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00104 | 135.8% | 0.1418% | 49.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00109 | 93.9% | 0.1028% | 35.9% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00118 | -83.1% | -0.0981% | -34.2% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00083 | 118.4% | 0.0979% | 34.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00059 | 165.7% | 0.0972% | 33.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00122 | 79.2% | 0.0965% | 33.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.99 | -0.35 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **3,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
