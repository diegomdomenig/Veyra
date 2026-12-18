# r2_nw4_overnight_news_gap_drift__ctrl_nonews_h10

Contrast for __h10: as __ctrl_nonews held 10 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.19** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.05 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.27 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 15% / -1% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.86 |
| IC t-stat (Newey-West, 10 lags) | -2.88 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.85 |
| Sharpe, net, traded one session later | -1.06 |
| Sharpe, net of the cost model ($100M) | -1.86 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.37% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.19 | -0.13 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.21 |
| residual Sharpe after momentum and reversal | -0.05 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.08 |
| rank IC x 100 | -0.18 | -0.27 |
| IC t-stat | -2.88 | -3.06 |
| P&L t-stat, gross, unsmoothed | -0.65 | -0.72 |
| Sharpe, gross, best-net half-life | -0.50 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.13 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.19 | **-0.05** | 0.04 | -0.09 | 0.07 |
| unsmoothed (h0) | -0.20 | -0.03 | 0.00 | -0.10 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.00 | -0.03 | 0.00 | -0.00 | 0.20 | 0.11 | -0.00 | 0.08 | -0.02 | -0.07 | -0.12 | -0.06 | -0.04 | 0.08 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.34 | -0.20 | -5.60% | 5.01% | 39.8% |
| 2 | -2.40 | -0.25 | -3.77% | 3.12% | 24.8% |
| 5 | -1.85 | -0.19 | -2.77% | 2.23% | 17.7% |
| 10 | -1.51 | -0.23 | -2.20% | 1.62% | 12.8% |
| 20 | -1.29 | -0.33 | -1.86% | 1.14% | 9.1% |
| 40 | -1.19 | -0.45 | -1.74% | 0.83% | 6.6% |
| 60 | -1.13 | -0.50 | -1.70% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.10 | -0.08 | -0.03 | 0.05 | 0.04 | 0.02 | -0.05 | -0.05 | -0.04 | 0.01 | -0.04 | -0.07 | -0.02 | -0.00 | -0.10 | -0.14 | -0.13 | -0.09 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.16 | -2.39 | 0.87 | -3.49 | -0.16 | -1.00 |
| 2013 | -0.00 | 1.30 | -0.93 | 1.82 | -2.54 | -0.70 | -1.54 |
| 2014 | -0.10 | 0.86 | -1.03 | 0.79 | -3.12 | -0.77 | -1.43 |
| 2015 | -0.09 | 0.31 | -1.28 | -0.34 | -3.49 | 0.88 | 0.39 |
| 2016 | 0.02 | -0.67 | -2.44 | -0.21 | -3.34 | -2.34 | -3.00 |
| 2017 | -0.28 | -0.45 | -2.42 | -0.27 | -4.20 | -0.11 | -0.85 |
| 2018 | -0.32 | -2.27 | -4.41 | -1.33 | -5.14 | -1.39 | -2.14 |
| 2019 | 0.04 | -0.67 | -2.51 | -1.22 | -4.57 | -1.71 | -2.35 |
| 2020 | -0.67 | -0.61 | -1.64 | -0.80 | -2.78 | 0.26 | -0.26 |
| 2021 | -0.42 | 0.30 | -1.09 | -0.19 | -2.88 | 0.07 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.19

- Top 1% of name-days: -50% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.40% against -0.29%).
- Against the market: long side -0.34% a year (Sharpe -0.34), short side 0.05% (Sharpe 0.05; positive = its names lagged the market); long share 118%. Raw: long 7.53%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -84% | 0.24% | 0.26 | 0.35 |
| mid | 75% | -0.22% | -0.23 | 0.33 |
| high | 109% | -0.31% | -0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.041% | -14.3% | 1828 |
| SWIR@2004-01-02 | SWIR | -0.038% | 13.2% | 1887 |
| RETA@2016-05-26 | RETA | 0.038% | -13.1% | 775 |
| SSYS@2004-01-02 | SSYS | 0.037% | -12.9% | 2517 |
| IFRX@2017-11-08 | IFRX | -0.037% | 12.8% | 20 |
| TSRO@2012-06-28 |  | -0.035% | 12.2% | 1407 |
| ATI@2004-01-02 | ATI | -0.034% | 11.9% | 2517 |
| OIS@2004-01-02 | OIS | -0.033% | 11.5% | 2075 |
| ITCI@2014-01-31 | ITCI | 0.033% | -11.4% | 1595 |
| CWEI@2004-01-02 |  | 0.033% | -11.3% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00442 | -91.8% | -0.4059% | 14.1% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00324 | 112.2% | 0.3637% | -12.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00187 | 193.5% | 0.3619% | -12.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2743% | 9.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00298 | -81.2% | -0.2415% | 8.4% | yes |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00398 | 57.0% | 0.2270% | -7.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 230.9% | 0.2152% | -7.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00187 | 114.4% | 0.2142% | -7.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00125 | 170.8% | 0.2132% | -7.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00166 | 110.5% | -0.1830% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -68% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.42% against -0.34%).
- Against the market: long side -0.48% a year (Sharpe -0.40), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 142%. Raw: long 7.39%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | 0.18% | 0.18 | 0.36 |
| mid | 76% | -0.26% | -0.26 | 0.33 |
| high | 78% | -0.27% | -0.32 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.076% | -22.3% | 742 |
| UCTT@2004-03-25 | UCTT | 0.045% | -13.1% | 582 |
| ATI@2004-01-02 | ATI | -0.038% | 11.0% | 1522 |
| ITCI@2014-01-31 | ITCI | 0.035% | -10.1% | 746 |
| CWEI@2004-01-02 |  | 0.034% | -9.8% | 906 |
| WVE@2015-11-11 | WVE | -0.033% | 9.7% | 298 |
| APPY@2007-08-28 | RIOT | -0.031% | 9.1% | 105 |
| QEPw@2010-06-16 | QEP | -0.031% | 9.0% | 955 |
| OIS@2004-01-02 | OIS | -0.031% | 9.0% | 1475 |
| CZR@2012-02-08 |  | -0.030% | 8.7% | 800 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3647% | -10.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00264 | -91.8% | -0.2427% | 7.1% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00140 | 172.2% | -0.2414% | 7.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00267 | -87.3% | 0.2330% | -6.8% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00301 | 72.4% | 0.2182% | -6.4% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00310 | -69.6% | 0.2155% | -6.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00277 | -73.9% | -0.2045% | 6.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2022% | -5.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00206 | 95.9% | 0.1977% | -5.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00170 | 114.4% | 0.1946% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.12 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **42,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
