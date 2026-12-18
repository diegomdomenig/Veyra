# r2_fq29_cash_backing_3y__ratio_q16

__ratio over 16 quarters (at least 8).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.62 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.60 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.71 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.31 | 0.37 |
| residual Sharpe after momentum and reversal | 0.62 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.71 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 0.93 | 1.10 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.17 |
| Sharpe, gross, best-net half-life | 0.60 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.30 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.60 | **0.62** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.31 | 0.34 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | -0.08 | 0.01 | 0.02 | -0.05 | 0.03 | 0.04 | -0.02 | 0.04 | -0.05 | -0.10 | -0.01 | -0.01 | -0.01 | 0.03 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.31 | -0.92% | 1.14% | 9.0% |
| 2 | -0.57 | 0.32 | -0.80% | 0.99% | 7.9% |
| 5 | -0.28 | 0.53 | -0.37% | 0.81% | 6.4% |
| 10 | 0.11 | 0.60 | 0.14% | 0.40% | 3.2% |
| 20 | 0.17 | 0.56 | 0.23% | 0.26% | 2.1% |
| 40 | 0.21 | 0.60 | 0.28% | 0.25% | 2.0% |
| 60 | 0.21 | 0.60 | 0.27% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.07 | 0.05 | 0.07 | 0.06 | 0.08 | 0.07 | 0.08 | 0.09 | 0.11 | 0.12 | 0.11 | 0.08 | 0.08 | 0.05 | 0.04 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.77 | 1.34 | 1.68 | 1.21 | 1.90 | 1.48 |
| 2013 | 0.08 | 0.86 | 0.38 | 1.12 | 0.55 | 0.99 | 0.54 |
| 2014 | 0.41 | 0.98 | 0.51 | 0.43 | -0.25 | 1.06 | 0.67 |
| 2015 | 0.38 | 2.51 | 1.94 | 1.01 | 0.01 | 2.20 | 1.79 |
| 2016 | 0.55 | 1.03 | 0.50 | 1.18 | 0.07 | 0.70 | 0.34 |
| 2017 | 0.02 | -0.16 | -0.72 | 0.10 | -1.15 | 0.14 | -0.25 |
| 2018 | 0.07 | 0.16 | -0.35 | 0.18 | -0.98 | 0.10 | -0.29 |
| 2019 | -0.06 | 0.47 | -0.07 | 1.49 | 0.28 | 0.30 | -0.08 |
| 2020 | -0.82 | -1.65 | -2.13 | -1.72 | -2.65 | -1.15 | -1.52 |
| 2021 | -0.15 | 0.92 | 0.47 | -0.75 | -1.72 | 0.58 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.60

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.78% against 0.79%).
- Against the market: long side 0.21% a year (Sharpe 0.15), short side 0.59% (Sharpe 0.43; positive = its names lagged the market); long share 26%. Raw: long 8.08%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.10% | 0.13 | 0.32 |
| mid | 45% | 0.35% | 0.45 | 0.32 |
| high | 42% | 0.33% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.093% | 11.8% | 2517 |
| RUN@2015-08-05 | RUN | -0.067% | -8.4% | 1056 |
| TTD@2016-09-21 | TTD | -0.064% | -8.1% | 1039 |
| BOOT@2014-10-30 | BOOT | -0.060% | -7.6% | 1469 |
| GHQ@2008-03-20 | IRDM | -0.056% | -7.1% | 2201 |
| FTAI@2015-05-15 | FTAI | -0.056% | -7.0% | 442 |
| ADPT@2014-06-25 | ADPT | 0.056% | 7.0% | 420 |
| CDIS@2004-01-02 | HLX | 0.053% | 6.6% | 716 |
| CWH@2016-10-07 | CWH | 0.052% | 6.5% | 958 |
| AMZN@2004-01-02 | AMZN | 0.047% | 5.9% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00189 | 146.0% | -0.2764% | -3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00245 | 108.3% | 0.2658% | 3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00169 | 114.4% | 0.1934% | 2.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00277 | -64.1% | 0.1777% | 2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00155 | 91.1% | -0.1409% | -1.8% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00268 | 50.8% | -0.1359% | -1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00154 | 87.7% | 0.1353% | 1.7% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00192 | -68.0% | 0.1303% | 1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00141 | 89.7% | -0.1261% | -1.6% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00191 | 65.4% | -0.1250% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 12% of the gross P&L (14% of the absolute contributions); top 10 names: -105%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.47% against 0.46%).
- Against the market: long side -0.15% a year (Sharpe -0.10), short side 0.62% (Sharpe 0.41; positive = its names lagged the market); long share -31%. Raw: long 7.71%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.14% | 0.15 | 0.33 |
| mid | 43% | 0.20% | 0.22 | 0.33 |
| high | 26% | 0.12% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.115% | -25.1% | 1311 |
| RUN@2015-08-05 | RUN | -0.114% | -24.7% | 975 |
| ADPT@2014-06-25 | ADPT | 0.101% | 22.0% | 420 |
| TTD@2016-09-21 | TTD | -0.089% | -19.4% | 972 |
| FLGT@2016-09-29 | FLGT | -0.076% | -16.5% | 218 |
| CWH@2016-10-07 | CWH | 0.075% | 16.2% | 914 |
| PEN@2015-09-18 | PEN | -0.071% | -15.5% | 1106 |
| LTHM@2018-10-11 | LTHM | -0.066% | -14.4% | 541 |
| ACMR@2017-11-03 | ACMR | -0.065% | -14.2% | 464 |
| GBX@2004-01-02 | GBX | -0.064% | -13.8% | 1939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00686 | 65.4% | -0.4488% | -9.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00276 | 114.4% | 0.3155% | 6.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00202 | 146.0% | -0.2944% | -6.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00432 | -68.0% | 0.2936% | 6.4% |  |
| 2015-10-22 | EVHC@2013-08-14 | EVHC | 0.00803 | -30.4% | -0.2442% | -5.3% |  |
| 2021-07-20 | SWI@2018-10-19 | SWI | 0.00609 | -39.7% | -0.2418% | -5.3% |  |
| 2021-07-26 | MARA@2014-07-28 | MARA | -0.01103 | 20.0% | -0.2212% | -4.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00280 | 75.0% | 0.2102% | 4.6% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | -0.00399 | -50.9% | 0.2031% | 4.4% |  |
| 2015-10-26 | PBY@2004-01-02 | PBY | 0.00841 | 23.4% | 0.1966% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **52,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
