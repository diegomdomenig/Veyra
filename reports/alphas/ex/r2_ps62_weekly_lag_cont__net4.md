# r2_ps62_weekly_lag_cont__net4

Net of neighbours, M = 4: mean over the weekly lags 5m of z(5m) minus the mean of z(5m-2), z(5m-1), z(5m+1), z(5m+2).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.70 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.72 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 14% / 13% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.59 |
| Sharpe, net, traded one session later | -2.35 |
| Sharpe, net of the cost model ($100M) | -7.79 |
| annual return, net of 5 bps | -4.62% |
| daily turnover | 39.2% |
| cost-model cost a year | 17.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.65 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.40 | 0.27 |
| residual Sharpe after momentum and reversal | 0.70 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.66 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 1.66 | 0.86 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.91 |
| Sharpe, gross, best-net half-life | 0.28 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.29 | -1.98 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.68 | **0.70** | -0.06 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.40 | 0.44 | 0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.04 | -0.06 | 0.04 | 0.01 | -0.32 | -0.00 | -0.09 | -0.13 | 0.15 | 0.11 | 0.10 | 0.06 | -0.07 | 0.13 | -2.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.82 | 0.40 | -18.53% | 19.04% | 151.1% |
| 2 | -8.08 | 0.64 | -15.94% | 16.95% | 134.5% |
| 5 | -6.97 | 0.68 | -13.14% | 14.16% | 112.4% |
| 10 | -5.59 | 0.68 | -10.01% | 10.99% | 87.2% |
| 20 | -4.09 | 0.60 | -7.21% | 8.01% | 63.6% |
| 40 | -2.84 | 0.39 | -5.35% | 5.83% | 46.3% |
| 60 | -2.29 | 0.28 | -4.62% | 4.94% | 39.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.10 | 0.01 | 0.01 | -0.17 | 0.05 | 0.06 | 0.13 | 0.01 | -0.19 | -0.04 | 0.02 | 0.14 | 0.13 | -0.14 | -0.14 | -0.06 | 0.16 | 0.14 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 1.36 | -5.41 | 2.61 | -12.54 | 0.19 | -1.63 |
| 2013 | 0.06 | 0.85 | -9.82 | 0.01 | -20.39 | 0.19 | -4.00 |
| 2014 | -0.09 | -0.25 | -8.73 | -0.21 | -13.30 | -0.42 | -3.63 |
| 2015 | 0.19 | 1.59 | -4.86 | 0.57 | -9.27 | 1.35 | -1.72 |
| 2016 | 0.31 | 0.66 | -5.25 | 1.20 | -8.53 | 0.64 | -2.39 |
| 2017 | -0.20 | -0.83 | -9.60 | -0.04 | -13.28 | -0.93 | -4.20 |
| 2018 | -0.22 | 0.73 | -6.85 | -0.55 | -12.66 | 0.55 | -2.57 |
| 2019 | 0.03 | 0.75 | -5.66 | 0.26 | -12.08 | 0.38 | -1.64 |
| 2020 | 0.36 | 1.97 | -1.93 | 0.08 | -5.92 | 2.11 | -0.14 |
| 2021 | 0.40 | -0.87 | -6.54 | 0.57 | -7.56 | -1.42 | -3.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.68

- Top 1% of name-days: 35% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.22% against 1.22%).
- Against the market: long side 0.81% a year (Sharpe 0.73), short side 0.42% (Sharpe 0.40; positive = its names lagged the market); long share 66%. Raw: long 8.67%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.40% | 0.42 | 0.34 |
| mid | 30% | 0.37% | 0.36 | 0.34 |
| high | 38% | 0.46% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.089% | 7.3% | 610 |
| INHX@2004-06-04 |  | 0.061% | 5.0% | 40 |
| CLVS@2011-11-16 | CLVS | 0.055% | 4.5% | 1913 |
| ITCI@2014-01-31 | ITCI | 0.052% | 4.3% | 1595 |
| GME@2004-01-02 | GME | -0.051% | -4.1% | 2285 |
| AVII@2004-01-02 | SRPT | -0.043% | -3.5% | 2328 |
| ICPT@2012-10-11 | ICPT | -0.043% | -3.5% | 2014 |
| SM@2004-01-02 | SM | 0.041% | 3.4% | 2307 |
| IFRX@2017-11-08 | IFRX | -0.036% | -2.9% | 20 |
| FUV@2017-09-21 | FUV | 0.035% | 2.9% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00751 | 110.5% | 0.8296% | 6.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00387 | 199.7% | -0.7729% | -6.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00443 | 140.1% | 0.6204% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00139 | 295.4% | 0.4119% | 3.4% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00435 | -91.8% | -0.3995% | -3.3% | yes |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00684 | -48.6% | -0.3320% | -2.7% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.01197 | 27.4% | -0.3279% | -2.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00761 | -41.2% | -0.3134% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00139 | 193.5% | 0.2697% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00197 | 134.8% | -0.2657% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.75% against 0.76%).
- Against the market: long side 0.40% a year (Sharpe 0.40), short side 0.38% (Sharpe 0.37; positive = its names lagged the market); long share 51%. Raw: long 8.26%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.24% | 0.24 | 0.34 |
| mid | 48% | 0.37% | 0.37 | 0.34 |
| high | 21% | 0.16% | 0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.028% | 3.7% | 1595 |
| GES@2004-01-02 | GES | -0.028% | -3.7% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.026% | -3.4% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.025% | -3.4% | 695 |
| DPII@2004-01-02 | INFI | 0.025% | 3.3% | 962 |
| TGI@2004-01-02 | TGI | -0.025% | -3.3% | 2517 |
| SNCR@2006-06-15 | SNCR | 0.025% | 3.3% | 1614 |
| AEGR@2010-10-22 | AEGR | 0.024% | 3.2% | 817 |
| PBYI@2012-10-19 | PBYI | 0.024% | 3.1% | 1951 |
| CODX@2017-07-12 | CODX | -0.023% | -3.1% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2381% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2261% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2069% | 2.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00096 | 172.2% | 0.1654% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1640% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00096 | 170.8% | 0.1632% | 2.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00117 | 106.0% | -0.1236% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00072 | 151.2% | 0.1087% | 1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00115 | -92.8% | -0.1070% | -1.4% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00113 | 92.6% | 0.1042% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.20 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **72,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
