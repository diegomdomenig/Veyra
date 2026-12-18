# r2_ps3_rev_open_to_open__loud

Catalogue main only where today's 09:30-15:30 dollar volume is at or above the median of its own norm (mirror of __quiet).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.57 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.94 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.60% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.64 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.68 | 0.32 |
| residual Sharpe after momentum and reversal | 0.57 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.68 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 1.51 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.04 |
| Sharpe, gross, best-net half-life | 0.47 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.71 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.91 | **0.57** | -0.09 | 0.77 | 0.78 |
| unsmoothed (h0) | 0.68 | 0.24 | 0.03 | 0.50 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.32 | -0.07 | -0.08 | 0.06 | 0.19 | -0.63 | -0.43 | -0.22 | -0.29 | 0.29 | 0.37 | 0.28 | 0.27 | -0.16 | 0.71 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.58 | 0.68 | -17.05% | 18.89% | 149.9% |
| 2 | -1.85 | 0.90 | -6.12% | 8.85% | 70.3% |
| 5 | -0.82 | 0.91 | -2.71% | 5.46% | 43.4% |
| 10 | -0.34 | 0.89 | -1.11% | 3.76% | 29.9% |
| 20 | -0.14 | 0.73 | -0.47% | 2.61% | 20.8% |
| 40 | -0.13 | 0.47 | -0.46% | 1.86% | 14.7% |
| 60 | -0.17 | 0.32 | -0.62% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.02 | 0.16 | -0.02 | -0.05 | 0.02 | -0.06 | 0.03 | -0.16 | 0.06 | 0.11 | 0.04 | 0.14 | -0.02 | -0.09 | 0.03 | 0.01 | 0.01 | -0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 2.24 | -0.96 | 3.00 | -7.08 | 2.22 | 1.33 |
| 2013 | 0.06 | 0.39 | -3.48 | 0.03 | -12.16 | -0.50 | -1.52 |
| 2014 | 0.27 | 0.03 | -2.31 | -1.04 | -10.07 | -0.45 | -1.21 |
| 2015 | 0.31 | 0.39 | -1.91 | 0.73 | -6.89 | -0.92 | -1.47 |
| 2016 | -0.09 | 1.08 | -1.63 | 0.52 | -7.50 | 1.85 | 0.96 |
| 2017 | 0.36 | 0.63 | -2.36 | 1.36 | -7.94 | -0.01 | -0.78 |
| 2018 | 0.37 | 1.60 | -1.21 | 1.83 | -7.04 | -0.26 | -1.00 |
| 2019 | -0.41 | 0.27 | -2.22 | -1.62 | -10.29 | 1.37 | 0.68 |
| 2020 | 0.25 | 1.86 | 1.08 | 1.66 | -1.45 | 0.84 | 0.53 |
| 2021 | -0.26 | 0.74 | -0.61 | 0.20 | -4.27 | 0.87 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.91

- Top 1% of name-days: 75% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.04% against 3.00%).
- Against the market: long side 1.60% a year (Sharpe 0.97), short side 1.41% (Sharpe 0.75; positive = its names lagged the market); long share 53%. Raw: long 9.47%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.50% | 0.44 | 0.32 |
| mid | 41% | 1.24% | 0.90 | 0.34 |
| high | 42% | 1.26% | 0.81 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.036% | 1.2% | 2517 |
| VECO@2004-01-02 | VECO | 0.034% | 1.1% | 2517 |
| BTE@2006-03-27 | BTE | -0.032% | -1.1% | 959 |
| TSLA@2010-06-29 | TSLA | -0.030% | -1.0% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.030% | -1.0% | 2377 |
| MED@2004-01-02 | MED | -0.030% | -1.0% | 2517 |
| LE@2014-04-07 | LE | 0.029% | 1.0% | 1666 |
| ENPH@2012-03-30 | ENPH | -0.028% | -0.9% | 870 |
| RUTH@2005-08-09 | RUTH | 0.028% | 0.9% | 721 |
| MGNX@2013-10-10 | MGNX | 0.028% | 0.9% | 1707 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00175 | 171.6% | 0.2997% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2185% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00187 | 99.8% | 0.1864% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00156 | 112.4% | -0.1758% | -0.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00239 | 71.6% | -0.1709% | -0.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00224 | -75.9% | 0.1700% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00169 | 95.2% | -0.1607% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00167 | 95.1% | -0.1586% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00180 | 81.1% | -0.1463% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00083 | 170.8% | 0.1413% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.02% against 2.08%).
- Against the market: long side 0.93% a year (Sharpe 0.56), short side 1.15% (Sharpe 0.54; positive = its names lagged the market); long share 45%. Raw: long 8.81%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.55% | 0.41 | 0.32 |
| mid | 47% | 0.98% | 0.68 | 0.34 |
| high | 26% | 0.55% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.062% | 3.0% | 242 |
| SGEN@2004-01-02 | SGEN | -0.049% | -2.3% | 1273 |
| ACHC@2011-11-01 | ACHC | 0.043% | 2.1% | 1110 |
| ROLL@2005-08-10 | ROLL | 0.041% | 2.0% | 1354 |
| LCI@2004-01-02 | LCI | 0.041% | 1.9% | 655 |
| LACO@2004-01-02 | GDEN | 0.039% | 1.9% | 243 |
| AG@2010-12-15 | AG | 0.039% | 1.9% | 1075 |
| FLXN@2014-02-12 |  | 0.038% | 1.8% | 574 |
| AMD@2004-01-02 | AMD | -0.038% | -1.8% | 845 |
| PCR@2004-01-02 | TPC | 0.037% | 1.8% | 1238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00194 | 168.1% | 0.3266% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00163 | 193.5% | 0.3155% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00171 | 171.6% | 0.2933% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00190 | 130.4% | -0.2472% | -1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00219 | 99.8% | 0.2182% | 1.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00351 | 55.7% | -0.1954% | -0.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00298 | 65.2% | 0.1939% | 0.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00255 | -72.0% | -0.1836% | -0.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00244 | 74.1% | 0.1808% | 0.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00264 | 67.9% | 0.1795% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.16 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **7,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
