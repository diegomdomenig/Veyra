# r2_pa5_two_level_resid

Minus the 5-session sum of the stock-specific PCA residual (e^pca less gamma x its statistical cluster's leave-one-out mean) over sd, plus 0.5 x the 5-session cluster (local factor) leg over sd; bars to t-1.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.08 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 162% / 13% / -48% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -1.57 |
| IC t-stat (Newey-West, 10 lags) | -2.26 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0046 / -2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 8.7% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.73% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.20 |
| residual Sharpe after momentum and reversal | 1.08 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.50 |
| rank IC x 100 | -0.46 | -0.45 |
| IC t-stat | -2.26 | -2.08 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.27 |
| Sharpe, gross, best-net half-life | 0.55 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **1.08** | -0.45 | 0.21 | 0.62 |
| unsmoothed (h0) | 0.20 | 0.15 | -0.06 | 0.33 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.37 | -0.10 | -0.09 | -0.03 | 0.32 | -0.69 | -0.31 | -0.03 | -0.34 | 0.23 | 0.21 | 0.02 | 0.15 | -0.09 | 0.71 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.83 | 0.20 | -7.26% | 7.38% | 58.6% |
| 2 | -1.78 | 0.32 | -3.72% | 4.14% | 32.9% |
| 5 | -1.28 | 0.15 | -2.89% | 2.97% | 23.6% |
| 10 | -0.81 | 0.19 | -2.02% | 2.24% | 17.8% |
| 20 | -0.37 | 0.33 | -1.01% | 1.66% | 13.2% |
| 40 | -0.01 | 0.48 | -0.03% | 1.26% | 10.0% |
| 60 | 0.13 | 0.55 | 0.41% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.25 | -0.27 | -0.25 | -0.31 | -0.14 | -0.17 | -0.13 | -0.14 | -0.00 | -0.03 | -0.00 | -0.01 | -0.11 | -0.28 | -0.33 | -0.30 | -0.34 | -0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.59 | 0.93 | 0.53 | 0.02 | -3.65 | 0.93 | 0.53 |
| 2023 | -0.32 | 0.09 | -0.36 | 0.42 | -4.09 | 0.09 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 162% of the gross P&L (13% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.99% against 1.76%).
- Against the market: long side 1.00% a year (Sharpe 0.56), short side 0.73% (Sharpe 0.45; positive = its names lagged the market); long share 58%. Raw: long 1.92%, short -0.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.09% | -0.08 | 0.33 |
| mid | 48% | 0.85% | 0.67 | 0.33 |
| high | 57% | 1.00% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.193% | -11.0% | 333 |
| HYFM@2020-12-10 | HYFM | -0.155% | -8.8% | 41 |
| EVA@2015-04-29 | EVA | -0.141% | -8.0% | 272 |
| RDFN@2017-07-28 | RDFN | -0.139% | -7.9% | 369 |
| UPST@2020-12-16 | UPST | 0.137% | 7.8% | 417 |
| ACCD@2020-07-02 | ACCD | 0.137% | 7.8% | 501 |
| RETA@2016-05-26 |  | -0.134% | -7.6% | 439 |
| OM@2020-09-15 | OM | -0.131% | -7.4% | 41 |
| VRM@2020-06-09 | VRM | -0.113% | -6.4% | 63 |
| ELF@2016-09-22 | ELF | -0.110% | -6.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-10 | UPST@2020-12-16 | UPST | -0.00397 | -56.4% | 0.2240% | 6.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00093 | 198.9% | -0.1849% | -5.3% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00298 | -49.9% | -0.1488% | -4.3% |  |
| 2022-08-12 | OLO@2021-03-17 | OLO | -0.00379 | -36.4% | 0.1379% | 3.9% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | 0.00321 | 40.2% | 0.1289% | 3.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00188 | -67.2% | -0.1264% | -3.6% |  |
| 2022-02-04 | U@2020-09-18 | U | 0.00706 | 17.4% | 0.1230% | 3.5% |  |
| 2023-06-16 | IRBT@2005-11-09 | IRBT | -0.00546 | 21.2% | -0.1158% | -3.3% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00143 | -80.6% | -0.1154% | -3.3% | yes |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00131 | 82.5% | -0.1081% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 556% of the gross P&L (10% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.26% against 0.37%).
- Against the market: long side 0.34% a year (Sharpe 0.31), short side 0.03% (Sharpe 0.03; positive = its names lagged the market); long share 93%. Raw: long 1.28%, short -0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -58% | -0.22% | -0.23 | 0.33 |
| mid | 157% | 0.58% | 0.64 | 0.33 |
| high | 1% | 0.00% | 0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.134% | 36.1% | 382 |
| FRC@2010-12-09 |  | -0.124% | -33.5% | 315 |
| BBIO@2019-06-27 | BBIO | 0.102% | 27.6% | 476 |
| RUBI@2014-04-02 | MGNI | 0.095% | 25.7% | 501 |
| HMST@2012-02-10 | HMST | -0.085% | -23.0% | 436 |
| ALEC@2019-02-07 | ALEC | -0.084% | -22.6% | 476 |
| UPST@2020-12-16 | UPST | 0.082% | 22.2% | 417 |
| ROKU@2017-09-28 | ROKU | 0.080% | 21.6% | 501 |
| RSVA@2021-01-05 | ENVX | 0.075% | 20.3% | 370 |
| SIVB@2004-01-02 |  | -0.074% | -20.1% | 300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00097 | 198.9% | 0.1934% | 26.3% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00130 | 81.7% | 0.1059% | 14.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00099 | 97.0% | 0.0957% | 13.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00102 | 82.5% | -0.0840% | -11.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00116 | 68.5% | 0.0793% | 10.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00094 | 82.8% | -0.0779% | -10.6% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00124 | -61.8% | -0.0766% | -10.4% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00114 | 65.6% | 0.0749% | 10.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00080 | 87.5% | -0.0699% | -9.5% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00115 | 57.7% | 0.0665% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.37 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
