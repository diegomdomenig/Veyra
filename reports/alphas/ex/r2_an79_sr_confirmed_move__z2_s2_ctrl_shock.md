# r2_an79_sr_confirmed_move__z2_s2_ctrl_shock

Control for z2_s2: x = s on every shock (|z[d]| >= 2), DECAY(x, d+2, 21), gated z.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.66 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.51 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.29 / -0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 14% / -8% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.08 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0025 / -2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.33% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.66 | -0.44 |
| residual Sharpe after momentum and reversal | -0.51 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.26 |
| rank IC x 100 | -0.19 | -0.22 |
| IC t-stat | -2.08 | -1.95 |
| P&L t-stat, gross, unsmoothed | -1.83 | -1.40 |
| Sharpe, gross, best-net half-life | -0.26 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.26 | **-0.51** | 0.39 | -0.15 | 0.52 |
| unsmoothed (h0) | -0.66 | -0.17 | 0.03 | -0.56 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.27 | 0.09 | 0.07 | -0.04 | -0.16 | 0.61 | 0.18 | 0.15 | 0.27 | -0.29 | -0.32 | -0.31 | -0.28 | 0.12 | 0.58 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.66 | -5.20% | 3.03% | 24.0% |
| 2 | -1.51 | -0.68 | -3.97% | 1.93% | 15.3% |
| 5 | -1.38 | -0.70 | -3.37% | 1.43% | 11.3% |
| 10 | -1.23 | -0.67 | -2.89% | 1.08% | 8.5% |
| 20 | -1.01 | -0.57 | -2.41% | 0.80% | 6.3% |
| 40 | -0.74 | -0.39 | -1.84% | 0.61% | 4.8% |
| 60 | -0.57 | -0.26 | -1.46% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.18 | -0.18 | -0.18 | -0.17 | -0.17 | -0.15 | -0.14 | -0.16 | -0.12 | -0.10 | -0.06 | -0.09 | -0.11 | -0.08 | -0.06 | -0.06 | -0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.82 | -1.21 | -1.39 | -3.44 | -0.82 | -1.21 |
| 2013 | -0.05 | 0.67 | 0.22 | 0.75 | -1.57 | 0.67 | 0.22 |
| 2014 | -0.16 | 0.98 | 0.64 | 0.32 | -1.08 | 0.98 | 0.64 |
| 2015 | 0.39 | 0.38 | 0.09 | 1.38 | -0.03 | 0.38 | 0.09 |
| 2016 | -0.63 | -1.84 | -2.21 | -1.46 | -2.98 | -1.84 | -2.21 |
| 2017 | 0.01 | -0.03 | -0.39 | 0.20 | -1.56 | -0.03 | -0.39 |
| 2018 | -0.02 | 0.39 | 0.03 | -1.02 | -3.06 | 0.39 | 0.03 |
| 2019 | -0.36 | -1.04 | -1.36 | -1.27 | -2.69 | -1.04 | -1.36 |
| 2020 | -0.35 | -0.58 | -0.76 | -1.26 | -1.80 | -0.58 | -0.76 |
| 2021 | -0.49 | -0.45 | -0.79 | -1.92 | -2.95 | -0.45 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.26

- Top 1% of name-days: 81% of the gross P&L (14% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.73% against -0.68%).
- Against the market: long side -0.34% a year (Sharpe -0.26), short side -0.33% (Sharpe -0.23; positive = its names lagged the market); long share 51%. Raw: long 7.52%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.08% | -0.08 | 0.33 |
| mid | 41% | -0.28% | -0.25 | 0.34 |
| high | 47% | -0.32% | -0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | -0.041% | 6.1% | 270 |
| BTE@2006-03-27 | BTE | 0.036% | -5.4% | 943 |
| MSTR@2004-01-02 | MSTR | 0.034% | -5.0% | 2517 |
| ZONA@2004-01-02 | RPRX | -0.033% | 4.9% | 671 |
| NVDA@2004-01-02 | NVDA | 0.032% | -4.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.030% | 4.4% | 970 |
| MYOV@2016-10-27 | MYOV | -0.029% | 4.3% | 456 |
| FOSL@2004-01-02 | FOSL | 0.029% | -4.3% | 2053 |
| SPWRA@2008-09-30 | SPWR | 0.027% | -4.0% | 2323 |
| CCw@2015-06-19 | CC | 0.027% | -4.0% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00146 | 172.2% | 0.2512% | -3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2190% | 3.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00223 | -75.9% | 0.1695% | -2.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00176 | 95.9% | -0.1692% | 2.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00220 | 76.3% | -0.1677% | 2.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00202 | -82.8% | -0.1671% | 2.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00199 | 74.1% | 0.1474% | -2.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00137 | 103.9% | 0.1427% | -2.1% |  |
| 2017-09-28 | HIIQ@2013-02-08 | HIIQ | -0.00585 | -24.2% | 0.1415% | -2.1% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | 0.00283 | 47.1% | 0.1333% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.66

- Top 1% of name-days: 39% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.73 (return a year -2.07% against -1.92%).
- Against the market: long side -1.04% a year (Sharpe -0.66), short side -0.89% (Sharpe -0.50; positive = its names lagged the market); long share 54%. Raw: long 6.83%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.67% | -0.56 | 0.33 |
| mid | 28% | -0.53% | -0.42 | 0.33 |
| high | 37% | -0.72% | -0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | -0.045% | 2.3% | 1163 |
| CARA@2014-01-31 | CARA | -0.044% | 2.3% | 793 |
| OSTK@2004-01-02 | OSTK | 0.041% | -2.1% | 1201 |
| SGMO@2004-01-02 | SGMO | -0.034% | 1.8% | 1191 |
| PCR@2004-01-02 | TPC | -0.033% | 1.7% | 1422 |
| SDRL@2010-04-15 | SDRL | 0.033% | -1.7% | 858 |
| CRZO@2004-01-02 |  | -0.032% | 1.7% | 1350 |
| AMC@2013-12-18 | AMC | 0.032% | -1.7% | 904 |
| AXK@2004-01-02 | AXDX | 0.031% | -1.6% | 809 |
| MXWL@2004-01-02 | MXWL | 0.031% | -1.6% | 569 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00286 | 95.2% | 0.2720% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00279 | -84.5% | -0.2360% | 1.2% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00316 | 74.6% | -0.2357% | 1.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00250 | 87.0% | -0.2172% | 1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00207 | 92.6% | 0.1919% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00108 | 172.2% | 0.1859% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00164 | 112.4% | 0.1848% | -1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00245 | 74.3% | 0.1818% | -0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00214 | 84.4% | 0.1802% | -0.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00255 | -69.2% | 0.1761% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.17 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **94,845**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
