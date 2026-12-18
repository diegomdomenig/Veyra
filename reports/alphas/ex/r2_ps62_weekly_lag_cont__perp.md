# r2_ps62_weekly_lag_cont__perp

Main net of the 1-month move: residual of a cross-sectional OLS of the M = 4 weekly mean on the mean z over lags 2 .. 21.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.71 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.07 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.41 |
| Sharpe, net, traded one session later | -2.06 |
| Sharpe, net of the cost model ($100M) | -7.49 |
| annual return, net of 5 bps | -3.91% |
| daily turnover | 38.9% |
| cost-model cost a year | 16.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.41% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.85 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.55 | 0.43 |
| residual Sharpe after momentum and reversal | 0.71 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.89 |
| rank IC x 100 | 0.20 | 0.18 |
| IC t-stat | 2.13 | 1.34 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.39 |
| Sharpe, gross, best-net half-life | 0.61 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.94 | -1.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.00 | **0.71** | 0.01 | 0.25 | 0.22 |
| unsmoothed (h0) | 0.55 | 0.46 | 0.03 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.18 | 0.02 | -0.08 | 0.03 | 0.10 | -0.18 | -0.23 | -0.00 | -0.17 | 0.11 | 0.12 | 0.08 | 0.08 | 0.01 | 0.13 | -2.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.55 | 0.55 | -18.24% | 19.04% | 151.1% |
| 2 | -7.13 | 0.88 | -14.90% | 16.49% | 130.9% |
| 5 | -5.67 | 0.94 | -11.85% | 13.56% | 107.6% |
| 10 | -4.41 | 1.00 | -8.80% | 10.55% | 83.7% |
| 20 | -3.27 | 0.97 | -6.21% | 7.81% | 62.0% |
| 40 | -2.37 | 0.76 | -4.55% | 5.76% | 45.7% |
| 60 | -1.94 | 0.61 | -3.91% | 4.90% | 38.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.13 | 0.01 | -0.01 | -0.20 | 0.07 | 0.06 | 0.13 | 0.03 | -0.22 | 0.01 | 0.07 | 0.16 | 0.12 | -0.16 | -0.12 | -0.04 | 0.17 | 0.16 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 1.76 | -4.99 | 2.90 | -12.35 | 0.61 | -1.26 |
| 2013 | 0.04 | 0.95 | -9.12 | 0.02 | -20.53 | 0.39 | -3.85 |
| 2014 | -0.11 | 0.02 | -7.80 | -0.45 | -13.79 | -0.39 | -3.60 |
| 2015 | 0.27 | 1.93 | -4.17 | 0.88 | -9.21 | 1.58 | -1.45 |
| 2016 | 0.29 | 0.87 | -4.64 | 1.20 | -9.09 | 0.83 | -2.19 |
| 2017 | -0.11 | -0.07 | -7.81 | 0.10 | -13.74 | -0.62 | -3.83 |
| 2018 | -0.08 | 0.94 | -6.31 | -0.11 | -12.38 | 0.76 | -2.40 |
| 2019 | 0.02 | 0.97 | -5.01 | 0.24 | -12.36 | 0.76 | -1.39 |
| 2020 | 0.44 | 2.36 | -0.54 | 0.54 | -4.82 | 2.85 | 0.81 |
| 2021 | 0.43 | -0.52 | -5.49 | 0.55 | -8.09 | -1.22 | -3.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.00

- Top 1% of name-days: 35% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.02% against 2.00%).
- Against the market: long side 1.19% a year (Sharpe 0.98), short side 0.80% (Sharpe 0.73; positive = its names lagged the market); long share 60%. Raw: long 9.06%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.54% | 0.55 | 0.34 |
| mid | 39% | 0.77% | 0.72 | 0.34 |
| high | 34% | 0.68% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.075% | 3.8% | 610 |
| INHX@2004-06-04 |  | 0.066% | 3.3% | 40 |
| GME@2004-01-02 | GME | -0.064% | -3.2% | 2285 |
| CLVS@2011-11-16 | CLVS | 0.056% | 2.8% | 1913 |
| ITCI@2014-01-31 | ITCI | 0.050% | 2.5% | 1595 |
| SM@2004-01-02 | SM | 0.037% | 1.8% | 2307 |
| FUV@2017-09-21 | FUV | 0.036% | 1.8% | 232 |
| APA@2004-01-02 | APA | 0.033% | 1.7% | 2496 |
| ATI@2004-01-02 | ATI | 0.033% | 1.7% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.032% | 1.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00659 | 110.5% | 0.7281% | 3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00478 | 140.1% | 0.6698% | 3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00303 | 199.7% | -0.6051% | -3.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00258 | 134.8% | -0.3476% | -1.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00363 | -91.8% | -0.3328% | -1.7% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3183% | 1.6% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.01124 | 27.4% | -0.3079% | -1.5% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00617 | -48.6% | -0.2995% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00147 | 193.5% | 0.2849% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 230.9% | -0.2479% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.01% against 1.05%).
- Against the market: long side 0.56% a year (Sharpe 0.55), short side 0.50% (Sharpe 0.49; positive = its names lagged the market); long share 53%. Raw: long 8.43%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.29% | 0.30 | 0.34 |
| mid | 52% | 0.55% | 0.55 | 0.34 |
| high | 20% | 0.21% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.032% | 3.1% | 1595 |
| ATI@2004-01-02 | ATI | 0.025% | 2.4% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.024% | 2.3% | 817 |
| GES@2004-01-02 | GES | -0.024% | -2.3% | 2517 |
| CODX@2017-07-12 | CODX | -0.024% | -2.3% | 442 |
| GME@2004-01-02 | GME | -0.024% | -2.3% | 2285 |
| ADTN@2004-01-02 | ADTN | 0.024% | 2.3% | 2517 |
| FLXN@2014-02-12 |  | 0.024% | 2.3% | 1237 |
| HIBB@2004-01-02 | HIBB | -0.023% | -2.2% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.023% | 2.2% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2372% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2208% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2096% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00098 | 172.2% | 0.1695% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1648% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1624% | -1.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00117 | 106.0% | -0.1241% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00076 | 151.2% | 0.1151% | 1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00113 | 92.6% | 0.1047% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00099 | 103.9% | -0.1028% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.23 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **72,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
