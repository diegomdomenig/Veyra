# r2_ma16_foreign_overnight_gap__for_c5

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form over a week: the composite exposure times the purged foreign moves of t-5 .. t-1, orthogonal to the stock's residual return over t-5 .. t-1.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.64 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 11% / -15% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.85 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.56 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.48 | 0.36 |
| residual Sharpe after momentum and reversal | 0.61 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.59 |
| rank IC x 100 | 0.22 | 0.26 |
| IC t-stat | 2.31 | 1.73 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.13 |
| Sharpe, gross, best-net half-life | 0.43 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.60 | **0.61** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.55 | 0.02 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.02 | -0.02 | -0.00 | -0.03 | 0.26 | -0.02 | 0.22 | 0.03 | -0.12 | -0.22 | -0.13 | -0.15 | 0.16 | 0.13 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.84 | 0.48 | -4.93% | 5.45% | 43.2% |
| 2 | -1.85 | 0.60 | -3.23% | 3.97% | 31.5% |
| 5 | -1.23 | 0.47 | -2.30% | 2.91% | 23.1% |
| 10 | -0.99 | 0.48 | -1.67% | 2.22% | 17.6% |
| 20 | -0.77 | 0.37 | -1.32% | 1.70% | 13.5% |
| 40 | -0.39 | 0.48 | -0.69% | 1.26% | 10.0% |
| 60 | -0.33 | 0.43 | -0.57% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.14 | 0.10 | 0.07 | 0.18 | 0.21 | 0.15 | 0.17 | 0.15 | 0.11 | 0.11 | 0.11 | -0.00 | -0.10 | 0.00 | -0.13 | 0.01 | -0.04 | 0.08 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -1.28 | -4.17 | -1.04 | -4.65 | -0.26 | -1.07 |
| 2013 | -0.21 | 0.09 | -3.63 | -0.90 | -5.08 | 1.35 | 0.39 |
| 2014 | -0.00 | 1.10 | -1.96 | 0.65 | -3.50 | 0.30 | -0.49 |
| 2015 | 0.63 | 3.84 | 1.38 | 2.48 | -1.24 | 2.91 | 2.19 |
| 2016 | -0.25 | -0.67 | -2.74 | -0.46 | -3.26 | -0.33 | -0.94 |
| 2017 | 0.47 | 1.57 | -1.13 | 1.12 | -2.94 | -0.89 | -2.12 |
| 2018 | 0.14 | 0.45 | -2.17 | 0.41 | -3.04 | -0.45 | -1.47 |
| 2019 | 0.96 | 2.33 | -0.10 | 2.43 | -0.26 | 1.00 | -0.07 |
| 2020 | 0.12 | -0.06 | -1.85 | -0.61 | -3.15 | 0.97 | 0.48 |
| 2021 | 0.18 | -0.83 | -3.26 | 0.60 | -3.36 | 0.35 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.60

- Top 1% of name-days: -13% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.05% against 0.99%).
- Against the market: long side 1.21% a year (Sharpe 1.04), short side -0.20% (Sharpe -0.18; positive = its names lagged the market); long share 120%. Raw: long 9.07%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.39% | 0.48 | 0.30 |
| mid | 49% | 0.49% | 0.58 | 0.32 |
| high | 11% | 0.11% | 0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.109% | -10.9% | 2285 |
| WLL@2004-01-02 | WLL | -0.047% | -4.8% | 2077 |
| OSTK@2004-01-02 | OSTK | 0.047% | 4.7% | 2180 |
| TDSC@2004-01-02 | DDD | -0.033% | -3.3% | 2287 |
| RRC@2004-01-02 | RRC | -0.033% | -3.3% | 2330 |
| FCEL@2004-01-02 | FCEL | -0.030% | -3.1% | 273 |
| INSM@2004-01-02 | INSM | 0.029% | 2.9% | 1739 |
| NVTL@2004-01-02 | INSG | -0.029% | -2.9% | 483 |
| CEMP@2012-02-03 | CEMP | 0.028% | 2.8% | 166 |
| DY@2004-01-02 | DY | 0.027% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00520 | 134.8% | -0.7013% | -7.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00204 | 119.6% | 0.2435% | 2.5% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00481 | 50.1% | 0.2411% | 2.4% |  |
| 2020-02-28 | OSTK@2004-01-02 | OSTK | -0.03431 | -6.4% | 0.2188% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2123% | -2.1% |  |
| 2016-11-08 | CEMP@2012-02-03 | CEMP | -0.01395 | -13.9% | 0.1934% | 1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00203 | 92.7% | -0.1883% | -1.9% |  |
| 2018-12-04 | USPH@2004-01-02 | USPH | 0.02476 | -7.5% | -0.1852% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00133 | 121.7% | 0.1623% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1501% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -17% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.84% against 0.77%).
- Against the market: long side 0.97% a year (Sharpe 0.85), short side -0.19% (Sharpe -0.17; positive = its names lagged the market); long share 125%. Raw: long 8.85%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.16% | 0.20 | 0.30 |
| mid | 55% | 0.43% | 0.53 | 0.32 |
| high | 24% | 0.19% | 0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -4.8% | 2285 |
| PBF@2012-12-13 | PBF | 0.036% | 4.7% | 1658 |
| TDSC@2004-01-02 | DDD | -0.035% | -4.5% | 2287 |
| WLL@2004-01-02 | WLL | -0.032% | -4.1% | 2077 |
| GCO@2004-01-02 | GCO | 0.031% | 4.0% | 2517 |
| WYNw@2006-07-19 | TNL | 0.028% | 3.7% | 2512 |
| MRO@2004-01-02 | MRO | 0.028% | 3.6% | 2454 |
| TROX@2012-06-18 | TROX | 0.027% | 3.5% | 1340 |
| BHE@2004-01-02 | BHE | -0.027% | -3.4% | 2517 |
| CDIS@2004-01-02 | HLX | 0.026% | 3.4% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2115% | -2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1941% | -2.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00133 | 121.7% | 0.1618% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00061 | 172.2% | 0.1051% | 1.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00159 | -61.3% | -0.0975% | -1.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00145 | 65.2% | -0.0946% | -1.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00104 | 89.7% | 0.0932% | 1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00132 | 69.2% | -0.0915% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00046 | 193.5% | 0.0898% | 1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00094 | 92.6% | 0.0871% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.29 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **33,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
