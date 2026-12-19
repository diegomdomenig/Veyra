# r2_an14_rc_valuation_vs_fundamental__h10

As main, DECAY over 10 sessions (short hold).

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 21% / 27% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.19 |
| residual Sharpe after momentum and reversal | 0.30 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.37 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 2.39 | 2.45 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.58 |
| Sharpe, gross, best-net half-life | 0.45 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.30** | 0.41 | -0.03 | 0.50 |
| unsmoothed (h0) | 0.39 | 0.47 | 0.24 | -0.27 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.12 | 0.06 | -0.05 | -0.04 | 0.67 | 0.04 | 0.30 | 0.15 | -0.28 | -0.28 | -0.25 | -0.21 | 0.23 | 0.50 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.39 | -3.81% | 5.99% | 47.5% |
| 2 | -0.44 | 0.25 | -2.16% | 3.17% | 25.2% |
| 5 | -0.30 | 0.26 | -1.20% | 2.02% | 16.0% |
| 10 | -0.15 | 0.30 | -0.52% | 1.33% | 10.6% |
| 20 | -0.06 | 0.30 | -0.19% | 0.90% | 7.1% |
| 40 | -0.06 | 0.23 | -0.19% | 0.65% | 5.2% |
| 60 | 0.16 | 0.45 | 0.43% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.11 | 0.14 | 0.12 | 0.10 | 0.13 | 0.10 | 0.08 | 0.07 | 0.09 | 0.12 | 0.09 | 0.06 | 0.02 | 0.02 | 0.04 | 0.08 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.13 | -0.21 | 3.22 | 1.92 | 0.13 | -0.21 |
| 2013 | 0.04 | 1.68 | 1.33 | 1.44 | -0.02 | 1.68 | 1.33 |
| 2014 | 0.23 | 1.78 | 1.38 | 1.20 | -0.27 | 1.78 | 1.38 |
| 2015 | -0.05 | 0.30 | -0.01 | 1.02 | -0.20 | 0.30 | -0.01 |
| 2016 | 0.18 | -1.34 | -1.64 | 0.06 | -0.76 | -1.34 | -1.64 |
| 2017 | 0.02 | 0.69 | 0.40 | -0.70 | -1.39 | 0.69 | 0.40 |
| 2018 | 0.20 | 0.20 | -0.12 | -1.82 | -2.65 | 0.20 | -0.12 |
| 2019 | 0.09 | -0.39 | -0.65 | 1.06 | 0.01 | -0.39 | -0.65 |
| 2020 | 0.12 | 0.58 | 0.37 | 0.20 | -0.68 | 0.58 | 0.37 |
| 2021 | -0.02 | 1.52 | 1.24 | -1.04 | -2.05 | 1.52 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -80% of the gross P&L (21% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.22% against 1.18%).
- Against the market: long side 0.46% a year (Sharpe 0.23), short side 0.72% (Sharpe 0.36; positive = its names lagged the market); long share 39%. Raw: long 8.32%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.12% | -0.12 | 0.15 |
| mid | 38% | 0.44% | 0.34 | 0.31 |
| high | 72% | 0.85% | 0.43 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.112% | -9.5% | 1340 |
| INTC@2004-01-02 | INTC | -0.108% | -9.2% | 2517 |
| ADT@2018-01-19 | ADT | -0.108% | -9.2% | 516 |
| NVAX@2004-01-02 | NVAX | 0.106% | 9.0% | 464 |
| AMD@2004-01-02 | AMD | 0.104% | 8.8% | 1461 |
| SQ@2015-11-19 | SQ | 0.103% | 8.7% | 1278 |
| ZM@2019-04-18 | ZM | 0.089% | 7.6% | 439 |
| NVDA@2004-01-02 | NVDA | 0.083% | 7.0% | 2517 |
| RNG@2013-09-27 | RNG | 0.081% | 6.9% | 1272 |
| ADBE@2004-01-02 | ADBE | 0.076% | 6.5% | 2403 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.03844 | -16.7% | -0.6426% | -5.5% |  |
| 2020-08-05 | NBR@2004-01-02 | NBR | 0.04550 | 13.0% | 0.5914% | 5.0% |  |
| 2014-10-16 | ENPH@2012-03-30 | ENPH | 0.03165 | 13.1% | 0.4135% | 3.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00474 | -81.2% | 0.3851% | 3.3% | yes |
| 2020-08-18 | NBR@2004-01-02 | NBR | 0.02141 | -17.0% | -0.3642% | -3.1% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00500 | 70.5% | -0.3525% | -3.0% |  |
| 2021-03-09 | BEAM@2020-02-06 | BEAM | 0.01957 | 17.9% | 0.3498% | 3.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00336 | 103.9% | -0.3496% | -3.0% |  |
| 2012-01-13 | GGC@2004-01-02 | GGC | 0.00998 | 34.5% | 0.3444% | 2.9% |  |
| 2019-11-22 | STNE@2018-10-25 | STNE | 0.01646 | 20.5% | 0.3373% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 19% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.46% against 2.40%).
- Against the market: long side 3.24% a year (Sharpe 0.73), short side -0.83% (Sharpe -0.16; positive = its names lagged the market); long share 135%. Raw: long 9.71%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.48% | 0.51 | 0.11 |
| mid | 25% | 0.61% | 0.15 | 0.26 |
| high | 13% | 0.31% | 0.07 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.377% | -15.7% | 51 |
| MGNX@2013-10-10 | MGNX | -0.316% | -13.2% | 53 |
| SPR@2006-11-21 | SPR | 0.274% | 11.4% | 191 |
| KPTI@2013-11-06 | KPTI | 0.274% | 11.4% | 46 |
| RIMM@2004-01-02 | BB | 0.252% | 10.5% | 273 |
| LYB@2010-10-14 | LYB | 0.233% | 9.7% | 172 |
| WAGE@2012-05-10 | WAGE | 0.232% | 9.7% | 10 |
| FSLR@2006-11-17 | FSLR | -0.214% | -8.9% | 230 |
| PMCS@2004-01-02 | PMCS | 0.202% | 8.4% | 19 |
| URBN@2004-01-02 | URBN | -0.202% | -8.4% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02308 | 130.4% | -3.0104% | -12.6% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.05187 | -57.4% | 2.9760% | 12.4% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.07261 | 30.5% | 2.2168% | 9.2% |  |
| 2016-09-21 | NVAX@2004-01-02 | NVAX | -0.06467 | 32.9% | -2.1260% | -8.9% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.06407 | 33.2% | 2.1245% | 8.9% |  |
| 2016-06-06 | NBR@2004-01-02 | NBR | -0.12856 | 12.6% | -1.6211% | -6.8% |  |
| 2021-01-05 | EPZM@2013-05-31 | EPZM | -0.19782 | 8.0% | -1.5885% | -6.6% |  |
| 2020-11-24 | TLRY@2018-07-19 | TLRY | -0.09086 | 17.2% | -1.5642% | -6.5% |  |
| 2016-09-01 | KPTI@2013-11-06 | KPTI | 0.12485 | 11.6% | 1.4430% | 6.0% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.04037 | 35.4% | -1.4280% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.19 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **89,189**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
