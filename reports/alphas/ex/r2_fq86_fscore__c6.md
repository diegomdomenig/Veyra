# r2_fq86_fscore__c6

Control (one check alone): current ratio above 4 quarters earlier.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.15 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 159% / 11% / 92% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.13 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.20 | -0.13 |
| residual Sharpe after momentum and reversal | -0.26 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.13 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -0.78 | -0.84 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.40 |
| Sharpe, gross, best-net half-life | -0.17 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.17 | **-0.26** | 0.04 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.20 | -0.29 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.11 | -0.01 | 0.00 | 0.01 | 0.18 | -0.02 | 0.18 | -0.08 | -0.08 | -0.10 | -0.06 | -0.20 | -0.04 | 0.10 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.20 | -0.87% | 0.41% | 3.2% |
| 2 | -0.79 | -0.20 | -0.82% | 0.37% | 2.9% |
| 5 | -0.79 | -0.22 | -0.83% | 0.35% | 2.8% |
| 10 | -0.80 | -0.23 | -0.84% | 0.34% | 2.7% |
| 20 | -0.78 | -0.24 | -0.83% | 0.33% | 2.6% |
| 40 | -0.69 | -0.18 | -0.76% | 0.31% | 2.5% |
| 60 | -0.66 | -0.17 | -0.75% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.07 | -0.08 | -0.07 | -0.06 | -0.07 | -0.05 | -0.06 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -1.44 | -2.03 | -1.58 | -2.34 | -1.44 | -2.03 |
| 2013 | -0.30 | 0.54 | -0.11 | 0.25 | -0.55 | 0.54 | -0.11 |
| 2014 | -0.10 | -0.28 | -0.78 | 0.15 | -0.51 | -0.28 | -0.78 |
| 2015 | 0.63 | 0.32 | -0.21 | 0.03 | -0.63 | 0.32 | -0.21 |
| 2016 | 0.14 | -1.37 | -1.92 | -1.04 | -1.79 | -1.37 | -1.92 |
| 2017 | 0.14 | -1.01 | -1.55 | 0.18 | -0.55 | -1.01 | -1.55 |
| 2018 | -0.33 | 0.05 | -0.45 | -0.05 | -0.68 | 0.05 | -0.45 |
| 2019 | -0.21 | 0.07 | -0.34 | -0.99 | -1.64 | 0.07 | -0.34 |
| 2020 | -0.05 | 2.48 | 2.08 | 1.86 | 1.36 | 2.48 | 2.08 |
| 2021 | -0.45 | -2.09 | -2.49 | -1.68 | -2.20 | -2.09 | -2.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.17

- Top 1% of name-days: 159% of the gross P&L (11% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.16% against -0.20%).
- Against the market: long side 0.13% a year (Sharpe 0.11), short side -0.34% (Sharpe -0.30; positive = its names lagged the market); long share -66%. Raw: long 8.00%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -94% | 0.19% | 0.24 | 0.33 |
| mid | 66% | -0.13% | -0.18 | 0.33 |
| high | 129% | -0.26% | -0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.093% | 46.1% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.042% | -21.1% | 989 |
| FLGT@2016-09-29 | FLGT | -0.039% | 19.2% | 442 |
| CDIS@2004-01-02 | HLX | 0.037% | -18.4% | 1968 |
| ALGN@2004-01-02 | ALGN | -0.035% | 17.5% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.034% | 16.9% | 944 |
| WLL@2004-01-02 | WLL | 0.033% | -16.6% | 2077 |
| TSRO@2012-06-28 |  | -0.033% | 16.3% | 1388 |
| SCST@2004-01-02 | SAIA | -0.033% | 16.3% | 2474 |
| ITMN@2004-01-02 |  | -0.032% | 15.8% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00107 | 281.1% | 0.3021% | -15.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2056% | 10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1964% | 9.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00111 | 170.8% | -0.1903% | 9.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1851% | -9.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00152 | 103.9% | -0.1580% | 7.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 130.4% | -0.1546% | 7.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1417% | 7.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00078 | 168.1% | 0.1318% | -6.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00124 | 101.1% | 0.1250% | -6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 237% of the gross P&L (10% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.20% against -0.21%).
- Against the market: long side 0.12% a year (Sharpe 0.11), short side -0.34% (Sharpe -0.31; positive = its names lagged the market); long share -54%. Raw: long 7.99%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | 0.07% | 0.10 | 0.31 |
| mid | 16% | -0.03% | -0.05 | 0.33 |
| high | 116% | -0.24% | -0.42 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | 36.4% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.037% | -17.3% | 989 |
| BE@2018-07-25 | BE | -0.030% | 14.3% | 537 |
| RUBI@2014-04-02 | MGNI | -0.028% | 13.4% | 944 |
| CDIS@2004-01-02 | HLX | 0.028% | -13.3% | 1968 |
| ENDP@2004-01-02 | ENDP | -0.026% | 12.5% | 1948 |
| ITMN@2004-01-02 |  | -0.026% | 12.4% | 568 |
| ALGN@2004-01-02 | ALGN | -0.025% | 12.0% | 2517 |
| X@2004-01-02 | X | 0.025% | -11.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.025% | 11.9% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00071 | 281.1% | 0.1991% | -9.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1919% | -9.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1648% | 7.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1413% | -6.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00082 | 170.8% | -0.1403% | 6.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00065 | 199.7% | 0.1295% | -6.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1245% | 5.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1228% | 5.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1197% | -5.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1188% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.19 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **83,281**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
