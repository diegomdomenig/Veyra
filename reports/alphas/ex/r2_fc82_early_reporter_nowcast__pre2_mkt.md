# r2_fc82_early_reporter_nowcast__pre2_mkt

__pre2 (exit two sessions before E_R, FC82 e); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 33% / -11% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0130 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 17.9% |
| cost-model cost a year | 11.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.64% / -0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 59% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.50.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.49 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.49 |
| residual Sharpe after momentum and reversal | 0.64 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.46 |
| rank IC x 100 | 0.24 | 0.35 |
| IC t-stat | 3.10 | 3.93 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.62 |
| Sharpe, gross, best-net half-life | 0.66 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.07 |
| best-net half-life | 2 | 60 |
| style R² | 0.17 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.64** | 0.22 | -0.11 | 0.08 |
| unsmoothed (h0) | 0.60 | 0.51 | 0.21 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.04 | 0.12 | 0.11 | -0.11 | 0.10 | 0.23 | 0.18 | 0.22 | 0.02 | -0.17 | -0.17 | -0.22 | -0.12 | 0.19 | 0.17 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.60 | -0.98% | 3.59% | 28.5% |
| 2 | 0.19 | 0.66 | 0.94% | 2.25% | 17.9% |
| 5 | 0.11 | 0.57 | 0.44% | 1.75% | 13.9% |
| 10 | 0.06 | 0.52 | 0.24% | 1.47% | 11.7% |
| 20 | 0.15 | 0.38 | 0.54% | 0.55% | 4.4% |
| 40 | 0.18 | 0.37 | 0.61% | 0.41% | 3.3% |
| 60 | 0.17 | 0.35 | 0.58% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.26 | 0.24 | 0.17 | 0.18 | 0.14 | 0.19 | 0.20 | 0.21 | 0.12 | 0.18 | 0.13 | 0.12 | 0.16 | 0.14 | 0.16 | 0.13 | 0.21 | 0.16 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.66 | -0.02 | 0.44 | -0.57 | 0.66 | -0.02 |
| 2013 | 0.14 | -0.08 | -0.86 | 0.90 | -0.38 | -0.08 | -0.86 |
| 2014 | 0.15 | 1.23 | 0.53 | -0.46 | -1.65 | 1.23 | 0.53 |
| 2015 | 0.21 | 0.73 | 0.21 | 0.68 | -0.24 | 0.73 | 0.21 |
| 2016 | 0.03 | 0.36 | -0.20 | 0.91 | -0.02 | 0.36 | -0.20 |
| 2017 | 0.46 | 0.94 | 0.40 | 0.36 | -0.52 | 0.94 | 0.40 |
| 2018 | 0.35 | 1.52 | 0.93 | 1.31 | 0.30 | 1.52 | 0.93 |
| 2019 | 0.66 | 0.90 | 0.41 | 2.20 | 1.32 | 0.90 | 0.41 |
| 2020 | 0.41 | 0.73 | 0.47 | 0.57 | 0.08 | 0.73 | 0.47 |
| 2021 | -0.03 | 0.11 | -0.30 | -0.19 | -0.81 | 0.11 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: 60% of the gross P&L (33% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 3.73% against 3.36%).
- Against the market: long side 3.64% a year (Sharpe 0.93), short side -0.30% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 7.17%, short -3.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.92% | 0.35 | 0.20 |
| mid | 14% | 0.49% | 0.17 | 0.21 |
| high | 58% | 1.95% | 0.77 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.353% | -10.5% | 249 |
| MW@2004-01-02 | TLRD | -0.278% | -8.3% | 463 |
| ANF@2004-01-02 | ANF | -0.199% | -5.9% | 504 |
| GEF@2004-01-02 | GEF | -0.185% | -5.5% | 1358 |
| LULU@2007-07-30 | LULU | 0.172% | 5.1% | 1349 |
| RAD@2004-01-02 | RAD | 0.169% | 5.0% | 215 |
| CMTL@2004-01-02 | CMTL | 0.151% | 4.5% | 1223 |
| HIBB@2004-01-02 | HIBB | -0.146% | -4.4% | 1165 |
| BLOX@2012-04-20 |  | 0.144% | 4.3% | 451 |
| STZ@2004-01-02 | STZ | 0.144% | 4.3% | 238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.04251 | 124.5% | -5.2924% | -15.8% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.04318 | -38.1% | 1.6441% | 4.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.02847 | -57.2% | -1.6277% | -4.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.02087 | 76.6% | 1.5984% | 4.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02523 | 62.1% | 1.5671% | 4.7% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.01593 | 69.1% | -1.1011% | -3.3% |  |
| 2013-07-18 | SVU@2004-01-02 | SVU | -0.06477 | 16.8% | -1.0907% | -3.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.01189 | 85.2% | 1.0123% | 3.0% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.02346 | -40.8% | -0.9571% | -2.9% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.03361 | 28.2% | 0.9495% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 18% of the gross P&L (19% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 2.65% against 2.76%).
- Against the market: long side 2.09% a year (Sharpe 0.57), short side 0.66% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 6.47%, short -3.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.97% | 0.41 | 0.18 |
| mid | 27% | 0.74% | 0.27 | 0.19 |
| high | 38% | 1.05% | 0.40 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.430% | 15.6% | 856 |
| PLAY@2014-10-10 | PLAY | -0.355% | -12.8% | 532 |
| RAD@2004-01-02 | RAD | 0.328% | 11.9% | 133 |
| ANF@2004-01-02 | ANF | -0.301% | -10.9% | 199 |
| HQY@2014-07-31 | HQY | 0.239% | 8.7% | 494 |
| GIII@2004-01-02 | GIII | 0.215% | 7.8% | 936 |
| ZUO@2018-04-12 | ZUO | -0.213% | -7.7% | 183 |
| HOME@2016-08-04 | HOME | -0.212% | -7.7% | 189 |
| MIK@2014-06-27 | MIK | 0.186% | 6.7% | 321 |
| AIR@2004-01-02 | AIR | 0.185% | 6.7% | 7 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.04331 | 62.1% | 2.6898% | 9.8% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.06585 | -27.8% | -1.8315% | -6.6% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.03377 | -45.7% | -1.5447% | -5.6% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | 0.03728 | -41.1% | -1.5323% | -5.6% |  |
| 2020-03-17 | RAD@2004-01-02 | RAD | 0.04274 | 29.2% | 1.2476% | 4.5% |  |
| 2020-03-12 | GES@2004-01-02 | GES | -0.05216 | -21.9% | 1.1448% | 4.2% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.04050 | 28.2% | 1.1440% | 4.1% |  |
| 2020-03-16 | GES@2004-01-02 | GES | -0.05211 | -21.3% | 1.1124% | 4.0% |  |
| 2020-06-03 | AEOS@2004-01-02 | AEO | -0.06273 | 14.7% | -0.9205% | -3.3% |  |
| 2020-03-17 | GES@2004-01-02 | GES | -0.05826 | -15.4% | 0.8957% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.22 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **90,253**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
