# r2_pm7_tug_resid_z

rk(Zi) - rk(Zo), Z = T-stat of the industry-relative intraday / overnight return over t-252..t-22 (catalogue main).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.78 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.82 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.87% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | -0.07 |
| residual Sharpe after momentum and reversal | 0.78 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.24 |
| rank IC x 100 | 0.25 | 0.38 |
| IC t-stat | 2.98 | 2.77 |
| P&L t-stat, gross, unsmoothed | 1.63 | -0.20 |
| Sharpe, gross, best-net half-life | 0.81 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.78** | 0.14 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.56 | 0.49 | 0.16 | -0.02 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | -0.17 | 0.03 | -0.03 | -0.28 | 0.39 | 0.09 | 0.09 | 0.18 | -0.12 | -0.13 | 0.03 | -0.06 | -0.04 | 0.31 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.56 | -0.28% | 0.94% | 7.5% |
| 2 | 0.12 | 0.58 | 0.19% | 0.49% | 3.9% |
| 5 | 0.22 | 0.61 | 0.35% | 0.38% | 3.0% |
| 10 | 0.28 | 0.65 | 0.45% | 0.33% | 2.6% |
| 20 | 0.35 | 0.69 | 0.55% | 0.30% | 2.3% |
| 40 | 0.43 | 0.76 | 0.67% | 0.28% | 2.2% |
| 60 | 0.48 | 0.81 | 0.76% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.25 | 0.26 | 0.26 | 0.27 | 0.28 | 0.29 | 0.30 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.32 | 0.33 | 0.33 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.93 | 1.60 | 1.38 | 0.65 | 1.93 | 1.60 |
| 2013 | 0.23 | 1.91 | 1.51 | 1.45 | 0.46 | 1.91 | 1.51 |
| 2014 | 0.13 | 0.97 | 0.54 | 0.99 | -0.06 | 0.97 | 0.54 |
| 2015 | 0.22 | 0.48 | 0.08 | 0.90 | 0.01 | 0.48 | 0.08 |
| 2016 | 0.17 | 2.41 | 2.06 | 2.13 | 1.37 | 2.41 | 2.06 |
| 2017 | -0.05 | 0.76 | 0.38 | 0.92 | 0.01 | 0.76 | 0.38 |
| 2018 | 1.19 | 2.80 | 2.47 | 2.88 | 2.15 | 2.80 | 2.47 |
| 2019 | 0.34 | -0.61 | -0.90 | 0.18 | -0.53 | -0.61 | -0.90 |
| 2020 | -0.06 | -0.47 | -0.77 | -1.61 | -2.13 | -0.47 | -0.77 |
| 2021 | -0.04 | -0.45 | -0.74 | -1.17 | -1.88 | -0.45 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.25% against 1.28%).
- Against the market: long side 0.40% a year (Sharpe 0.45), short side 0.87% (Sharpe 1.01; positive = its names lagged the market); long share 31%. Raw: long 8.27%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.93% | 1.11 | 0.35 |
| mid | 30% | 0.39% | 0.47 | 0.33 |
| high | -3% | -0.04% | -0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.048% | -3.7% | 525 |
| TGH@2007-10-10 | TGH | 0.040% | 3.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.039% | -3.0% | 985 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.8% | 903 |
| W@2014-10-02 | W | 0.035% | 2.7% | 1574 |
| CGNX@2004-01-02 | CGNX | 0.030% | 2.4% | 2517 |
| MOXC@2016-11-15 | MOXC | -0.030% | -2.4% | 85 |
| MU@2004-01-02 | MU | -0.030% | -2.3% | 2517 |
| TEAM@2015-12-10 | TEAM | 0.028% | 2.2% | 1279 |
| NVR@2004-01-02 | NVR | 0.028% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00150 | 171.6% | -0.2570% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00150 | 146.0% | -0.2194% | -1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00191 | 74.3% | -0.1421% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1368% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1226% | -1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00110 | 103.9% | -0.1144% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00116 | 91.1% | -0.1058% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00110 | 95.2% | -0.1047% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00061 | 170.8% | -0.1037% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00068 | 145.0% | 0.0990% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -6% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.88% against 0.91%).
- Against the market: long side 0.27% a year (Sharpe 0.30), short side 0.62% (Sharpe 0.71; positive = its names lagged the market); long share 30%. Raw: long 8.14%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.72% | 0.83 | 0.35 |
| mid | 48% | 0.43% | 0.53 | 0.33 |
| high | -27% | -0.24% | -0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.038% | -4.1% | 525 |
| TGH@2007-10-10 | TGH | 0.036% | 4.0% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | -3.8% | 985 |
| CVNA@2017-04-28 | CVNA | 0.031% | 3.5% | 903 |
| TDSC@2004-01-02 | DDD | -0.030% | -3.2% | 2434 |
| W@2014-10-02 | W | 0.029% | 3.2% | 1574 |
| MGG@2004-01-02 | MGM | -0.028% | -3.0% | 2517 |
| CONN@2004-01-02 | CONN | 0.026% | 2.8% | 1970 |
| EDIT@2016-02-03 | EDIT | -0.025% | -2.8% | 1219 |
| BE@2018-07-25 | BE | 0.025% | 2.8% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2185% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1951% | -2.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00181 | 74.3% | -0.1345% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1295% | -1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00119 | 91.1% | -0.1086% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00108 | -87.3% | -0.0946% | -1.0% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00086 | 108.0% | -0.0933% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00076 | 120.1% | 0.0910% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00087 | 103.9% | -0.0899% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00077 | 112.4% | 0.0868% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.25 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **17,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
