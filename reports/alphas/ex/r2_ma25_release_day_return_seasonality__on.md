# r2_ma25_release_day_return_seasonality__on

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: the event morning's overnight residual e_on in place of e (the premium may accrue at the open; the trade is the same).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.10 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.44 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 12% / 50% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.46 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | -0.14 | 0.03 |
| residual Sharpe after momentum and reversal | 0.10 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.51 |
| rank IC x 100 | 0.05 | 0.12 |
| IC t-stat | 0.30 | 0.54 |
| P&L t-stat, gross, unsmoothed | -0.47 | 0.11 |
| Sharpe, gross, best-net half-life | 0.26 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.10 |
| best-net half-life | 20 | 10 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.27 | **0.10** | 0.07 | 0.03 | 0.08 |
| unsmoothed (h0) | -0.14 | -0.17 | 0.01 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.07 | 0.08 | -0.00 | 0.00 | 0.12 | 0.28 | -0.12 | 0.18 | 0.01 | -0.05 | -0.10 | -0.02 | -0.06 | 0.10 | 0.13 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.66 | -0.14 | -3.15% | 3.06% | 24.3% |
| 2 | -2.72 | 0.26 | -2.52% | 2.61% | 20.7% |
| 5 | -1.43 | 0.16 | -1.67% | 1.63% | 12.9% |
| 10 | -0.29 | 0.27 | -0.33% | 0.40% | 3.1% |
| 20 | -0.24 | 0.26 | -0.27% | 0.31% | 2.5% |
| 40 | -0.32 | 0.15 | -0.36% | 0.28% | 2.2% |
| 60 | -0.37 | 0.09 | -0.42% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.11 | 0.14 | -0.04 | 0.16 | 0.01 | -0.20 | -0.11 | -0.10 | 0.04 | 0.26 | 0.15 | 0.35 | 0.23 | 0.13 | -0.04 | 0.21 | -0.03 | 0.10 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.36 | -0.30 | 0.43 | -6.39 | 0.47 | -0.15 |
| 2013 | -0.02 | -1.03 | -1.78 | 0.41 | -6.44 | -1.03 | -1.56 |
| 2014 | -0.15 | -0.56 | -1.27 | -1.03 | -6.19 | -0.28 | -0.89 |
| 2015 | -0.07 | 1.12 | 0.54 | 0.29 | -6.42 | 1.00 | 0.44 |
| 2016 | -0.59 | -0.92 | -1.44 | -1.74 | -6.32 | -1.01 | -1.50 |
| 2017 | 1.01 | -0.58 | -1.15 | 1.99 | -6.38 | -0.90 | -1.42 |
| 2018 | 0.02 | 0.05 | -0.51 | -0.38 | -6.07 | -0.08 | -0.60 |
| 2019 | 0.18 | 1.73 | 1.14 | 0.52 | -5.16 | 1.82 | 1.31 |
| 2020 | 0.95 | 1.14 | 0.69 | 0.75 | -4.25 | 1.41 | 1.01 |
| 2021 | -0.81 | 0.76 | 0.26 | -1.24 | -5.08 | 0.44 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.27

- Top 1% of name-days: -100% of the gross P&L (12% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.48% against 0.31%).
- Against the market: long side 0.76% a year (Sharpe 0.96), short side -0.45% (Sharpe -0.51; positive = its names lagged the market); long share 247%. Raw: long 8.55%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.04% | -0.05 | 0.32 |
| mid | -16% | -0.05% | -0.06 | 0.32 |
| high | 129% | 0.40% | 0.52 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.119% | -38.0% | 2278 |
| ENPH@2012-03-30 | ENPH | 0.045% | 14.4% | 751 |
| BCEI@2011-12-15 |  | 0.044% | 14.0% | 1250 |
| TTWO@2004-01-02 | TTWO | 0.040% | 12.7% | 2514 |
| NVAX@2004-01-02 | NVAX | 0.038% | 12.2% | 966 |
| BBBY@2004-01-02 | BBBY | 0.037% | 11.9% | 2489 |
| PLUG@2004-01-02 | PLUG | 0.035% | 11.4% | 379 |
| LULU@2007-07-30 | LULU | 0.035% | 11.2% | 2514 |
| RUN@2015-08-05 | RUN | -0.032% | -10.3% | 962 |
| TROX@2012-06-18 | TROX | 0.032% | 10.3% | 1307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00209 | 134.8% | -0.2814% | -9.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 230.9% | 0.2516% | 8.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00224 | 103.9% | -0.2330% | -7.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00194 | 92.7% | -0.1802% | -5.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00189 | 87.7% | -0.1658% | -5.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00148 | 108.0% | -0.1601% | -5.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00210 | 67.9% | -0.1427% | -4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1332% | 4.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00215 | -60.0% | 0.1290% | 4.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1267% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 254% of the gross P&L (11% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.02% against -0.06%).
- Against the market: long side -0.11% a year (Sharpe -0.38), short side 0.05% (Sharpe 0.16; positive = its names lagged the market); long share 182%. Raw: long 1.97%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | -0.01% | -0.05 | 0.04 |
| mid | 369% | -0.22% | -0.79 | 0.04 |
| high | -290% | 0.18% | 0.66 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.024% | 39.8% | 284 |
| SYNA@2004-01-02 | SYNA | 0.018% | -29.0% | 310 |
| CATM@2007-12-11 | CATM | 0.013% | -21.8% | 260 |
| SNCR@2006-06-15 | SNCR | 0.013% | -21.5% | 199 |
| TUP@2004-01-02 | TUP | 0.013% | -21.4% | 293 |
| CPS@2013-10-17 | CPS | -0.013% | 20.7% | 130 |
| TDCw@2007-09-12 | TDC | -0.012% | 20.4% | 310 |
| OZRK@2004-01-02 | OZK | 0.012% | -20.0% | 310 |
| DCPH@2017-09-28 | DCPH | 0.012% | -19.6% | 47 |
| FOSL@2004-01-02 | FOSL | -0.012% | 19.1% | 253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1835% | 30.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00109 | 87.7% | -0.0959% | 15.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00123 | -75.5% | 0.0928% | -15.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00089 | 96.0% | -0.0852% | 14.1% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00132 | -61.9% | -0.0816% | 13.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00135 | 57.4% | -0.0777% | 12.8% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00111 | -57.2% | 0.0634% | -10.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00106 | 57.0% | 0.0607% | -10.0% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00118 | -50.3% | -0.0596% | 9.8% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | 0.00113 | -52.3% | -0.0593% | 9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.16 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **53,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
