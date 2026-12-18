# r2_ma26_aday_beta_spread__daily

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: every session: the spread as a standing characteristic.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.49 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.39 | 0.37 |
| residual Sharpe after momentum and reversal | 0.71 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.51 |
| rank IC x 100 | 0.24 | 0.27 |
| IC t-stat | 3.06 | 2.75 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.22 |
| Sharpe, gross, best-net half-life | 0.61 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.25 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.71** | -0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.39 | 0.48 | -0.06 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.13 | -0.04 | 0.09 | -0.21 | -0.06 | 0.06 | -0.03 | 0.01 | 0.06 | 0.04 | 0.01 | 0.00 | -0.20 | 0.10 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.39 | -0.16% | 0.57% | 4.5% |
| 2 | 0.04 | 0.41 | 0.07% | 0.36% | 2.9% |
| 5 | 0.12 | 0.46 | 0.20% | 0.31% | 2.4% |
| 10 | 0.17 | 0.49 | 0.28% | 0.28% | 2.2% |
| 20 | 0.21 | 0.53 | 0.34% | 0.26% | 2.0% |
| 40 | 0.26 | 0.58 | 0.40% | 0.25% | 2.0% |
| 60 | 0.28 | 0.61 | 0.43% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.25 | 0.24 | 0.27 | 0.26 | 0.26 | 0.28 | 0.27 | 0.28 | 0.29 | 0.29 | 0.29 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.66 | 0.27 | 0.25 | -0.41 | 0.66 | 0.27 |
| 2013 | 0.15 | -0.88 | -1.42 | -0.73 | -1.47 | -0.88 | -1.42 |
| 2014 | 0.38 | 1.07 | 0.63 | 0.85 | 0.10 | 1.07 | 0.63 |
| 2015 | 0.00 | 0.36 | -0.07 | -0.09 | -0.94 | 0.36 | -0.07 |
| 2016 | -0.23 | -0.22 | -0.52 | -0.44 | -0.84 | -0.22 | -0.52 |
| 2017 | 0.14 | -0.07 | -0.46 | -0.10 | -0.62 | -0.07 | -0.46 |
| 2018 | 0.97 | 3.08 | 2.74 | 2.66 | 2.03 | 3.08 | 2.74 |
| 2019 | 0.08 | 0.30 | -0.12 | 0.02 | -0.71 | 0.30 | -0.12 |
| 2020 | 0.25 | 1.14 | 0.90 | 0.88 | 0.55 | 1.14 | 0.90 |
| 2021 | 0.33 | 0.19 | -0.07 | 0.35 | 0.06 | 0.19 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: -60% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.94% against 0.92%).
- Against the market: long side 0.92% a year (Sharpe 0.90), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.78%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.72% | 0.80 | 0.33 |
| mid | 1% | 0.01% | 0.01 | 0.33 |
| high | 21% | 0.19% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.051% | -5.5% | 2430 |
| NVAX@2004-01-02 | NVAX | -0.046% | -5.0% | 985 |
| ALGN@2004-01-02 | ALGN | -0.037% | -4.0% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.031% | -3.3% | 442 |
| GME@2004-01-02 | GME | -0.030% | -3.3% | 2285 |
| LYV@2005-12-22 | LYV | 0.030% | 3.2% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.029% | -3.2% | 2517 |
| TDG@2006-03-15 | TDG | 0.029% | 3.1% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.029% | 3.1% | 442 |
| GEVA@2011-11-04 |  | 0.029% | 3.1% | 448 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00144 | 112.2% | 0.1615% | 1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00111 | 114.4% | -0.1269% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00056 | 193.5% | -0.1086% | -1.2% |  |
| 2020-03-24 | APYw@2018-04-27 | APY | -0.00245 | 38.7% | -0.0947% | -1.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00141 | 65.8% | 0.0928% | 1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00105 | 87.3% | -0.0921% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00075 | 120.1% | -0.0901% | -1.0% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00186 | 47.5% | 0.0885% | 1.0% |  |
| 2020-03-16 | APYw@2018-04-27 | APY | -0.00268 | -32.9% | 0.0880% | 1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00127 | 68.6% | 0.0871% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -65% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.68% against 0.65%).
- Against the market: long side 0.84% a year (Sharpe 0.75), short side -0.18% (Sharpe -0.19; positive = its names lagged the market); long share 127%. Raw: long 8.70%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.53% | 0.55 | 0.33 |
| mid | 9% | 0.06% | 0.06 | 0.33 |
| high | 11% | 0.07% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.044% | -6.7% | 2430 |
| NVAX@2004-01-02 | NVAX | -0.043% | -6.5% | 985 |
| PENN@2004-01-02 | PENN | -0.036% | -5.5% | 2517 |
| LYV@2005-12-22 | LYV | 0.030% | 4.6% | 2517 |
| HRIw@2016-06-20 | HRI | 0.029% | 4.5% | 895 |
| TDG@2006-03-15 | TDG | 0.028% | 4.3% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.027% | 4.2% | 1227 |
| ALGN@2004-01-02 | ALGN | -0.027% | -4.1% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.027% | -4.1% | 2517 |
| CSC@2004-01-02 |  | -0.027% | -4.1% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1462% | -2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00101 | 112.2% | 0.1128% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00050 | 193.5% | -0.0964% | -1.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00147 | 65.2% | -0.0960% | -1.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00140 | 65.8% | 0.0919% | 1.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00105 | 87.3% | -0.0914% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00050 | 170.8% | 0.0859% | 1.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00079 | 108.3% | -0.0857% | -1.3% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.00186 | -46.0% | 0.0856% | 1.3% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00140 | 60.8% | -0.0850% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.08 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **63,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
