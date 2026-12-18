# r2_pm7_tug_resid_z__beta

rk(Zi) - rk(Zo) on beta- and industry-adjusted leg residuals, 12-1.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | -0.11 |
| residual Sharpe after momentum and reversal | 0.66 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.21 |
| rank IC x 100 | 0.23 | 0.32 |
| IC t-stat | 2.80 | 2.64 |
| P&L t-stat, gross, unsmoothed | 1.41 | -0.32 |
| Sharpe, gross, best-net half-life | 0.71 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.66** | 0.16 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.48 | 0.39 | 0.18 | -0.03 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.19 | 0.03 | -0.03 | -0.29 | 0.40 | 0.07 | 0.08 | 0.21 | -0.13 | -0.12 | 0.04 | -0.02 | -0.04 | 0.34 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.48 | -0.37% | 0.93% | 7.4% |
| 2 | 0.05 | 0.49 | 0.09% | 0.49% | 3.9% |
| 5 | 0.15 | 0.53 | 0.25% | 0.38% | 3.0% |
| 10 | 0.21 | 0.56 | 0.35% | 0.33% | 2.6% |
| 20 | 0.27 | 0.60 | 0.44% | 0.29% | 2.3% |
| 40 | 0.34 | 0.66 | 0.55% | 0.27% | 2.2% |
| 60 | 0.39 | 0.71 | 0.63% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.25 | 0.25 | 0.25 | 0.26 | 0.27 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.28 | 0.29 | 0.30 | 0.31 | 0.31 | 0.31 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.95 | 1.63 | 1.35 | 0.63 | 1.95 | 1.63 |
| 2013 | 0.22 | 1.87 | 1.47 | 1.39 | 0.41 | 1.87 | 1.47 |
| 2014 | 0.11 | 0.62 | 0.20 | 0.74 | -0.26 | 0.62 | 0.20 |
| 2015 | 0.23 | 0.41 | 0.02 | 0.92 | 0.05 | 0.41 | 0.02 |
| 2016 | 0.14 | 2.45 | 2.10 | 2.20 | 1.45 | 2.45 | 2.10 |
| 2017 | -0.05 | 0.83 | 0.44 | 1.09 | 0.15 | 0.83 | 0.44 |
| 2018 | 1.05 | 2.44 | 2.10 | 2.50 | 1.76 | 2.44 | 2.10 |
| 2019 | 0.27 | -0.99 | -1.30 | -0.22 | -0.94 | -0.99 | -1.30 |
| 2020 | -0.06 | -0.41 | -0.68 | -1.59 | -2.08 | -0.41 | -0.68 |
| 2021 | 0.06 | -0.30 | -0.55 | -0.74 | -1.29 | -0.30 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: 14% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.12% against 1.15%).
- Against the market: long side 0.34% a year (Sharpe 0.38), short side 0.80% (Sharpe 0.92; positive = its names lagged the market); long share 30%. Raw: long 8.21%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.88% | 1.05 | 0.35 |
| mid | 28% | 0.32% | 0.39 | 0.33 |
| high | -5% | -0.06% | -0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.042% | -3.7% | 525 |
| TGH@2007-10-10 | TGH | 0.038% | 3.3% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.034% | -2.9% | 985 |
| GME@2004-01-02 | GME | 0.033% | 2.9% | 2285 |
| W@2014-10-02 | W | 0.033% | 2.8% | 1574 |
| CVNA@2017-04-28 | CVNA | 0.032% | 2.8% | 903 |
| CGNX@2004-01-02 | CGNX | 0.030% | 2.6% | 2517 |
| NVR@2004-01-02 | NVR | 0.030% | 2.6% | 2517 |
| MU@2004-01-02 | MU | -0.029% | -2.5% | 2517 |
| BCEI@2011-12-15 |  | -0.028% | -2.4% | 1590 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00147 | 171.6% | -0.2517% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00155 | 146.0% | -0.2269% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1346% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1280% | -1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00115 | 103.9% | -0.1199% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00131 | 91.1% | -0.1198% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00064 | 170.8% | -0.1088% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00145 | 74.3% | -0.1075% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00074 | 134.8% | 0.1004% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00083 | 110.5% | 0.0917% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.78% against 0.81%).
- Against the market: long side 0.23% a year (Sharpe 0.25), short side 0.55% (Sharpe 0.61; positive = its names lagged the market); long share 30%. Raw: long 8.11%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.67% | 0.79 | 0.35 |
| mid | 48% | 0.39% | 0.46 | 0.33 |
| high | -31% | -0.25% | -0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.035% | -4.4% | 525 |
| NVAX@2004-01-02 | NVAX | -0.033% | -4.1% | 985 |
| TGH@2007-10-10 | TGH | 0.032% | 4.0% | 2517 |
| TDSC@2004-01-02 | DDD | -0.032% | -3.9% | 2434 |
| CVNA@2017-04-28 | CVNA | 0.029% | 3.6% | 903 |
| MGG@2004-01-02 | MGM | -0.028% | -3.5% | 2517 |
| W@2014-10-02 | W | 0.027% | 3.4% | 1574 |
| EDIT@2016-02-03 | EDIT | -0.026% | -3.2% | 1219 |
| RUBI@2014-04-02 | MGNI | -0.025% | -3.1% | 944 |
| BE@2018-07-25 | BE | 0.025% | 3.1% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00149 | 146.0% | -0.2181% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2179% | -2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00065 | 199.7% | -0.1295% | -1.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00134 | 91.1% | -0.1219% | -1.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00133 | 74.3% | -0.0990% | -1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00090 | 103.9% | -0.0932% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00106 | -87.3% | -0.0925% | -1.1% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00080 | 112.4% | 0.0894% | 1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00083 | 108.0% | -0.0892% | -1.1% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00143 | -62.3% | 0.0889% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.23 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **18,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
