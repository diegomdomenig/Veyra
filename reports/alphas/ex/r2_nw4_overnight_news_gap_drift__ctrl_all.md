# r2_nw4_overnight_news_gap_drift__ctrl_all

Control: the main's gap score on every name with |g| >= 1, news or not (held 3).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -718% / 15% / 236% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -3.38 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.21 |
| residual Sharpe after momentum and reversal | -0.09 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.07 |
| rank IC x 100 | -0.26 | -0.37 |
| IC t-stat | -3.38 | -3.50 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.70 |
| Sharpe, gross, best-net half-life | 0.05 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **-0.09** | 0.29 | -0.08 | 0.40 |
| unsmoothed (h0) | -0.01 | 0.15 | 0.04 | -0.16 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.08 | -0.03 | 0.02 | 0.05 | 0.57 | 0.10 | 0.20 | 0.20 | -0.24 | -0.27 | -0.23 | -0.20 | 0.15 | 0.40 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.21 | -0.01 | -11.03% | 10.75% | 85.3% |
| 2 | -3.07 | -0.13 | -6.20% | 5.69% | 45.2% |
| 5 | -2.11 | -0.11 | -3.84% | 3.39% | 26.9% |
| 10 | -1.51 | -0.12 | -2.68% | 2.21% | 17.6% |
| 20 | -1.03 | -0.09 | -1.88% | 1.47% | 11.7% |
| 40 | -0.64 | 0.01 | -1.28% | 1.05% | 8.3% |
| 60 | -0.49 | 0.05 | -1.03% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.20 | -0.17 | -0.03 | 0.14 | 0.13 | 0.12 | -0.03 | 0.02 | 0.03 | 0.10 | -0.03 | -0.05 | 0.08 | 0.17 | 0.04 | -0.03 | -0.07 | -0.08 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -1.21 | -1.94 | 1.35 | -4.15 | -1.21 | -1.94 |
| 2013 | 0.00 | 1.14 | 0.42 | 3.43 | -2.57 | 1.14 | 0.42 |
| 2014 | -0.34 | 0.52 | -0.14 | 1.69 | -3.40 | 0.52 | -0.14 |
| 2015 | -0.06 | 1.21 | 0.78 | 0.74 | -3.94 | 1.21 | 0.78 |
| 2016 | -0.34 | -2.35 | -2.90 | -1.22 | -5.44 | -2.35 | -2.90 |
| 2017 | -0.45 | 1.39 | 0.78 | -0.01 | -4.45 | 1.39 | 0.78 |
| 2018 | -0.19 | -1.17 | -1.82 | -1.14 | -5.88 | -1.17 | -1.82 |
| 2019 | -0.13 | -0.67 | -1.23 | -2.14 | -7.06 | -0.67 | -1.23 |
| 2020 | -0.96 | -0.44 | -0.87 | -1.68 | -4.53 | -0.44 | -0.87 |
| 2021 | -0.17 | 1.89 | 1.38 | 0.87 | -2.44 | 1.89 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -718% of the gross P&L (15% of the absolute contributions); top 10 names: 236%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.11%).
- Against the market: long side 0.23% a year (Sharpe 0.18), short side -0.10% (Sharpe -0.09; positive = its names lagged the market); long share 186%. Raw: long 8.09%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.03% | 0.03 | 0.34 |
| mid | 60% | 0.07% | 0.07 | 0.34 |
| high | 10% | 0.01% | 0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGRY@2015-10-01 | SGRY | 0.067% | 58.5% | 463 |
| IPOC@2020-06-12 | CLOV | 0.062% | 54.7% | 128 |
| PBYI@2012-10-19 | PBYI | -0.051% | -44.3% | 1924 |
| MRNA@2018-12-07 | MRNA | 0.049% | 43.3% | 525 |
| AVII@2004-01-02 | SRPT | -0.037% | -32.7% | 2326 |
| NLNK@2011-11-11 | NLNK | 0.037% | 32.7% | 1049 |
| TSLA@2010-06-29 | TSLA | 0.037% | 32.0% | 2517 |
| TDSC@2004-01-02 | DDD | 0.035% | 31.1% | 2434 |
| ESPR@2013-06-26 | ESPR | 0.035% | 30.4% | 1761 |
| DCPH@2017-09-28 | DCPH | 0.035% | 30.2% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.01170 | 85.8% | 1.0042% | 88.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00432 | 110.5% | -0.4774% | -41.9% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.01266 | 32.4% | 0.4107% | 36.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00135 | 295.4% | -0.3975% | -34.9% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.01286 | -23.6% | -0.3036% | -26.6% |  |
| 2019-08-06 | WKHS@2016-01-07 | WKHS | -0.01333 | -20.6% | 0.2739% | 24.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00128 | 193.5% | 0.2475% | 21.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2417% | -21.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2282% | 20.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00482 | 46.8% | 0.2258% | 19.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -1199% of the gross P&L (14% of the absolute contributions); top 10 names: -367%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against -0.03%).
- Against the market: long side -0.91% a year (Sharpe -0.48), short side 0.88% (Sharpe 0.48; positive = its names lagged the market); long share 2748%. Raw: long 6.96%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -553% | 0.18% | 0.12 | 0.33 |
| mid | -132% | 0.04% | 0.03 | 0.33 |
| high | 785% | -0.25% | -0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.086% | -267.1% | 556 |
| AMC@2013-12-18 | AMC | 0.086% | -266.6% | 455 |
| HRTX@2014-01-23 | HRTX | -0.086% | 265.9% | 495 |
| GME@2004-01-02 | GME | -0.080% | 246.2% | 551 |
| IMMU@2004-01-02 | IMMU | -0.079% | 243.1% | 256 |
| RETA@2016-05-26 | RETA | 0.072% | -221.6% | 201 |
| EDIT@2016-02-03 | EDIT | 0.070% | -217.2% | 410 |
| SPPI@2004-01-02 | SPPI | -0.061% | 187.4% | 383 |
| CONN@2004-01-02 | CONN | 0.054% | -168.5% | 410 |
| EXAS@2004-01-02 | EXAS | 0.054% | -168.3% | 772 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00751 | 95.2% | 0.7150% | -221.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00345 | 172.2% | -0.5946% | 184.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00549 | 74.1% | -0.4069% | 126.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00563 | 68.6% | 0.3863% | -119.7% |  |
| 2019-12-16 | WVE@2015-11-11 | WVE | 0.00697 | -55.3% | -0.3858% | 119.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00503 | 72.0% | 0.3622% | -112.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00567 | 61.6% | 0.3493% | -108.3% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00633 | -54.2% | 0.3430% | -106.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00390 | -87.3% | 0.3408% | -105.6% | yes |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.01018 | 33.2% | 0.3379% | -104.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.22 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **42,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
