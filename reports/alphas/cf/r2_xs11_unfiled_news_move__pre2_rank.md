# r2_xs11_unfiled_news_move__pre2_rank

As __pre2 with the rank transform.

Family XS, catalogue idea XS11; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.05 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.21 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 554% / 40% / -25% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -2.03% |
| daily turnover | 16.6% |
| cost-model cost a year | 9.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / -1.41% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.66 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.20 | 0.66 |
| residual Sharpe after momentum and reversal | 0.05 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.75 |
| rank IC x 100 | 0.02 | 0.23 |
| IC t-stat | 0.23 | 2.04 |
| P&L t-stat, gross, unsmoothed | -0.26 | 0.88 |
| Sharpe, gross, best-net half-life | 0.04 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | 0.19 |
| best-net half-life | 5 | 0 |
| style R² | 0.05 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.04 | **0.05** | -0.15 | 0.17 | 0.02 |
| unsmoothed (h0) | -0.20 | -0.22 | 0.01 | 0.22 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.13 | 0.06 | 0.03 | -0.06 | 0.06 | -0.08 | -0.10 | 0.10 | -0.08 | -0.00 | 0.07 | 0.04 | 0.03 | 0.02 | 0.05 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.20 | -8.43% | 6.13% | 48.7% |
| 2 | -0.47 | -0.11 | -4.47% | 3.23% | 25.6% |
| 5 | -0.26 | 0.04 | -2.03% | 2.09% | 16.6% |
| 10 | -0.57 | -0.31 | -3.46% | 1.32% | 10.5% |
| 20 | -0.84 | -0.61 | -4.11% | 0.89% | 7.0% |
| 40 | -0.94 | -0.71 | -3.75% | 0.66% | 5.2% |
| 60 | -0.89 | -0.66 | -3.27% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.16 | 0.18 | 0.16 | 0.05 | -0.05 | -0.01 | 0.03 | -0.06 | -0.06 | -0.18 | -0.09 | 0.01 | 0.04 | -0.01 | 0.09 | -0.10 | -0.11 | -0.06 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.07 | 0.13 | -0.16 | -0.41 | -0.99 | 0.13 | -0.16 |
| 2023 | -0.02 | -0.06 | -0.37 | 0.08 | -0.62 | -0.06 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.04

- Top 1% of name-days: 554% of the gross P&L (40% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 1.54% against 0.31%).
- Against the market: long side 1.90% a year (Sharpe 0.30), short side -1.41% (Sharpe -0.24; positive = its names lagged the market); long share 387%. Raw: long 2.33%, short -2.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 310% | 0.97% | 0.24 | 0.19 |
| mid | 1135% | 3.54% | 0.78 | 0.28 |
| high | -1345% | -4.19% | -0.73 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SBNY@2004-03-23 |  | -2.190% | -702.3% | 294 |
| PTIE@2004-01-02 | SAVA | 2.063% | 661.7% | 393 |
| LYFT@2019-03-29 | LYFT | 1.154% | 370.0% | 282 |
| MRTX@2013-07-15 | MRTX | 1.121% | 359.6% | 345 |
| ALNY@2004-05-28 | ALNY | -1.082% | -347.0% | 414 |
| ALLO@2018-10-11 | ALLO | -1.047% | -335.7% | 303 |
| ASAN@2020-09-30 | ASAN | -1.039% | -333.4% | 282 |
| GME@2004-01-02 | GME | 0.991% | 318.0% | 76 |
| Z@2011-07-20 | Z | -0.991% | -317.7% | 187 |
| QTWO@2014-03-20 | QTWO | 0.941% | 301.8% | 246 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-15 | AVII@2004-01-02 | SRPT | 0.07602 | 30.8% | 2.3394% | 377.4% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.04222 | -55.0% | -2.3220% | -374.6% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.04429 | 49.3% | -2.1851% | -352.5% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.06735 | 26.7% | -1.7964% | -289.8% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | 0.05736 | 27.3% | 1.5637% | 252.3% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.02092 | 65.7% | -1.3753% | -221.9% |  |
| 2022-06-13 | MSTR@2004-01-02 | MSTR | 0.04504 | -25.2% | -1.1341% | -183.0% |  |
| 2023-03-10 | SBNY@2004-03-23 | SBNY | 0.04919 | -22.9% | -1.1251% | -181.5% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.03369 | -30.7% | 1.0330% | 166.7% |  |
| 2023-03-03 | AI@2020-12-09 | AI | 0.03053 | 33.6% | 1.0271% | 165.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 165% of the gross P&L (13% of the absolute contributions); top 10 names: -93%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -1.06% against -2.09%).
- Against the market: long side 1.54% a year (Sharpe 0.18), short side -3.67% (Sharpe -0.44; positive = its names lagged the market); long share -72%. Raw: long 1.90%, short -3.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | -1.76% | -0.29 | 0.16 |
| mid | -182% | 3.80% | 0.57 | 0.23 |
| high | 198% | -4.14% | -0.58 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTIE@2004-01-02 | SAVA | 4.384% | -209.5% | 43 |
| ALLO@2018-10-11 | ALLO | -2.447% | 116.9% | 26 |
| VNDA@2006-04-12 | VNDA | -2.313% | 110.5% | 10 |
| GME@2004-01-02 | GME | 1.986% | -94.9% | 10 |
| SSYS@2004-01-02 | SSYS | 1.977% | -94.5% | 107 |
| ALNY@2004-05-28 | ALNY | -1.697% | 81.1% | 33 |
| LNTH@2015-06-25 | LNTH | -1.657% | 79.2% | 10 |
| LYFT@2019-03-29 | LYFT | 1.648% | -78.8% | 25 |
| HUGO@2004-01-02 | TRQ | 1.568% | -74.9% | 10 |
| MANU@2012-08-10 | MANU | -1.498% | 71.6% | 73 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-13 | VNDA@2006-04-12 | VNDA | 0.14086 | -31.1% | -4.3864% | 105.4% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.07657 | 49.3% | -3.7774% | 90.8% |  |
| 2022-06-17 | ALLO@2018-10-11 | ALLO | -0.22267 | 16.3% | -3.6402% | 87.5% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | 0.10641 | 27.3% | 2.9011% | -69.7% |  |
| 2022-08-24 | HUGO@2004-01-02 | TRQ | 0.10557 | 23.8% | 2.5079% | -60.3% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.09031 | 26.7% | -2.4086% | 57.9% |  |
| 2022-06-06 | QTWO@2014-03-20 | QTWO | -0.13778 | -16.3% | 2.2492% | -54.1% |  |
| 2022-09-19 | FHC@2007-07-09 | VERU | 0.11229 | -18.1% | -2.0366% | 49.0% |  |
| 2023-02-15 | KCAC@2020-08-17 | QS | -0.05053 | 32.3% | -1.6317% | 39.2% |  |
| 2023-10-25 | PTIE@2004-01-02 | SAVA | 0.06128 | 25.8% | 1.5808% | -38.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.07 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **3,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
