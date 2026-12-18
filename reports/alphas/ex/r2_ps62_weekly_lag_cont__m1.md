# r2_ps62_weekly_lag_cont__m1

z at lag 5 alone (bar t-4).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -783% / 15% / 96% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 18.0% |
| cost-model cost a year | 6.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.08% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.27 |
| residual Sharpe after momentum and reversal | -0.01 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.00 |
| rank IC x 100 | 0.19 | 0.08 |
| IC t-stat | 1.80 | 0.45 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.86 |
| Sharpe, gross, best-net half-life | 0.08 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **-0.01** | 0.80 | -0.33 | 0.73 |
| unsmoothed (h0) | -0.06 | 0.47 | 0.01 | -0.36 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.29 | 0.06 | 0.09 | -0.05 | -0.17 | 0.73 | 0.23 | 0.30 | 0.31 | -0.32 | -0.38 | -0.27 | -0.29 | 0.22 | 0.73 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.37 | -0.06 | -17.31% | 16.92% | 134.3% |
| 2 | -3.76 | -0.16 | -10.84% | 10.13% | 80.4% |
| 5 | -2.56 | -0.32 | -8.20% | 6.92% | 54.9% |
| 10 | -1.89 | -0.37 | -6.58% | 5.05% | 40.0% |
| 20 | -1.25 | -0.24 | -4.82% | 3.66% | 29.0% |
| 40 | -0.72 | -0.03 | -3.08% | 2.68% | 21.3% |
| 60 | -0.48 | 0.08 | -2.16% | 2.27% | 18.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.13 | -0.01 | 0.03 | -0.01 | 0.22 | 0.12 | -0.08 | -0.09 | -0.14 | 0.14 | 0.12 | -0.04 | -0.03 | -0.01 | 0.03 | -0.01 | 0.28 | 0.07 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | -0.92 | -1.71 | 1.57 | -11.20 | -0.92 | -1.71 |
| 2013 | -0.18 | 0.65 | -0.30 | -1.15 | -17.30 | 0.65 | -0.30 |
| 2014 | 0.31 | 0.81 | 0.05 | 0.53 | -9.18 | 0.81 | 0.05 |
| 2015 | 0.13 | 1.73 | 1.24 | -0.62 | -8.07 | 1.73 | 1.24 |
| 2016 | 0.52 | -1.52 | -2.32 | 1.38 | -6.73 | -1.52 | -2.32 |
| 2017 | 0.26 | 0.09 | -0.70 | 0.89 | -9.80 | 0.09 | -0.70 |
| 2018 | -0.05 | 0.90 | 0.24 | -0.27 | -10.60 | 0.90 | 0.24 |
| 2019 | 0.44 | -1.18 | -1.84 | 0.42 | -9.02 | -1.18 | -1.84 |
| 2020 | -0.11 | 0.06 | -0.23 | -0.99 | -4.80 | 0.06 | -0.23 |
| 2021 | -0.11 | -0.09 | -0.62 | -0.61 | -6.03 | -0.09 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -783% of the gross P&L (15% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.18% against 0.36%).
- Against the market: long side 0.43% a year (Sharpe 0.18), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 122%. Raw: long 8.30%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -95% | -0.35% | -0.24 | 0.33 |
| mid | 203% | 0.74% | 0.39 | 0.34 |
| high | -8% | -0.03% | -0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.165% | 45.2% | 2014 |
| ALLK@2018-07-19 | ALLK | 0.074% | 20.2% | 610 |
| AVII@2004-01-02 | SRPT | 0.058% | 15.9% | 2328 |
| APPY@2007-08-28 | RIOT | 0.055% | 15.2% | 439 |
| ENPH@2012-03-30 | ENPH | 0.054% | 14.9% | 989 |
| IFRX@2017-11-08 | IFRX | -0.053% | -14.7% | 20 |
| SDRL@2010-04-15 | SDRL | 0.045% | 12.3% | 1151 |
| BYND@2019-05-02 | BYND | -0.045% | -12.3% | 421 |
| BODY@2010-10-15 | BODY | -0.044% | -12.0% | 399 |
| INHX@2004-06-04 |  | 0.043% | 11.7% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00506 | 281.1% | 1.4224% | 39.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00344 | 199.7% | 0.6873% | 18.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00588 | 110.5% | 0.6502% | 17.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00649 | -91.8% | -0.5958% | -16.4% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00308 | 140.1% | 0.4322% | 11.9% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00825 | -48.6% | -0.4007% | -11.0% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | 0.01398 | 23.4% | 0.3276% | 9.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00275 | 109.7% | -0.3012% | -8.3% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.01112 | 26.0% | -0.2893% | -8.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00454 | 61.6% | 0.2796% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 263% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.17% against -0.14%).
- Against the market: long side -0.07% a year (Sharpe -0.05), short side -0.07% (Sharpe -0.05; positive = its names lagged the market); long share 49%. Raw: long 7.81%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -162% | 0.22% | 0.21 | 0.34 |
| mid | 23% | -0.03% | -0.03 | 0.34 |
| high | 239% | -0.33% | -0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.032% | -22.8% | 1951 |
| GME@2004-01-02 | GME | 0.029% | -20.7% | 2285 |
| PTLA@2013-05-22 |  | -0.027% | 19.7% | 1430 |
| CRR@2004-01-02 | CRR | 0.027% | -19.4% | 1721 |
| DPII@2004-01-02 | INFI | 0.026% | -18.9% | 962 |
| MTW@2004-01-02 | MTW | -0.026% | 18.5% | 2412 |
| AAVL@2014-07-31 | ADVM | -0.026% | 18.5% | 650 |
| X@2004-01-02 | X | 0.025% | -18.3% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.025% | 18.1% | 2516 |
| TGI@2004-01-02 | TGI | -0.024% | 17.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2073% | -15.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1764% | 12.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00112 | 121.7% | 0.1367% | -9.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00079 | 172.2% | 0.1364% | -9.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00045 | 281.1% | 0.1252% | -9.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1193% | 8.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00211 | -55.0% | -0.1162% | 8.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00107 | 108.0% | 0.1155% | -8.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00218 | -52.4% | 0.1144% | -8.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00123 | 92.6% | 0.1140% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.26 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **71,857**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
