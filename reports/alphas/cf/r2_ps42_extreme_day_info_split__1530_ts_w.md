# r2_ps42_extreme_day_info_split__1530_ts_w

__1530_ts with the fade weighted 1 - info/0.35 (continuous; 1 at info 0, 0 from 0.35).

Family PS, catalogue idea PS42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.25** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.31 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.30 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 23% / 31% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0098 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / 0.99% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 0.84 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.27 | 0.42 |
| residual Sharpe after momentum and reversal | 1.31 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 0.86 |
| rank IC x 100 | -0.09 | 0.01 |
| IC t-stat | -0.70 | 0.04 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.62 |
| Sharpe, gross, best-net half-life | 1.23 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.31 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.25 | **1.31** | 0.17 | -0.11 | 0.16 |
| unsmoothed (h0) | 0.27 | 0.25 | 0.16 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.22 | -0.04 | 0.05 | -0.05 | -0.12 | 0.45 | 0.28 | -0.00 | 0.13 | -0.18 | -0.10 | 0.04 | -0.03 | 0.08 | 0.31 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.27 | -14.27% | 16.89% | 134.0% |
| 2 | -0.53 | 0.68 | -2.86% | 6.31% | 50.1% |
| 5 | 0.07 | 1.06 | 0.24% | 3.29% | 26.1% |
| 10 | 0.44 | 1.25 | 1.12% | 1.85% | 14.6% |
| 20 | 0.59 | 1.23 | 1.27% | 1.14% | 9.0% |
| 40 | 0.35 | 0.87 | 0.69% | 0.79% | 6.2% |
| 60 | -0.01 | 0.47 | -0.03% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.27 | 0.03 | 0.21 | 0.04 | 0.04 | 0.23 | 0.14 | 0.08 | -0.03 | 0.02 | 0.01 | 0.15 | 0.05 | -0.14 | -0.03 | -0.08 | 0.09 | -0.07 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.24 | 1.45 | 0.62 | 0.32 | -1.56 | 1.06 | 0.41 |
| 2023 | -0.42 | 1.06 | 0.26 | 0.24 | -1.23 | 1.39 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.25

- Top 1% of name-days: 40% of the gross P&L (23% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 3.17% against 3.22%).
- Against the market: long side 2.06% a year (Sharpe 1.17), short side 1.16% (Sharpe 0.53; positive = its names lagged the market); long share 64%. Raw: long 2.99%, short 0.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.55% | 1.03 | 0.35 |
| mid | 25% | 0.80% | 0.54 | 0.33 |
| high | 27% | 0.87% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.424% | 13.2% | 333 |
| RETA@2016-05-26 |  | -0.400% | -12.4% | 439 |
| AEHR@2004-01-02 | AEHR | 0.313% | 9.7% | 496 |
| APLS@2017-11-09 | APLS | 0.295% | 9.2% | 501 |
| DMYI@2021-01-04 | IONQ | -0.213% | -6.6% | 324 |
| KOD@2018-10-04 | KOD | 0.212% | 6.6% | 40 |
| EVA@2015-04-29 | EVA | -0.211% | -6.6% | 125 |
| HMST@2012-02-10 | HMST | 0.209% | 6.5% | 461 |
| BLI@2004-01-02 | BIG | 0.195% | 6.0% | 461 |
| BBIO@2019-06-27 | BBIO | 0.188% | 5.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00402 | 198.9% | -0.7990% | -12.5% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00485 | -61.8% | 0.2998% | 4.7% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00550 | 44.6% | -0.2454% | -3.8% |  |
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.00605 | -36.9% | 0.2234% | 3.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00261 | -83.1% | 0.2172% | 3.4% | yes |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00168 | 124.8% | -0.2103% | -3.3% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00433 | -47.1% | 0.2039% | 3.2% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00321 | -62.6% | 0.2012% | 3.1% |  |
| 2023-07-18 | APLS@2017-11-09 | APLS | -0.00837 | -23.8% | 0.1988% | 3.1% |  |
| 2023-04-25 | HMST@2012-02-10 | HMST | -0.00551 | -35.2% | 0.1941% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 301% of the gross P&L (17% of the absolute contributions); top 10 names: 303%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 1.43% against 2.84%).
- Against the market: long side 9.81% a year (Sharpe 1.41), short side -6.98% (Sharpe -0.79; positive = its names lagged the market); long share 346%. Raw: long 11.78%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.52% | 0.23 | 0.33 |
| mid | -53% | -1.51% | -0.24 | 0.30 |
| high | 100% | 2.83% | 0.55 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MORF@2019-06-27 | MORF | 2.445% | 86.1% | 3 |
| FCBP@2004-01-02 | PACW | 1.584% | 55.8% | 40 |
| AVYA@2018-01-17 | AVYA | 1.256% | 44.3% | 13 |
| GOSS@2019-02-08 | GOSS | 1.106% | 39.0% | 27 |
| APLS@2017-11-09 | APLS | 1.084% | 38.2% | 18 |
| AEHR@2004-01-02 | AEHR | 1.074% | 37.8% | 13 |
| RXDX@2021-03-12 | RXDX | 0.952% | 33.5% | 2 |
| PTIE@2004-01-02 | SAVA | -0.892% | -31.4% | 10 |
| CVAC@2020-08-14 | CVAC | 0.850% | 29.9% | 17 |
| SNAP@2017-03-02 | SNAP | -0.846% | -29.8% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.10489 | -36.9% | 3.8718% | 68.6% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.06142 | -37.9% | 2.3283% | 41.3% |  |
| 2022-05-24 | AVYA@2018-01-17 | AVYA | -0.09253 | -21.7% | 2.0037% | 35.5% |  |
| 2023-07-18 | APLS@2017-11-09 | APLS | -0.08183 | -23.8% | 1.9437% | 34.5% |  |
| 2022-12-08 | RXDX@2021-03-12 | RXDX | 0.08469 | 22.3% | 1.8926% | 33.5% |  |
| 2022-03-25 | TLRY@2018-07-19 | TLRY | 0.07717 | 22.8% | 1.7603% | 31.2% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.03068 | -55.0% | 1.6875% | 29.9% |  |
| 2023-11-30 | BMEA@2021-04-16 | BMEA | 0.08436 | 18.2% | 1.5350% | 27.2% |  |
| 2023-04-11 | EBIX@2004-01-02 | EBIX | 0.06878 | 22.1% | 1.5167% | 26.9% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | -0.04234 | 35.6% | -1.5061% | -26.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.15 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **2,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
