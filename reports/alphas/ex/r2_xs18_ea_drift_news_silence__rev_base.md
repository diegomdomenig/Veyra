# r2_xs18_ea_drift_news_silence__rev_base

revenue_sue only, no multiplier; decayed over 40 sessions from a+2.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 14% / 19% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.14 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 4.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 1.50% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.17% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.28 |
| residual Sharpe after momentum and reversal | 0.44 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.51 |
| rank IC x 100 | 0.44 | 0.47 |
| IC t-stat | 5.14 | 4.77 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.89 |
| Sharpe, gross, best-net half-life | 0.62 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.44** | 0.53 | 0.06 | 0.54 |
| unsmoothed (h0) | 0.32 | 0.01 | 0.50 | 0.06 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.23 | 0.05 | -0.06 | 0.11 | 0.66 | -0.09 | 0.53 | 0.07 | -0.45 | -0.42 | -0.31 | -0.33 | 0.57 | 0.75 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.32 | -1.39% | 2.22% | 17.6% |
| 2 | -0.05 | 0.46 | -0.17% | 1.43% | 11.3% |
| 5 | 0.17 | 0.54 | 0.56% | 0.98% | 7.8% |
| 10 | 0.31 | 0.59 | 1.01% | 0.65% | 5.2% |
| 20 | 0.39 | 0.61 | 1.29% | 0.45% | 3.6% |
| 40 | 0.44 | 0.62 | 1.45% | 0.35% | 2.8% |
| 60 | 0.45 | 0.62 | 1.50% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.42 | 0.43 | 0.47 | 0.47 | 0.48 | 0.48 | 0.46 | 0.46 | 0.46 | 0.45 | 0.44 | 0.43 | 0.40 | 0.39 | 0.39 | 0.42 | 0.40 | 0.42 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.62 | 0.34 | 0.19 | -1.10 | 0.62 | 0.34 |
| 2013 | -0.04 | -1.00 | -1.37 | -1.99 | -3.38 | -1.00 | -1.37 |
| 2014 | 0.46 | 1.39 | 1.08 | 1.09 | -0.32 | 1.39 | 1.08 |
| 2015 | 0.69 | 1.60 | 1.39 | 0.76 | -0.09 | 1.60 | 1.39 |
| 2016 | 0.07 | -1.49 | -1.67 | -2.06 | -2.81 | -1.49 | -1.67 |
| 2017 | 0.78 | 2.50 | 2.29 | 3.05 | 2.06 | 2.50 | 2.29 |
| 2018 | 0.57 | 2.14 | 1.92 | 1.73 | 0.65 | 2.14 | 1.92 |
| 2019 | 0.54 | -0.01 | -0.20 | 0.34 | -0.50 | -0.01 | -0.20 |
| 2020 | 0.43 | 1.04 | 0.93 | 0.78 | 0.38 | 1.04 | 0.93 |
| 2021 | 0.74 | 0.06 | -0.08 | -0.34 | -0.89 | 0.06 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: -38% of the gross P&L (14% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.31% against 2.07%).
- Against the market: long side 2.17% a year (Sharpe 0.84), short side -0.11% (Sharpe -0.08; positive = its names lagged the market); long share 105%. Raw: long 10.03%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.19% | 0.17 | 0.29 |
| mid | 71% | 1.46% | 0.94 | 0.34 |
| high | 20% | 0.42% | 0.24 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.169% | -8.2% | 2257 |
| FTNT@2009-11-18 | FTNT | 0.078% | 3.8% | 2372 |
| HUBS@2014-10-09 | HUBS | 0.073% | 3.5% | 1547 |
| PANW@2012-07-20 | PANW | 0.072% | 3.5% | 2036 |
| EPAM@2012-02-08 | EPAM | 0.063% | 3.0% | 2048 |
| VEEV@2013-10-16 | VEEV | 0.058% | 2.8% | 1784 |
| DXCM@2005-04-14 | DXCM | 0.057% | 2.8% | 2430 |
| Z@2011-07-20 | Z | 0.056% | 2.7% | 2363 |
| CRM@2004-06-23 | CRM | 0.056% | 2.7% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.055% | 2.7% | 1297 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00377 | 134.8% | -0.5086% | -2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00377 | 92.7% | -0.3492% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00329 | 103.9% | -0.3416% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00387 | 68.6% | -0.2654% | -1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00380 | 67.9% | -0.2579% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00265 | 95.2% | -0.2523% | -1.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00383 | -60.0% | 0.2297% | 1.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00349 | 57.4% | -0.2004% | -1.0% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00375 | 51.1% | -0.1913% | -0.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00204 | 85.3% | 0.1743% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -56% of the gross P&L (18% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.33% against 1.07%).
- Against the market: long side 1.39% a year (Sharpe 0.51), short side -0.33% (Sharpe -0.17; positive = its names lagged the market); long share 132%. Raw: long 9.26%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.45% | 0.38 | 0.29 |
| mid | 75% | 0.80% | 0.50 | 0.33 |
| high | -17% | -0.18% | -0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.323% | -30.1% | 1294 |
| LULU@2007-07-30 | LULU | 0.096% | 8.9% | 1594 |
| BBBY@2004-01-02 | BBBY | -0.084% | -7.8% | 1408 |
| FDS@2004-01-02 | FDS | 0.079% | 7.3% | 1235 |
| PRGS@2004-01-02 | PRGS | -0.077% | -7.1% | 1600 |
| ORCL@2004-01-02 | ORCL | -0.075% | -7.0% | 1608 |
| DOMO@2018-06-29 | DOMO | 0.069% | 6.4% | 377 |
| COUP@2016-10-06 | COUP | 0.069% | 6.4% | 655 |
| TWST@2018-10-31 | TWST | 0.067% | 6.3% | 264 |
| OKTA@2017-04-07 | OKTA | 0.065% | 6.1% | 578 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00752 | 134.8% | -1.0146% | -9.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00877 | 92.7% | -0.8127% | -7.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01265 | 51.1% | -0.6460% | -6.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01122 | 57.4% | -0.6437% | -6.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00705 | 67.9% | -0.4786% | -4.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.03116 | 14.1% | -0.4381% | -4.1% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.01449 | 28.3% | 0.4097% | 3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00405 | 98.0% | 0.3969% | 3.7% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00788 | -44.3% | 0.3490% | 3.3% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00813 | 42.6% | 0.3464% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.48 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **27,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
