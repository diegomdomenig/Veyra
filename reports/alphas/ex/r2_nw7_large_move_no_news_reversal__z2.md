# r2_nw7_large_move_no_news_reversal__z2

As main with |z[k]| >= 2 (variant c).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.79 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.09 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 16% / -0% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.70 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.36 | 0.23 |
| residual Sharpe after momentum and reversal | 0.79 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.76 |
| rank IC x 100 | 0.17 | 0.24 |
| IC t-stat | 2.21 | 2.55 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.74 |
| Sharpe, gross, best-net half-life | 1.03 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.35 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.03 | **0.79** | -0.05 | 0.30 | 0.29 |
| unsmoothed (h0) | 0.36 | -0.23 | 0.07 | 0.63 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.22 | 0.01 | -0.09 | 0.07 | 0.22 | -0.10 | -0.49 | 0.05 | -0.19 | 0.07 | 0.16 | 0.17 | 0.13 | 0.09 | 0.35 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | 0.36 | -4.62% | 5.68% | 45.1% |
| 2 | -0.44 | 0.65 | -1.41% | 3.21% | 25.5% |
| 5 | -0.04 | 0.85 | -0.10% | 2.14% | 17.0% |
| 10 | 0.27 | 1.00 | 0.62% | 1.47% | 11.7% |
| 20 | 0.44 | 1.03 | 0.93% | 1.00% | 8.0% |
| 40 | 0.40 | 0.88 | 0.79% | 0.73% | 5.8% |
| 60 | 0.32 | 0.77 | 0.63% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.17 | 0.17 | 0.19 | 0.22 | 0.25 | 0.26 | 0.22 | 0.24 | 0.26 | 0.22 | 0.16 | 0.15 | 0.13 | 0.16 | 0.13 | 0.15 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.01 | 0.11 | 1.23 | -1.13 | 1.01 | 0.11 |
| 2013 | 0.43 | 1.24 | 0.23 | 0.19 | -3.05 | 1.24 | 0.23 |
| 2014 | -0.27 | -0.62 | -1.27 | -1.81 | -3.73 | -0.62 | -1.27 |
| 2015 | -0.00 | 0.94 | 0.24 | 0.45 | -1.56 | 0.94 | 0.24 |
| 2016 | 0.37 | 1.72 | 0.99 | 0.37 | -1.44 | 1.72 | 0.99 |
| 2017 | 0.11 | 0.48 | -0.25 | -1.01 | -3.03 | 0.48 | -0.25 |
| 2018 | 0.36 | 0.97 | 0.07 | 2.02 | -0.39 | 0.97 | 0.07 |
| 2019 | 0.10 | 2.11 | 1.42 | -0.54 | -2.46 | 2.11 | 1.42 |
| 2020 | 0.22 | 1.00 | 0.69 | 1.03 | 0.14 | 1.00 | 0.69 |
| 2021 | 0.24 | 2.47 | 1.88 | 1.16 | -0.19 | 2.47 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.03

- Top 1% of name-days: 37% of the gross P&L (16% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.23% against 2.18%).
- Against the market: long side 0.85% a year (Sharpe 0.61), short side 1.34% (Sharpe 1.18; positive = its names lagged the market); long share 39%. Raw: long 8.71%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.69% | 0.65 | 0.38 |
| mid | 46% | 1.00% | 0.92 | 0.35 |
| high | 23% | 0.49% | 0.58 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.043% | 2.0% | 2014 |
| MSTR@2004-01-02 | MSTR | -0.042% | -1.9% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.041% | 1.9% | 672 |
| BTE@2006-03-27 | BTE | -0.041% | -1.9% | 943 |
| ALLK@2018-07-19 | ALLK | 0.038% | 1.8% | 609 |
| ENDP@2004-01-02 | ENDP | -0.038% | -1.7% | 1881 |
| MYOK@2015-10-29 |  | -0.037% | -1.7% | 749 |
| PBYI@2012-10-19 | PBYI | -0.036% | -1.7% | 1853 |
| AIMT@2015-08-06 |  | 0.035% | 1.6% | 945 |
| MTZ@2004-01-02 | MTZ | 0.033% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00245 | 171.6% | 0.4200% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00194 | 172.2% | -0.3347% | -1.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00371 | 76.3% | 0.2829% | 1.3% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.00516 | -48.6% | 0.2504% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00211 | 110.5% | 0.2331% | 1.1% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00293 | -73.5% | -0.2152% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2120% | -1.0% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00576 | 36.2% | 0.2085% | 1.0% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00500 | 41.2% | -0.2060% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00073 | 281.1% | 0.2051% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -36% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.56% against 1.31%).
- Against the market: long side -0.23% a year (Sharpe -0.09), short side 1.55% (Sharpe 0.64; positive = its names lagged the market); long share -17%. Raw: long 7.64%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.03 | 0.40 |
| mid | 49% | 0.64% | 0.33 | 0.34 |
| high | 46% | 0.61% | 0.42 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.137% | 10.4% | 384 |
| TGTX@2013-05-30 | TGTX | 0.133% | 10.2% | 299 |
| CVT@2013-08-09 |  | -0.126% | -9.6% | 71 |
| INSM@2004-01-02 | INSM | 0.102% | 7.8% | 487 |
| OSG@2004-01-02 | OSG | -0.094% | -7.2% | 79 |
| LGND@2004-01-02 | LGND | -0.085% | -6.5% | 484 |
| AVN@2004-01-02 | AVNR | -0.082% | -6.3% | 30 |
| MXWL@2004-01-02 | MXWL | -0.079% | -6.0% | 248 |
| HIIQ@2013-02-08 | BFYT | 0.078% | 6.0% | 157 |
| CWEI@2004-01-02 |  | -0.075% | -5.7% | 368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01762 | 65.4% | -1.1525% | -8.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00832 | 119.6% | 0.9946% | 7.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00993 | 85.3% | -0.8468% | -6.5% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.01606 | -46.8% | -0.7518% | -5.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01111 | -62.2% | -0.6906% | -5.3% |  |
| 2020-05-05 | TGTX@2013-05-30 | TGTX | 0.01739 | 33.9% | 0.5903% | 4.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00567 | -87.3% | -0.4949% | -3.8% | yes |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.01222 | 33.8% | -0.4130% | -3.2% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.02662 | -15.4% | 0.4103% | 3.1% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00579 | -69.2% | -0.4005% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.16 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **52,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
