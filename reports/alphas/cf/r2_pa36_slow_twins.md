# r2_pa36_slow_twins

Minus the mean over the stock's 5 slow twins (other cik, weekly residual correlation >= 0.5, largest weekly minus daily correlation over 504 sessions, re-formed every 21) of the 5-session gap e_i - beta e_j over its 63-session sd x sqrt 5, beta from 5-session sums; bars to t-1.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.50 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 14% / -48% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 0.64% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.78 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.78 |
| residual Sharpe after momentum and reversal | 1.50 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.76 |
| rank IC x 100 | -0.30 | -0.10 |
| IC t-stat | -0.95 | -0.30 |
| P&L t-stat, gross, unsmoothed | 0.13 | 1.17 |
| Sharpe, gross, best-net half-life | 0.68 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **1.50** | -0.53 | 0.23 | 0.71 |
| unsmoothed (h0) | 0.10 | -0.16 | -0.01 | 0.64 | 0.85 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.46 | 0.40 | -0.08 | 0.00 | -0.00 | 0.40 | -0.73 | -0.26 | 0.05 | -0.42 | 0.09 | 0.07 | -0.08 | 0.05 | -0.07 | 0.72 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.72 | 0.10 | -7.71% | 7.75% | 61.5% |
| 2 | -1.34 | 0.11 | -4.18% | 4.28% | 34.0% |
| 5 | -0.84 | 0.19 | -2.73% | 3.10% | 24.6% |
| 10 | -0.51 | 0.31 | -1.66% | 2.41% | 19.1% |
| 20 | -0.11 | 0.49 | -0.37% | 1.78% | 14.1% |
| 40 | 0.09 | 0.52 | 0.29% | 1.26% | 10.0% |
| 60 | 0.31 | 0.68 | 1.09% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.15 | -0.42 | -0.25 | -0.16 | -0.10 | -0.25 | -0.10 | -0.08 | -0.00 | -0.04 | 0.15 | 0.17 | 0.04 | -0.05 | -0.09 | -0.07 | -0.14 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.56 | 0.54 | 0.22 | -0.39 | -2.83 | 0.54 | 0.22 |
| 2023 | -0.04 | 0.90 | 0.45 | 0.80 | -2.65 | 0.90 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: 88% of the gross P&L (14% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.49% against 2.38%).
- Against the market: long side 1.75% a year (Sharpe 0.96), short side 0.64% (Sharpe 0.33; positive = its names lagged the market); long share 73%. Raw: long 2.67%, short -0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.59% | 0.47 | 0.33 |
| mid | 36% | 0.87% | 0.59 | 0.32 |
| high | 39% | 0.92% | 0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.279% | -11.7% | 333 |
| QURE@2014-02-05 | QURE | -0.184% | -7.7% | 387 |
| FOUR@2020-06-05 | FOUR | -0.183% | -7.7% | 198 |
| APAT@2004-01-02 | CLFD | -0.163% | -6.9% | 225 |
| KRTX@2019-06-28 | KRTX | -0.160% | -6.7% | 393 |
| INMD@2019-08-08 | INMD | -0.159% | -6.7% | 435 |
| KOD@2018-10-04 | KOD | -0.156% | -6.6% | 40 |
| CYH@2004-01-02 | CYH | -0.142% | -6.0% | 101 |
| MCRB@2015-06-26 | MCRB | 0.141% | 5.9% | 83 |
| RDWR@2004-01-02 | RDWR | 0.138% | 5.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00164 | 135.8% | 0.2225% | 4.7% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00235 | -80.4% | -0.1892% | -4.0% | yes |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00221 | -83.1% | 0.1835% | 3.9% | yes |
| 2023-08-10 | APP@2021-04-15 | APP | -0.00681 | 26.5% | -0.1803% | -3.8% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | 0.00423 | -40.2% | -0.1703% | -3.6% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00226 | 71.8% | -0.1621% | -3.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00228 | 69.3% | -0.1577% | -3.3% |  |
| 2022-11-10 | PTC@2004-01-02 | PAR | 0.00644 | 24.0% | 0.1546% | 3.3% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00244 | -61.5% | -0.1499% | -3.2% |  |
| 2023-11-10 | TMCI@2021-04-23 | TMCI | -0.00353 | -37.9% | 0.1339% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 227% of the gross P&L (10% of the absolute contributions); top 10 names: -215%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.21% against 0.29%).
- Against the market: long side 0.93% a year (Sharpe 0.54), short side -0.65% (Sharpe -0.34; positive = its names lagged the market); long share 336%. Raw: long 1.87%, short -1.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -398% | -1.13% | -1.13 | 0.27 |
| mid | 218% | 0.62% | 0.52 | 0.31 |
| high | 280% | 0.80% | 0.51 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.139% | -48.6% | 477 |
| FVRR@2019-06-13 | FVRR | 0.125% | 43.8% | 501 |
| APPY@2007-08-28 | RIOT | -0.110% | -38.5% | 410 |
| TWST@2018-10-31 | TWST | -0.108% | -37.9% | 501 |
| FCNCA@2004-01-02 | FCNCA | -0.106% | -37.3% | 459 |
| BBIO@2019-06-27 | BBIO | 0.095% | 33.5% | 297 |
| PACB@2010-10-27 | PACB | -0.094% | -32.9% | 455 |
| EGO@2004-01-02 | EGO | -0.093% | -32.6% | 501 |
| SD@2016-10-04 | SD | -0.091% | -32.1% | 393 |
| GH@2018-10-04 | GH | -0.091% | -32.0% | 440 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00248 | 53.7% | -0.1333% | -23.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00124 | 92.9% | 0.1155% | 20.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00154 | 68.5% | 0.1051% | 18.6% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00099 | 93.9% | -0.0928% | -16.4% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00127 | 69.3% | 0.0879% | 15.5% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00142 | 60.7% | 0.0860% | 15.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00105 | 81.7% | 0.0855% | 15.1% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00142 | -57.7% | -0.0819% | -14.4% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00141 | 52.2% | 0.0734% | 13.0% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00146 | 49.9% | 0.0726% | 12.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.76 | -0.29 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **5,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
