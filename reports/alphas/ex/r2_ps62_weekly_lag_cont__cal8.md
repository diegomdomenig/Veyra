# r2_ps62_weekly_lag_cont__cal8

By calendar, the eight newest full bars on the weekday of session t+1.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -274% / 14% / 51% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.15% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.25 |
| residual Sharpe after momentum and reversal | -0.18 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.06 |
| rank IC x 100 | 0.14 | 0.08 |
| IC t-stat | 1.26 | 0.49 |
| P&L t-stat, gross, unsmoothed | -0.56 | -0.83 |
| Sharpe, gross, best-net half-life | 0.18 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.83 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **-0.18** | 0.91 | -0.14 | 0.84 |
| unsmoothed (h0) | -0.18 | -0.00 | 0.17 | -0.24 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.22 | 0.11 | 0.05 | -0.04 | -0.10 | 0.84 | 0.09 | 0.32 | 0.28 | -0.34 | -0.37 | -0.30 | -0.28 | 0.23 | 0.83 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.70 | -0.18 | -17.76% | 17.10% | 135.7% |
| 2 | -3.07 | -0.36 | -9.86% | 8.46% | 67.1% |
| 5 | -1.61 | -0.31 | -5.58% | 4.25% | 33.7% |
| 10 | -0.96 | -0.20 | -3.52% | 2.55% | 20.2% |
| 20 | -0.53 | -0.05 | -2.09% | 1.65% | 13.1% |
| 40 | -0.23 | 0.10 | -0.99% | 1.17% | 9.3% |
| 60 | -0.09 | 0.18 | -0.42% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.05 | 0.05 | 0.10 | 0.06 | 0.25 | 0.02 | 0.08 | 0.20 | 0.05 | 0.22 | 0.01 | 0.13 | 0.29 | 0.14 | 0.22 | 0.00 | 0.19 | 0.28 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.84 | -1.22 | -0.33 | -12.11 | -0.84 | -1.22 |
| 2013 | 0.33 | 0.55 | 0.12 | 1.18 | -12.88 | 0.55 | 0.12 |
| 2014 | 0.25 | 0.34 | -0.03 | 0.85 | -9.48 | 0.34 | -0.03 |
| 2015 | 0.31 | 1.31 | 1.09 | 0.09 | -7.65 | 1.31 | 1.09 |
| 2016 | 0.14 | -1.24 | -1.61 | 0.75 | -7.91 | -1.24 | -1.61 |
| 2017 | 0.21 | 0.31 | -0.03 | 0.89 | -9.18 | 0.31 | -0.03 |
| 2018 | 0.16 | 1.17 | 0.86 | -0.46 | -10.32 | 1.17 | 0.86 |
| 2019 | -0.12 | -0.78 | -1.09 | -0.82 | -10.42 | -0.78 | -1.09 |
| 2020 | -0.29 | 0.13 | -0.03 | -1.70 | -5.60 | 0.13 | -0.03 |
| 2021 | 0.16 | 0.61 | 0.33 | 0.05 | -5.99 | 0.61 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -274% of the gross P&L (14% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.83% against 0.83%).
- Against the market: long side 0.68% a year (Sharpe 0.28), short side 0.15% (Sharpe 0.07; positive = its names lagged the market); long share 82%. Raw: long 8.54%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.11% | -0.08 | 0.32 |
| mid | 82% | 0.68% | 0.37 | 0.34 |
| high | 32% | 0.26% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TNDM@2013-11-14 | TNDM | 0.055% | 6.6% | 903 |
| GME@2004-01-02 | GME | 0.054% | 6.6% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.050% | 6.0% | 2014 |
| ENPH@2012-03-30 | ENPH | 0.043% | 5.2% | 989 |
| NVDA@2004-01-02 | NVDA | 0.041% | 4.9% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.038% | 4.5% | 1407 |
| AEGR@2010-10-22 | AEGR | 0.037% | 4.5% | 817 |
| INHX@2004-06-04 |  | 0.037% | 4.4% | 40 |
| PCYC@2004-01-02 |  | 0.036% | 4.4% | 857 |
| SQ@2015-11-19 | SQ | 0.036% | 4.4% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00140 | 281.1% | 0.3940% | 4.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00270 | 140.1% | 0.3780% | 4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00164 | 199.7% | -0.3266% | -3.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00300 | -91.8% | -0.2753% | -3.3% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2589% | -3.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00205 | 109.7% | -0.2252% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2204% | -2.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00287 | 65.4% | -0.1874% | -2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00128 | 130.0% | -0.1660% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00116 | 134.8% | 0.1568% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 161% of the gross P&L (11% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.47% against -0.41%).
- Against the market: long side -0.15% a year (Sharpe -0.13), short side -0.27% (Sharpe -0.21; positive = its names lagged the market); long share 35%. Raw: long 7.72%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | -0.55% | -0.56 | 0.34 |
| mid | -95% | 0.39% | 0.36 | 0.34 |
| high | 62% | -0.25% | -0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.031% | -7.6% | 2285 |
| FLXN@2014-02-12 |  | 0.031% | -7.5% | 1237 |
| TGI@2004-01-02 | TGI | -0.029% | 7.1% | 2517 |
| X@2004-01-02 | X | 0.028% | -6.8% | 2517 |
| KRYS@2017-09-20 | KRYS | -0.027% | 6.7% | 588 |
| TDSC@2004-01-02 | DDD | 0.026% | -6.3% | 2434 |
| LL@2007-11-09 | LL | -0.025% | 6.1% | 2075 |
| AMC@2013-12-18 | AMC | 0.025% | -6.1% | 1491 |
| TPL@2004-01-02 | TPL | 0.025% | -6.1% | 1300 |
| ACAD@2004-05-27 | ACAD | 0.025% | -6.1% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00146 | 134.8% | 0.1975% | -4.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00132 | 140.1% | 0.1844% | -4.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00154 | 103.9% | 0.1598% | -3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1577% | -3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 130.4% | -0.1550% | 3.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1366% | 3.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00116 | 114.4% | 0.1330% | -3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00118 | 95.2% | 0.1122% | -2.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00085 | 119.6% | -0.1012% | 2.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00108 | 92.6% | 0.1000% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.37 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **72,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
