# r2_ma25_release_day_return_seasonality__minutes_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (FOMC minutes days as the kind (their own history), on their eves).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.12 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.19 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -209% / 11% / -58% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.05 | -0.10 |
| residual Sharpe after momentum and reversal | -0.12 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.06 |
| rank IC x 100 | 0.16 | 0.17 |
| IC t-stat | 1.89 | 1.54 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.33 |
| Sharpe, gross, best-net half-life | 0.09 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.26 |
| best-net half-life | 5 | 5 |
| style R² | 0.44 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.09 | **-0.12** | 0.19 | -0.00 | 0.29 |
| unsmoothed (h0) | -0.05 | -0.28 | 0.16 | 0.00 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.22 | 0.08 | -0.05 | 0.09 | 0.48 | -0.03 | 0.45 | 0.02 | -0.34 | -0.37 | -0.29 | -0.32 | 0.34 | 0.44 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.27 | -0.05 | -4.87% | 4.61% | 36.6% |
| 2 | -0.25 | 0.09 | -0.40% | 0.30% | 2.4% |
| 5 | -0.24 | 0.09 | -0.39% | 0.28% | 2.2% |
| 10 | -0.24 | 0.07 | -0.39% | 0.26% | 2.1% |
| 20 | -0.24 | 0.06 | -0.40% | 0.24% | 1.9% |
| 40 | -0.26 | 0.04 | -0.43% | 0.23% | 1.9% |
| 60 | -0.28 | 0.02 | -0.45% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.17 | 0.16 | 0.12 | 0.24 | 0.19 | 0.17 | 0.18 | 0.17 | 0.15 | 0.19 | 0.25 | 0.21 | 0.10 | 0.16 | 0.26 | 0.30 | 0.18 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -1.20 | -1.71 | -1.53 | -5.76 | -1.33 | -1.83 |
| 2013 | 0.11 | 0.95 | 0.40 | 1.45 | -3.46 | 0.94 | 0.41 |
| 2014 | -0.09 | -0.41 | -0.92 | -0.95 | -5.92 | -0.43 | -0.92 |
| 2015 | 0.56 | 1.46 | 1.07 | 1.27 | -2.66 | 1.47 | 1.11 |
| 2016 | -0.14 | -1.17 | -1.53 | -1.58 | -4.72 | -1.19 | -1.53 |
| 2017 | 0.10 | 0.26 | -0.21 | -0.56 | -4.90 | 0.28 | -0.17 |
| 2018 | 0.24 | 0.25 | -0.19 | -0.12 | -4.70 | 0.28 | -0.15 |
| 2019 | 0.37 | 1.47 | 1.11 | 0.70 | -2.92 | 1.41 | 1.07 |
| 2020 | 0.71 | 0.57 | 0.36 | 0.58 | -1.09 | 0.58 | 0.38 |
| 2021 | -0.02 | -1.50 | -1.81 | -0.71 | -4.06 | -1.46 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.09

- Top 1% of name-days: -209% of the gross P&L (11% of the absolute contributions); top 10 names: -58%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.31% against 0.15%).
- Against the market: long side 0.47% a year (Sharpe 0.53), short side -0.32% (Sharpe -0.27; positive = its names lagged the market); long share 317%. Raw: long 8.34%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -373% | -0.57% | -0.75 | 0.31 |
| mid | 325% | 0.50% | 0.66 | 0.33 |
| high | 148% | 0.23% | 0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -33.0% | 2285 |
| PRTA@2012-12-21 | PRTA | -0.038% | -25.0% | 1415 |
| AVII@2004-01-02 | SRPT | 0.036% | 23.2% | 1854 |
| NVAX@2004-01-02 | NVAX | -0.035% | -23.0% | 985 |
| ABMD@2004-01-02 | ABMD | -0.034% | -22.1% | 2516 |
| NTLA@2016-05-06 | NTLA | 0.032% | 20.6% | 561 |
| BRKS@2004-01-02 | AZTA | 0.031% | 20.0% | 2517 |
| MOV@2004-01-02 | MOV | -0.030% | -19.4% | 2517 |
| SIG@2004-11-16 | SIG | 0.030% | 19.4% | 2484 |
| AMC@2013-12-18 | AMC | -0.028% | -18.6% | 1013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00203 | 95.2% | -0.1937% | -12.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1789% | -11.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00098 | 170.8% | -0.1673% | -10.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00115 | 120.1% | 0.1385% | 9.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00140 | 81.1% | 0.1137% | 7.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00141 | 77.5% | -0.1097% | -7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1077% | -7.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00118 | 86.9% | -0.1025% | -6.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00088 | 112.2% | 0.0985% | 6.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00105 | -92.8% | 0.0976% | 6.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 564% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against -0.07%).
- Against the market: long side 0.30% a year (Sharpe 0.39), short side -0.38% (Sharpe -0.35; positive = its names lagged the market); long share -409%. Raw: long 5.65%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 627% | -0.43% | -0.64 | 0.24 |
| mid | -489% | 0.34% | 0.51 | 0.25 |
| high | -38% | 0.03% | 0.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | 60.1% | 1738 |
| PRTA@2012-12-21 | PRTA | -0.040% | 57.4% | 1077 |
| RUN@2015-08-05 | RUN | 0.037% | -53.5% | 607 |
| AMC@2013-12-18 | AMC | -0.036% | 51.9% | 769 |
| AVII@2004-01-02 | SRPT | 0.033% | -47.4% | 1413 |
| NTLA@2016-05-06 | NTLA | 0.029% | -41.6% | 427 |
| BRKS@2004-01-02 | AZTA | 0.029% | -41.6% | 1916 |
| PCR@2004-01-02 | TPC | -0.027% | 39.2% | 1916 |
| SOLR@2008-07-24 |  | 0.027% | -38.4% | 314 |
| ISIS@2004-01-02 | IONS | -0.026% | 38.2% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00204 | 95.2% | -0.1939% | 28.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1802% | 26.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00097 | 170.8% | -0.1656% | 23.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00111 | 120.1% | 0.1336% | -19.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00139 | 81.1% | 0.1124% | -16.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00142 | 77.5% | -0.1101% | 15.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1080% | 15.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00117 | 86.9% | -0.1020% | 14.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00153 | 65.2% | -0.0995% | 14.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00088 | 112.2% | 0.0991% | -14.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.26 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **54,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
