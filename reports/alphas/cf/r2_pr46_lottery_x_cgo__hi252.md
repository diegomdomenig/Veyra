# r2_pr46_lottery_x_cgo__hi252

Lot x xr(gain against the 252-session high) as the reference.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.96 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.98 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.76% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 1.58% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.62 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.06 | 0.40 |
| residual Sharpe after momentum and reversal | 0.96 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.66 |
| rank IC x 100 | 0.49 | 0.77 |
| IC t-stat | 2.66 | 3.67 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.67 |
| Sharpe, gross, best-net half-life | 0.92 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.92 | **0.96** | 0.29 | -0.02 | 0.32 |
| unsmoothed (h0) | 0.06 | -0.07 | 0.22 | -0.03 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.40 | -0.35 | -0.02 | -0.14 | -0.41 | 0.56 | 0.06 | 0.05 | 0.42 | 0.11 | 0.26 | 0.62 | 0.27 | -0.05 | 0.73 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.06 | -2.39% | 2.26% | 17.9% |
| 2 | -0.29 | 0.37 | -0.62% | 1.17% | 9.3% |
| 5 | 0.09 | 0.58 | 0.20% | 0.85% | 6.7% |
| 10 | 0.28 | 0.67 | 0.64% | 0.66% | 5.2% |
| 20 | 0.42 | 0.73 | 1.01% | 0.52% | 4.1% |
| 40 | 0.59 | 0.86 | 1.51% | 0.43% | 3.4% |
| 60 | 0.67 | 0.92 | 1.76% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.53 | 0.57 | 0.63 | 0.62 | 0.63 | 0.65 | 0.64 | 0.65 | 0.64 | 0.64 | 0.66 | 0.62 | 0.62 | 0.59 | 0.65 | 0.70 | 0.65 | 0.65 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.46 | 0.85 | 0.63 | 0.03 | -1.02 | 0.85 | 0.63 |
| 2023 | 0.53 | 1.04 | 0.75 | 0.09 | -1.39 | 1.04 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.92

- Top 1% of name-days: -113% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.54% against 2.40%).
- Against the market: long side 0.87% a year (Sharpe 0.78), short side 1.58% (Sharpe 0.89; positive = its names lagged the market); long share 35%. Raw: long 1.75%, short 0.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.93% | 0.58 | 0.32 |
| mid | 21% | 0.49% | 0.41 | 0.32 |
| high | 40% | 0.97% | 0.78 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.140% | 5.8% | 376 |
| SNTA@2007-02-06 | MDGL | -0.135% | -5.6% | 501 |
| ARQT@2020-01-31 | ARQT | 0.125% | 5.2% | 71 |
| SI@2019-11-07 | SI | 0.125% | 5.2% | 314 |
| ELF@2016-09-22 | ELF | 0.122% | 5.1% | 501 |
| TPIC@2016-07-22 | TPIC | 0.119% | 5.0% | 439 |
| CVNA@2017-04-28 | CVNA | -0.115% | -4.8% | 481 |
| CDLX@2018-02-09 | CDLX | 0.115% | 4.8% | 293 |
| XMTR@2021-06-30 | XMTR | -0.115% | -4.8% | 196 |
| AVYA@2018-01-17 | AVYA | 0.105% | 4.4% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00070 | 268.1% | -0.1864% | -3.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00152 | 118.4% | -0.1804% | -3.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00124 | 97.0% | 0.1207% | 2.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00095 | 124.8% | -0.1187% | -2.5% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00127 | -70.5% | 0.0893% | 1.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00112 | 79.2% | -0.0887% | -1.9% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00153 | -56.9% | 0.0870% | 1.8% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00147 | -57.7% | 0.0849% | 1.8% |  |
| 2023-05-10 | XMTR@2021-06-30 | XMTR | -0.00208 | 39.9% | -0.0829% | -1.7% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00149 | -54.8% | 0.0818% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -3034% of the gross P&L (11% of the absolute contributions); top 10 names: -444%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.52% against 0.12%).
- Against the market: long side 0.73% a year (Sharpe 0.68), short side -0.60% (Sharpe -0.44; positive = its names lagged the market); long share 580%. Raw: long 1.65%, short -1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.09% | 0.08 | 0.33 |
| mid | -444% | -0.53% | -0.54 | 0.32 |
| high | 466% | 0.56% | 0.54 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.223% | -187.1% | 501 |
| RETA@2016-05-26 |  | -0.139% | -116.9% | 436 |
| EBS@2006-11-15 | EBS | 0.132% | 111.0% | 419 |
| PRVB@2018-07-24 |  | -0.110% | -92.7% | 80 |
| RUBI@2014-04-02 | MGNI | -0.102% | -85.3% | 501 |
| ROKU@2017-09-28 | ROKU | 0.095% | 79.5% | 501 |
| SIVB@2004-01-02 |  | -0.091% | -76.6% | 299 |
| AI@2020-12-09 | AI | -0.091% | -76.4% | 341 |
| DISH@2004-01-02 | DISH | 0.087% | 72.7% | 461 |
| PTGX@2016-08-11 | PTGX | -0.086% | -72.3% | 301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00110 | 268.1% | -0.2953% | -124.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00126 | 198.9% | -0.2499% | -105.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00085 | 259.7% | -0.2218% | -93.6% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00125 | 92.9% | -0.1158% | -48.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00082 | 135.8% | 0.1112% | 47.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00084 | 124.8% | -0.1050% | -44.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00118 | 87.8% | -0.1040% | -43.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00090 | 109.2% | 0.0984% | 41.5% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00138 | 67.7% | 0.0938% | 39.6% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00116 | -80.6% | -0.0933% | -39.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.36 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **1,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
