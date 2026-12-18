# r2_pr37_max_on_vs_id__onraw_mkt

Minus overnight MAX on market-adjusted overnight returns.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.20 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.03 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.60 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.85 | 0.46 |
| residual Sharpe after momentum and reversal | 1.20 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.54 |
| rank IC x 100 | 0.20 | 0.06 |
| IC t-stat | 2.85 | 0.60 |
| P&L t-stat, gross, unsmoothed | 2.62 | 1.51 |
| Sharpe, gross, best-net half-life | 0.99 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.29 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.02 | **1.20** | -0.11 | 0.01 | 0.11 |
| unsmoothed (h0) | 0.85 | 0.87 | -0.08 | 0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.25 | 0.08 | 0.02 | 0.02 | -0.35 | 0.06 | 0.03 | -0.24 | 0.04 | 0.03 | 0.11 | 0.04 | -0.07 | 0.29 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.85 | -1.15% | 2.14% | 17.0% |
| 2 | -0.14 | 0.94 | -0.20% | 1.32% | 10.4% |
| 5 | 0.14 | 1.02 | 0.21% | 1.06% | 8.4% |
| 10 | 0.26 | 0.99 | 0.41% | 0.88% | 7.0% |
| 20 | 0.23 | 0.80 | 0.39% | 0.71% | 5.7% |
| 40 | 0.14 | 0.58 | 0.26% | 0.57% | 4.5% |
| 60 | 0.08 | 0.47 | 0.16% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.16 | 0.17 | 0.16 | 0.18 | 0.18 | 0.22 | 0.23 | 0.16 | 0.17 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.10 | 0.07 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.35 | 0.32 | 1.39 | -0.59 | 1.42 | 0.58 |
| 2013 | 0.24 | 1.43 | 0.27 | 1.03 | -1.17 | 1.27 | 0.33 |
| 2014 | 0.34 | 2.17 | 1.10 | 1.52 | -0.62 | 2.03 | 1.18 |
| 2015 | -0.16 | 0.41 | -0.57 | 0.04 | -1.80 | 0.31 | -0.51 |
| 2016 | 0.22 | 0.61 | -0.22 | 0.70 | -0.96 | 0.60 | -0.09 |
| 2017 | 0.12 | 0.37 | -0.62 | 0.15 | -1.78 | 0.49 | -0.31 |
| 2018 | 0.16 | 2.37 | 1.43 | 2.38 | 0.53 | 2.32 | 1.55 |
| 2019 | 0.19 | 1.30 | 0.39 | 0.10 | -1.74 | 1.81 | 1.05 |
| 2020 | 0.66 | 1.92 | 1.24 | 2.58 | 1.44 | 1.39 | 0.82 |
| 2021 | -0.16 | -0.96 | -1.68 | -1.16 | -2.49 | -0.90 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.02

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.49% against 1.52%).
- Against the market: long side 0.87% a year (Sharpe 1.09), short side 0.67% (Sharpe 0.70; positive = its names lagged the market); long share 56%. Raw: long 8.73%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.35% | 0.41 | 0.35 |
| mid | 53% | 0.80% | 0.94 | 0.34 |
| high | 24% | 0.37% | 0.45 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -4.5% | 2285 |
| STMP@2004-01-02 |  | 0.051% | 3.3% | 2475 |
| TDSC@2004-01-02 | DDD | -0.042% | -2.8% | 2434 |
| PBYI@2012-10-19 | PBYI | 0.037% | 2.4% | 1951 |
| MGNX@2013-10-10 | MGNX | 0.030% | 2.0% | 1742 |
| ARVN@2018-09-27 | ARVN | -0.028% | -1.8% | 525 |
| ELF@2016-09-22 | ELF | 0.027% | 1.8% | 1070 |
| WFR@2004-01-02 | SUNE | 0.027% | 1.8% | 671 |
| AERI@2013-10-25 | AERI | 0.026% | 1.7% | 1723 |
| UBNT@2011-10-14 | UI | 0.025% | 1.6% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2438% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00131 | 172.2% | -0.2259% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1838% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00109 | 151.2% | 0.1644% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1605% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1407% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1374% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1371% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1332% | -0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00139 | 92.7% | -0.1286% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.30% against 1.25%).
- Against the market: long side 0.79% a year (Sharpe 0.99), short side 0.49% (Sharpe 0.51; positive = its names lagged the market); long share 62%. Raw: long 8.64%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.23% | 0.26 | 0.35 |
| mid | 50% | 0.63% | 0.73 | 0.34 |
| high | 31% | 0.39% | 0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.061% | -4.9% | 2285 |
| STMP@2004-01-02 |  | 0.043% | 3.5% | 2469 |
| TDSC@2004-01-02 | DDD | -0.041% | -3.3% | 2434 |
| PBYI@2012-10-19 | PBYI | 0.032% | 2.6% | 1951 |
| ARRY@2004-01-02 |  | -0.029% | -2.3% | 1023 |
| BOOT@2014-10-30 | BOOT | -0.026% | -2.1% | 1471 |
| PTCT@2013-06-20 | PTCT | 0.026% | 2.1% | 1826 |
| ET@2004-01-02 |  | 0.025% | 2.0% | 2216 |
| OSTK@2004-01-02 | OSTK | -0.025% | -2.0% | 2181 |
| ASF@2004-01-02 | NSP | -0.024% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00121 | 172.2% | -0.2087% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2079% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1579% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00102 | 134.8% | -0.1374% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1372% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00140 | 96.0% | -0.1345% | -1.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00169 | 75.0% | -0.1268% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00087 | 146.0% | -0.1268% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1242% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00080 | 151.2% | 0.1206% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.18 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **19,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
