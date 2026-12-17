# r2_pr17_predicted_jump_premium__annual_q12_w14

Any event 364, 728 or 1,092 days back, window -14..+3.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.17 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 279% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -2.59 |
| annual return, net of 5 bps | -1.44% |
| daily turnover | 11.7% |
| cost-model cost a year | 3.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.26 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.35 | 0.25 |
| residual Sharpe after momentum and reversal | 0.40 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.07 |
| rank IC x 100 | 0.22 | 0.08 |
| IC t-stat | 0.96 | 0.35 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.42 |
| Sharpe, gross, best-net half-life | 0.21 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 | -0.65 |
| best-net half-life | 5 | 10 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.40 | **0.40** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.35 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.06 | -0.05 | 0.04 | 0.13 | 0.03 | -0.04 | -0.12 | -0.04 | 0.06 | 0.06 | 0.13 | 0.08 | -0.08 | 0.08 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 0.35 | -2.30% | 2.50% | 19.9% |
| 2 | -1.12 | 0.40 | -1.49% | 1.77% | 14.1% |
| 5 | -1.08 | 0.21 | -1.44% | 1.47% | 11.7% |
| 10 | -1.12 | -0.04 | -1.52% | 1.22% | 9.7% |
| 20 | -1.32 | -0.45 | -1.87% | 0.97% | 7.7% |
| 40 | -1.46 | -0.81 | -2.23% | 0.75% | 5.9% |
| 60 | -1.32 | -0.77 | -2.12% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.11 | 0.01 | -0.17 | -0.23 | -0.24 | -0.09 | -0.09 | -0.16 | -0.24 | -0.29 | -0.33 | -0.27 | -0.16 | -0.26 | -0.48 | -0.33 | -0.23 | -0.35 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.80 | 1.06 | -0.35 | 0.81 | -1.10 | 1.05 | -0.19 |
| 2023 | -0.37 | -0.39 | -2.04 | -0.21 | -2.49 | -0.73 | -2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.40

- Top 1% of name-days: 279% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.22% against 0.53%).
- Against the market: long side 0.58% a year (Sharpe 0.43), short side -0.05% (Sharpe -0.06; positive = its names lagged the market); long share 110%. Raw: long 1.41%, short -0.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -222% | -1.18% | -1.33 | 0.33 |
| mid | 88% | 0.47% | 0.53 | 0.32 |
| high | 234% | 1.25% | 1.64 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.142% | 26.6% | 439 |
| PLAB@2004-01-02 | PLAB | 0.140% | 26.2% | 501 |
| RUBI@2014-04-02 | MGNI | 0.133% | 25.0% | 501 |
| UNFI@2004-01-02 | UNFI | -0.117% | -21.9% | 501 |
| CUTR@2004-03-31 | CUTR | -0.095% | -17.8% | 461 |
| TALO@2018-05-10 | TALO | -0.093% | -17.5% | 501 |
| ACMR@2017-11-03 | ACMR | 0.092% | 17.2% | 501 |
| SGH@2017-05-24 | SGH | -0.090% | -17.0% | 501 |
| TGTX@2013-05-30 | TGTX | 0.086% | 16.0% | 416 |
| NEO@2012-12-10 | NEO | -0.082% | -15.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00096 | 198.9% | 0.1916% | 18.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00149 | 124.8% | 0.1859% | 17.5% |  |
| 2023-09-26 | ICPT@2004-01-02 | ICPT | 0.00161 | 79.2% | 0.1278% | 12.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00147 | 82.8% | 0.1215% | 11.5% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00163 | -63.8% | -0.1039% | -9.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00039 | 259.7% | -0.1001% | -9.4% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | 0.00236 | 42.3% | 0.0999% | 9.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00144 | 68.5% | 0.0987% | 9.3% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00188 | 51.4% | 0.0966% | 9.1% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00163 | 57.7% | 0.0939% | 8.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 425% of the gross P&L (12% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.25% against 0.46%).
- Against the market: long side 0.56% a year (Sharpe 0.40), short side -0.10% (Sharpe -0.10; positive = its names lagged the market); long share 121%. Raw: long 1.38%, short -0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -242% | -1.11% | -1.22 | 0.33 |
| mid | 87% | 0.40% | 0.47 | 0.32 |
| high | 255% | 1.17% | 1.53 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAB@2004-01-02 | PLAB | 0.133% | 29.2% | 501 |
| CUTR@2004-03-31 | CUTR | -0.120% | -26.3% | 461 |
| TALO@2018-05-10 | TALO | -0.115% | -25.2% | 501 |
| RUBI@2014-04-02 | MGNI | 0.112% | 24.5% | 501 |
| ACMR@2017-11-03 | ACMR | 0.110% | 24.0% | 501 |
| UNFI@2004-01-02 | UNFI | -0.104% | -22.9% | 501 |
| ETRN@2018-11-13 | ETRN | 0.102% | 22.3% | 501 |
| MAXR@2017-10-10 |  | 0.101% | 22.0% | 355 |
| NEO@2012-12-10 | NEO | -0.099% | -21.7% | 501 |
| RETA@2016-05-26 |  | 0.093% | 20.4% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00193 | 124.8% | 0.2403% | 26.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00089 | 198.9% | 0.1774% | 19.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00055 | 268.1% | -0.1481% | -16.3% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00225 | -63.8% | -0.1435% | -15.8% |  |
| 2023-09-26 | ICPT@2004-01-02 | ICPT | 0.00148 | 79.2% | 0.1170% | 12.9% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | 0.00251 | 44.9% | 0.1128% | 12.4% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | 0.00206 | 51.4% | 0.1058% | 11.6% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00173 | 57.7% | 0.0995% | 11.0% |  |
| 2023-05-30 | ETRN@2018-11-13 | ETRN | 0.00284 | 34.8% | 0.0988% | 10.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00118 | 82.8% | 0.0980% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.39 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
