# r2_an79_sr_confirmed_move__z2_s2_unc

Unconfirmed leg of z2_s2: x = -0.5 s on covered shocks (|z[d]| >= 2) with no item, DECAY(x, d+2, 21).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.85 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 20% / -0% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.83% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.55 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.55 |
| residual Sharpe after momentum and reversal | 0.48 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.60 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 3.31 | 2.80 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.75 |
| Sharpe, gross, best-net half-life | 0.71 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.23 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.48** | -0.01 | 0.30 | 0.19 |
| unsmoothed (h0) | 0.76 | 0.33 | 0.03 | 0.50 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.22 | -0.01 | -0.07 | 0.03 | 0.21 | -0.19 | -0.29 | 0.01 | -0.17 | 0.10 | 0.18 | 0.19 | 0.15 | 0.03 | 0.23 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.76 | -1.13% | 3.18% | 25.2% |
| 2 | -0.06 | 0.74 | -0.16% | 1.98% | 15.7% |
| 5 | 0.10 | 0.77 | 0.24% | 1.45% | 11.5% |
| 10 | 0.19 | 0.77 | 0.45% | 1.09% | 8.6% |
| 20 | 0.24 | 0.71 | 0.52% | 0.79% | 6.3% |
| 40 | 0.17 | 0.56 | 0.35% | 0.59% | 4.7% |
| 60 | 0.08 | 0.45 | 0.17% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.21 | 0.19 | 0.20 | 0.18 | 0.19 | 0.17 | 0.14 | 0.17 | 0.18 | 0.16 | 0.16 | 0.17 | 0.18 | 0.15 | 0.10 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.39 | 0.43 | 0.91 | -0.75 | 1.27 | 0.65 |
| 2013 | 0.39 | 1.44 | 0.32 | 1.62 | -0.28 | 1.33 | 0.60 |
| 2014 | 0.30 | -0.41 | -1.15 | 0.08 | -1.31 | -1.00 | -1.43 |
| 2015 | -0.13 | -0.37 | -1.05 | -0.69 | -1.96 | 0.03 | -0.43 |
| 2016 | 0.40 | 1.01 | 0.30 | 1.34 | 0.08 | 0.86 | 0.34 |
| 2017 | 0.16 | 0.67 | -0.19 | 0.83 | -0.72 | 0.40 | -0.14 |
| 2018 | -0.05 | 0.52 | -0.40 | -0.24 | -1.85 | 1.00 | 0.39 |
| 2019 | 0.27 | 2.12 | 1.38 | 2.34 | 1.08 | 1.33 | 0.83 |
| 2020 | 0.13 | 0.54 | 0.15 | 0.54 | -0.07 | 1.10 | 0.78 |
| 2021 | 0.45 | 1.61 | 1.02 | 1.56 | 0.57 | 1.27 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 30% of the gross P&L (20% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.11% against 1.95%).
- Against the market: long side 1.02% a year (Sharpe 0.49), short side 0.95% (Sharpe 0.54; positive = its names lagged the market); long share 52%. Raw: long 8.87%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.36% | 0.34 | 0.15 |
| mid | 30% | 0.58% | 0.44 | 0.35 |
| high | 52% | 1.01% | 0.63 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.065% | 3.3% | 2517 |
| X@2004-01-02 | X | -0.064% | -3.3% | 2517 |
| DO@2004-01-02 | DO | 0.060% | 3.1% | 2034 |
| MEOH@2004-01-02 | MEOH | -0.059% | -3.0% | 2345 |
| MYOK@2015-10-29 |  | -0.054% | -2.8% | 516 |
| CPA@2005-12-15 | CPA | 0.049% | 2.5% | 2517 |
| CJES@2011-07-29 | CJES | 0.048% | 2.5% | 706 |
| AMC@2013-12-18 | AMC | -0.048% | -2.5% | 1356 |
| KOD@2018-10-04 | KOD | -0.047% | -2.4% | 452 |
| FIVN@2014-04-04 | FIVN | 0.046% | 2.4% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00586 | 74.1% | -0.4341% | -2.2% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00865 | 41.7% | 0.3609% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 230.9% | -0.3562% | -1.8% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00511 | 57.8% | -0.2956% | -1.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00369 | -73.5% | -0.2711% | -1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00275 | 92.6% | -0.2551% | -1.3% |  |
| 2020-09-23 | WVE@2015-11-11 | WVE | -0.00613 | -36.7% | 0.2253% | 1.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00257 | -86.4% | -0.2217% | -1.1% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00275 | 80.4% | 0.2213% | 1.1% |  |
| 2020-06-08 | CRON@2018-02-27 | CRON | -0.01022 | 21.5% | -0.2198% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 28% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.44% against 2.30%).
- Against the market: long side 0.89% a year (Sharpe 0.36), short side 1.43% (Sharpe 0.69; positive = its names lagged the market); long share 38%. Raw: long 8.74%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.45% | 0.36 | 0.15 |
| mid | 38% | 0.87% | 0.54 | 0.35 |
| high | 43% | 0.98% | 0.52 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.065% | -2.8% | 1026 |
| CRZO@2004-01-02 |  | 0.063% | 2.7% | 1146 |
| GME@2004-01-02 | GME | 0.061% | 2.7% | 711 |
| ALNY@2004-05-28 | ALNY | 0.061% | 2.6% | 1142 |
| ATRA@2014-10-16 | ATRA | 0.059% | 2.6% | 478 |
| RUBI@2014-04-02 | MGNI | 0.058% | 2.5% | 383 |
| MYOK@2015-10-29 | MYOK | -0.056% | -2.4% | 287 |
| IMGN@2004-01-02 | IMGN | -0.055% | -2.4% | 440 |
| DO@2004-01-02 | DO | 0.053% | 2.3% | 1238 |
| OXY@2004-01-02 | OXY | -0.050% | -2.2% | 1285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00675 | -62.2% | -0.4196% | -1.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00421 | 92.6% | -0.3896% | -1.7% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00611 | 53.2% | -0.3252% | -1.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00373 | 85.8% | -0.3200% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00132 | 230.9% | -0.3038% | -1.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00354 | -85.4% | 0.3022% | 1.3% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00373 | 80.4% | 0.2995% | 1.3% |  |
| 2019-01-07 | SAGE@2014-07-18 | SAGE | 0.00693 | 42.7% | 0.2958% | 1.3% |  |
| 2016-04-28 | STJ@2004-01-02 | STJ | -0.01142 | 25.6% | -0.2920% | -1.3% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00693 | 41.7% | 0.2890% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.19 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **94,817**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
