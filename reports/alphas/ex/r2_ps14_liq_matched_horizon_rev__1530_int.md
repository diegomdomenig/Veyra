# r2_ps14_liq_matched_horizon_rev__1530_int

Interaction alone at 15:30: (Z_2 - Z_10) * (slow - 0.5).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 16% / 47% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.63 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.65 | -0.66 |
| residual Sharpe after momentum and reversal | 0.49 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.60 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.43 | -0.78 |
| P&L t-stat, gross, unsmoothed | -1.98 | -2.05 |
| Sharpe, gross, best-net half-life | 0.55 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.49** | 0.31 | -0.05 | 0.38 |
| unsmoothed (h0) | -0.65 | -0.46 | 0.03 | -0.13 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.22 | 0.06 | 0.03 | -0.02 | -0.06 | 0.58 | 0.05 | 0.18 | 0.28 | -0.21 | -0.29 | -0.18 | -0.22 | 0.14 | 0.44 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.85 | -0.65 | -10.23% | 9.00% | 71.5% |
| 2 | -3.97 | -0.50 | -6.42% | 5.36% | 42.5% |
| 5 | -2.85 | -0.41 | -4.85% | 3.90% | 31.0% |
| 10 | -1.98 | -0.19 | -3.57% | 2.98% | 23.6% |
| 20 | -1.13 | 0.14 | -2.21% | 2.24% | 17.7% |
| 40 | -0.46 | 0.44 | -0.99% | 1.68% | 13.4% |
| 60 | -0.20 | 0.55 | -0.45% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.04 | 0.00 | -0.02 | 0.04 | 0.03 | 0.05 | 0.10 | 0.09 | -0.00 | 0.01 | 0.06 | -0.01 | -0.02 | -0.01 | 0.01 | 0.06 | 0.13 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | -1.48 | -2.53 | -2.08 | -10.66 | -1.48 | -2.53 |
| 2013 | -0.15 | 2.15 | 1.21 | -0.69 | -10.18 | 2.15 | 1.21 |
| 2014 | -0.06 | 1.91 | 1.22 | -0.55 | -6.83 | 1.91 | 1.22 |
| 2015 | 0.23 | 1.07 | 0.44 | -0.46 | -6.44 | 1.07 | 0.44 |
| 2016 | 0.08 | -1.58 | -2.42 | -0.00 | -6.29 | -1.58 | -2.42 |
| 2017 | -0.12 | 0.05 | -0.87 | -0.96 | -9.15 | 0.05 | -0.87 |
| 2018 | 0.12 | 1.45 | 0.55 | -0.13 | -8.36 | 1.45 | 0.55 |
| 2019 | 0.02 | 0.99 | 0.24 | 0.24 | -7.36 | 0.99 | 0.24 |
| 2020 | -0.03 | 0.14 | -0.42 | -1.84 | -5.99 | 0.14 | -0.42 |
| 2021 | 0.08 | 0.60 | -0.02 | -0.06 | -4.57 | 0.60 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -74% of the gross P&L (16% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.14% against 1.25%).
- Against the market: long side 0.80% a year (Sharpe 0.50), short side 0.47% (Sharpe 0.35; positive = its names lagged the market); long share 63%. Raw: long 8.65%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.22% | 0.18 | 0.32 |
| mid | 31% | 0.39% | 0.31 | 0.34 |
| high | 51% | 0.64% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.140% | 11.2% | 2014 |
| ALLK@2018-07-19 | ALLK | 0.084% | 6.7% | 610 |
| APPY@2007-08-28 | RIOT | 0.071% | 5.7% | 439 |
| TNDM@2013-11-14 | TNDM | 0.068% | 5.5% | 903 |
| TSLA@2010-06-29 | TSLA | 0.064% | 5.2% | 2517 |
| STRP@2013-08-01 |  | 0.056% | 4.5% | 565 |
| NVDA@2004-01-02 | NVDA | 0.053% | 4.3% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.053% | 4.3% | 989 |
| CLF@2004-01-02 | CLF | -0.052% | -4.2% | 2223 |
| SHOP@2015-05-21 | SHOP | 0.050% | 4.0% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00449 | 281.1% | 1.2631% | 10.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00698 | 110.5% | 0.7716% | 6.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00202 | 199.7% | -0.4031% | -3.2% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00805 | -48.6% | -0.3910% | -3.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00315 | 85.8% | -0.2701% | -2.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00523 | 51.3% | -0.2683% | -2.2% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00409 | -63.6% | -0.2606% | -2.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00401 | 61.6% | 0.2470% | 2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00316 | 76.3% | -0.2412% | -1.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00504 | 46.8% | -0.2356% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.65

- Top 1% of name-days: 149% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -0.91% against -0.97%).
- Against the market: long side -0.69% a year (Sharpe -0.83), short side -0.28% (Sharpe -0.30; positive = its names lagged the market); long share 71%. Raw: long 7.19%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.06% | -0.08 | 0.32 |
| mid | 61% | -0.59% | -0.70 | 0.34 |
| high | 33% | -0.32% | -0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | 4.7% | 2013 |
| RAD@2004-01-02 | RAD | -0.038% | 3.9% | 1488 |
| BOOT@2014-10-30 | BOOT | 0.031% | -3.2% | 1471 |
| CWH@2016-10-07 | CWH | -0.029% | 3.0% | 1070 |
| ASPS@2009-08-10 | ASPS | -0.029% | 3.0% | 2185 |
| PRTA@2012-12-21 | PRTA | 0.029% | -3.0% | 1911 |
| INSM@2004-01-02 | INSM | -0.028% | 2.8% | 2054 |
| OAS@2010-06-17 | OAS | -0.028% | 2.8% | 1907 |
| AAVL@2014-07-31 | ADVM | -0.027% | 2.8% | 650 |
| EXAS@2004-01-02 | EXAS | -0.027% | 2.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.2000% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1938% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1830% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1565% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1410% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00097 | 140.1% | -0.1354% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00124 | 103.9% | -0.1294% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00119 | 108.0% | 0.1290% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00135 | 95.2% | 0.1285% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00094 | 134.8% | 0.1264% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.12 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **5,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
