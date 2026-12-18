# r2_ps62_weekly_lag_cont

Mean of z = x/sigma at lags 5, 10, 15, 20 before the return earned (bars t-4, t-9, t-14, t-19): the same weekday over the last four weeks, by count (catalogue, M = 4).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.27 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -936% / 14% / 145% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.12% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.06 |
| residual Sharpe after momentum and reversal | -0.27 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.01 |
| rank IC x 100 | 0.16 | 0.14 |
| IC t-stat | 1.44 | 0.91 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.20 |
| Sharpe, gross, best-net half-life | 0.07 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.27** | 0.86 | -0.20 | 0.77 |
| unsmoothed (h0) | -0.11 | 0.24 | 0.09 | -0.30 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.25 | 0.08 | 0.07 | -0.04 | -0.14 | 0.79 | 0.14 | 0.31 | 0.30 | -0.34 | -0.37 | -0.29 | -0.28 | 0.22 | 0.78 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.58 | -0.11 | -17.51% | 17.01% | 135.0% |
| 2 | -3.39 | -0.44 | -10.36% | 8.76% | 69.5% |
| 5 | -2.07 | -0.54 | -6.79% | 4.78% | 37.9% |
| 10 | -1.40 | -0.44 | -4.90% | 3.09% | 24.6% |
| 20 | -0.86 | -0.25 | -3.33% | 2.12% | 16.8% |
| 40 | -0.46 | -0.05 | -1.99% | 1.54% | 12.2% |
| 60 | -0.28 | 0.07 | -1.28% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.10 | 0.01 | -0.02 | -0.16 | 0.08 | 0.08 | 0.14 | -0.02 | -0.22 | 0.01 | 0.08 | 0.23 | 0.18 | -0.06 | -0.02 | 0.04 | 0.29 | 0.26 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | -1.31 | -1.80 | 1.30 | -10.87 | -1.31 | -1.80 |
| 2013 | 0.10 | 0.82 | 0.27 | 0.47 | -14.14 | 0.82 | 0.27 |
| 2014 | -0.22 | 0.71 | 0.25 | -0.22 | -10.08 | 0.71 | 0.25 |
| 2015 | 0.56 | 1.37 | 1.09 | 0.78 | -6.89 | 1.37 | 1.09 |
| 2016 | 0.06 | -1.58 | -2.06 | 0.26 | -8.19 | -1.58 | -2.06 |
| 2017 | -0.26 | 0.21 | -0.24 | -0.56 | -10.55 | 0.21 | -0.24 |
| 2018 | 0.08 | 1.10 | 0.70 | -0.27 | -10.16 | 1.10 | 0.70 |
| 2019 | -0.22 | -1.03 | -1.43 | -1.06 | -10.60 | -1.03 | -1.43 |
| 2020 | 0.45 | 0.05 | -0.14 | -0.70 | -4.61 | 0.05 | -0.14 |
| 2021 | 0.41 | -0.02 | -0.36 | -0.13 | -5.97 | -0.02 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -936% of the gross P&L (14% of the absolute contributions); top 10 names: 145%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.31% against 0.29%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side -0.12% (Sharpe -0.05; positive = its names lagged the market); long share 141%. Raw: long 8.27%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -117% | -0.34% | -0.24 | 0.33 |
| mid | 188% | 0.55% | 0.30 | 0.34 |
| high | 30% | 0.09% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.068% | 23.2% | 2014 |
| TNDM@2013-11-14 | TNDM | 0.053% | 18.2% | 903 |
| SHOP@2015-05-21 | SHOP | 0.040% | 13.7% | 1407 |
| ENPH@2012-03-30 | ENPH | 0.040% | 13.6% | 989 |
| SDRL@2010-04-15 | SDRL | 0.039% | 13.4% | 1151 |
| NVDA@2004-01-02 | NVDA | 0.038% | 12.9% | 2517 |
| SQ@2015-11-19 | SQ | 0.037% | 12.6% | 1279 |
| CCw@2015-06-19 | CC | 0.037% | 12.5% | 1385 |
| PCYC@2004-01-02 |  | 0.037% | 12.5% | 857 |
| AEGR@2010-10-22 | AEGR | 0.036% | 12.4% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00218 | 281.1% | 0.6119% | 20.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00184 | 199.7% | -0.3679% | -12.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00263 | 109.7% | -0.2882% | -9.8% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00463 | -48.6% | -0.2248% | -7.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2209% | -7.5% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00599 | 30.7% | 0.1838% | 6.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00158 | 110.5% | -0.1746% | -6.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00244 | 68.6% | 0.1672% | 5.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00173 | 95.2% | 0.1648% | 5.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1616% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 287% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.32% against -0.26%).
- Against the market: long side -0.13% a year (Sharpe -0.11), short side -0.13% (Sharpe -0.10; positive = its names lagged the market); long share 50%. Raw: long 7.74%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | 0.12% | 0.11 | 0.34 |
| mid | 48% | -0.12% | -0.11 | 0.34 |
| high | 97% | -0.25% | -0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.035% | 13.7% | 2517 |
| DPII@2004-01-02 | INFI | 0.034% | -13.4% | 962 |
| GES@2004-01-02 | GES | -0.030% | 11.6% | 2517 |
| CD@2004-01-02 | CAR | -0.028% | 10.9% | 2517 |
| SNCR@2006-06-15 | SNCR | 0.027% | -10.7% | 1614 |
| ITCI@2014-01-31 | ITCI | 0.026% | -10.2% | 1595 |
| CODX@2017-07-12 | CODX | -0.026% | 10.2% | 442 |
| PBYI@2012-10-19 | PBYI | 0.025% | -9.7% | 1951 |
| AEGR@2010-10-22 | AEGR | 0.024% | -9.5% | 817 |
| SIG@2004-11-16 | SIG | -0.024% | 9.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2831% | -11.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2385% | 9.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2141% | -8.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1609% | -6.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00048 | 281.1% | 0.1352% | -5.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00121 | 106.0% | -0.1283% | 5.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00081 | 151.2% | 0.1230% | -4.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1101% | 4.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00116 | 92.6% | 0.1074% | -4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00084 | 121.7% | -0.1027% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.15 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **71,801**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
