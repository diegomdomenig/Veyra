# r2_ma25_release_day_return_seasonality__fomc

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the main on FOMC statement eves only.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.34 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / 56% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.29 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.50 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.50 |
| residual Sharpe after momentum and reversal | 0.20 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.49 |
| rank IC x 100 | 0.14 | 0.74 |
| IC t-stat | 0.47 | 1.94 |
| P&L t-stat, gross, unsmoothed | 0.76 | 1.58 |
| Sharpe, gross, best-net half-life | 0.31 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.31 | **0.20** | 0.02 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.24 | 0.20 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.22 | 0.09 | -0.15 | 0.20 | 0.23 | -0.19 | 0.18 | 0.03 | -0.19 | -0.12 | -0.15 | -0.13 | 0.21 | 0.20 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.52 | 0.24 | -0.74% | 0.79% | 6.3% |
| 2 | -1.29 | 0.31 | -0.70% | 0.82% | 6.5% |
| 5 | -1.20 | 0.09 | -0.88% | 0.86% | 6.8% |
| 10 | -1.04 | 0.08 | -1.01% | 0.92% | 7.3% |
| 20 | -0.47 | -0.05 | -0.56% | 0.25% | 2.0% |
| 40 | -0.15 | 0.25 | -0.19% | 0.24% | 1.9% |
| 60 | -0.10 | 0.31 | -0.12% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.19 | 0.03 | 0.29 | 0.00 | -0.43 | -0.62 | -0.22 | -0.07 | 0.54 | 0.38 | 0.29 | 0.25 | 0.21 | 0.05 | 0.47 | -0.23 | -0.54 | -0.10 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | 1.15 | -0.83 | -0.06 | -3.13 | 0.77 | 0.26 |
| 2013 | -0.86 | -0.85 | -2.58 | -0.56 | -3.03 | -0.44 | -0.93 |
| 2014 | 0.54 | -0.47 | -2.24 | 0.86 | -3.10 | 0.09 | -0.38 |
| 2015 | 0.97 | 0.03 | -1.71 | 0.63 | -1.64 | 0.03 | -0.48 |
| 2016 | -0.11 | 0.88 | -0.90 | -0.32 | -2.88 | -0.52 | -0.96 |
| 2017 | 1.56 | 0.33 | -1.53 | 0.93 | -2.51 | 0.75 | 0.34 |
| 2018 | -0.83 | -0.99 | -2.48 | -0.84 | -3.04 | -2.76 | -3.18 |
| 2019 | 1.59 | -0.65 | -2.08 | 1.82 | -1.37 | 2.72 | 2.29 |
| 2020 | -0.23 | 2.50 | 1.24 | 1.01 | -1.86 | 0.83 | 0.52 |
| 2021 | -0.49 | 0.70 | -0.64 | -1.06 | -2.95 | 1.03 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.31

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.17% against 0.16%).
- Against the market: long side 0.08% a year (Sharpe 0.25), short side 0.07% (Sharpe 0.17; positive = its names lagged the market); long share 54%. Raw: long -0.02%, short 0.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.04% | -0.13 | 0.05 |
| mid | 53% | 0.08% | 0.27 | 0.05 |
| high | 75% | 0.12% | 0.41 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMI@2004-01-02 | OMI | 0.018% | 11.4% | 370 |
| ZONA@2004-01-02 | RPRX | -0.017% | -11.0% | 109 |
| ESI@2004-01-02 | ESI | 0.017% | 10.8% | 110 |
| TUP@2004-01-02 | TUP | 0.017% | 10.4% | 375 |
| ABMD@2004-01-02 | ABMD | 0.016% | 10.1% | 395 |
| TGI@2004-01-02 | TGI | 0.015% | 9.8% | 395 |
| STRA@2004-01-02 | STRA | -0.014% | -9.0% | 395 |
| HBI@2006-09-06 | HBI | 0.014% | 8.6% | 395 |
| WYNN@2004-01-02 | WYNN | 0.013% | 8.0% | 395 |
| REGI@2012-01-19 | REGI | 0.011% | 6.9% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00154 | -55.6% | -0.0855% | -5.4% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00109 | -75.5% | -0.0824% | -5.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00094 | 83.0% | -0.0778% | -4.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00147 | 52.9% | 0.0778% | 4.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00080 | 92.6% | -0.0745% | -4.7% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00100 | -64.9% | 0.0652% | 4.1% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | 0.00140 | 43.9% | 0.0615% | 3.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00093 | -62.3% | 0.0579% | 3.7% |  |
| 2020-11-09 | HA@2004-01-02 | HA | -0.00111 | 50.8% | -0.0563% | -3.6% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | -0.00120 | -46.1% | 0.0553% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 146%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.05% against 0.06%).
- Against the market: long side -0.06% a year (Sharpe -0.35), short side 0.12% (Sharpe 0.62; positive = its names lagged the market); long share -107%. Raw: long 0.62%, short -0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.02% | -0.13 | 0.01 |
| mid | 79% | 0.04% | 0.33 | 0.01 |
| high | 55% | 0.03% | 0.26 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.014% | 25.4% | 75 |
| IRBT@2005-11-09 | IRBT | 0.013% | 23.0% | 79 |
| DBD@2004-01-02 | DBD | 0.008% | 13.5% | 60 |
| LEN@2004-01-02 | LEN | 0.007% | 13.1% | 79 |
| RJET@2004-05-27 | RJET | 0.007% | 13.0% | 21 |
| TWOU@2014-03-28 | TWOU | 0.007% | 12.2% | 34 |
| TRGP@2010-12-07 | TRGP | 0.007% | 11.7% | 64 |
| YELL@2004-01-02 | YRCW | 0.006% | 11.4% | 44 |
| ENPH@2012-03-30 | ENPH | 0.006% | 11.3% | 23 |
| CLR@2007-05-15 | CLR | 0.006% | 11.1% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00147 | 52.9% | 0.0778% | 13.8% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00100 | -64.9% | 0.0652% | 11.6% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00134 | -37.9% | 0.0508% | 9.0% |  |
| 2019-07-31 | ENPH@2012-03-30 | ENPH | 0.00139 | 30.0% | 0.0417% | 7.4% |  |
| 2019-10-30 | TUP@2004-01-02 | TUP | -0.00118 | -34.6% | 0.0409% | 7.3% |  |
| 2015-04-29 | LL@2007-11-09 | LL | 0.00198 | -19.9% | -0.0394% | -7.0% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00069 | 55.3% | -0.0380% | -6.8% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00086 | 43.4% | -0.0374% | -6.7% |  |
| 2021-11-03 | KPTI@2013-11-06 | KPTI | -0.00095 | 37.4% | -0.0354% | -6.3% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | 0.00121 | 29.3% | 0.0354% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.40 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **52,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
