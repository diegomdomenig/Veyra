# r2_fl28_rare_item_reaction_drift__hi

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; only the rare half (u > 0.5: the follow leg); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.54 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 23% / 36% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.39 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.35 |
| residual Sharpe after momentum and reversal | 0.75 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.39 |
| rank IC x 100 | 0.16 | 0.13 |
| IC t-stat | 1.45 | 1.24 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.06 |
| Sharpe, gross, best-net half-life | 0.25 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.52 | **0.75** | 0.01 | -0.12 | 0.08 |
| unsmoothed (h0) | 0.48 | 0.78 | 0.01 | -0.16 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | 0.01 | 0.03 | -0.04 | -0.13 | 0.34 | 0.09 | 0.10 | 0.15 | -0.14 | -0.14 | -0.09 | -0.13 | 0.07 | 0.17 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.48 | -2.87% | 3.49% | 27.7% |
| 2 | -1.15 | 0.52 | -1.91% | 2.52% | 20.0% |
| 5 | -0.97 | 0.48 | -1.44% | 1.92% | 15.2% |
| 10 | -0.80 | 0.39 | -1.09% | 1.37% | 10.9% |
| 20 | -0.60 | 0.33 | -0.76% | 0.93% | 7.4% |
| 40 | -0.46 | 0.28 | -0.57% | 0.66% | 5.2% |
| 60 | -0.40 | 0.25 | -0.50% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.03 | 0.02 | -0.01 | -0.03 | -0.03 | 0.03 | 0.06 | 0.04 | -0.05 | 0.01 | -0.07 | -0.11 | -0.25 | -0.17 | -0.16 | -0.07 | 0.03 | 0.08 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.64 | -2.72 | -0.79 | -3.44 | -1.10 | -1.87 |
| 2013 | 0.35 | 1.41 | -0.91 | 1.56 | -1.41 | 1.02 | 0.17 |
| 2014 | 0.28 | 0.94 | -1.44 | 1.28 | -1.69 | 1.66 | 0.91 |
| 2015 | -0.07 | -0.02 | -1.86 | -0.23 | -2.43 | 0.51 | -0.16 |
| 2016 | 0.32 | 1.23 | -0.54 | 1.55 | -0.67 | -1.20 | -1.92 |
| 2017 | 0.13 | -0.03 | -1.80 | -0.59 | -2.82 | 0.78 | 0.06 |
| 2018 | 0.05 | 1.94 | 0.21 | 1.09 | -1.05 | 0.98 | 0.35 |
| 2019 | 0.50 | -0.79 | -2.42 | -0.67 | -2.76 | -1.34 | -2.06 |
| 2020 | 0.52 | 0.30 | -0.77 | 0.39 | -0.89 | -0.05 | -0.52 |
| 2021 | -0.23 | 1.25 | -0.26 | 1.66 | -0.28 | 1.35 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.52

- Top 1% of name-days: 63% of the gross P&L (23% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.86% against 0.86%).
- Against the market: long side 0.34% a year (Sharpe 0.27), short side 0.49% (Sharpe 0.36; positive = its names lagged the market); long share 41%. Raw: long 8.19%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.31% | 0.30 | 0.31 |
| mid | 85% | 0.73% | 0.71 | 0.33 |
| high | -21% | -0.18% | -0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.106% | 12.4% | 2285 |
| CWEI@2004-01-02 |  | 0.079% | 9.2% | 1340 |
| RUN@2015-08-05 | RUN | 0.068% | 7.9% | 1300 |
| ALNY@2004-05-28 | ALNY | -0.068% | -7.9% | 2517 |
| HAL@2004-01-02 | HAL | 0.061% | 7.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.056% | 6.5% | 985 |
| APPY@2007-08-28 | RIOT | 0.054% | 6.3% | 439 |
| MWK@2019-06-12 | ATER | 0.053% | 6.1% | 169 |
| FSLR@2006-11-17 | FSLR | -0.052% | -6.1% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.051% | -6.0% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00356 | 130.4% | -0.4649% | -5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00262 | 172.2% | -0.4517% | -5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00317 | 134.8% | 0.4278% | 5.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00363 | 103.9% | -0.3772% | -4.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00385 | 87.7% | -0.3381% | -3.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00309 | 92.7% | 0.2862% | 3.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00376 | 74.6% | -0.2802% | -3.3% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00486 | 54.5% | 0.2645% | 3.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00295 | 87.0% | 0.2569% | 3.0% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | -0.00480 | -52.0% | 0.2493% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 61% of the gross P&L (26% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.89% against 0.87%).
- Against the market: long side 0.71% a year (Sharpe 0.53), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 83%. Raw: long 8.54%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.42% | 0.37 | 0.31 |
| mid | 66% | 0.58% | 0.52 | 0.33 |
| high | -14% | -0.12% | -0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.128% | 14.7% | 2285 |
| RUN@2015-08-05 | RUN | 0.073% | 8.4% | 1300 |
| CWEI@2004-01-02 |  | 0.067% | 7.7% | 1340 |
| FSLR@2006-11-17 | FSLR | -0.060% | -6.8% | 2517 |
| HAL@2004-01-02 | HAL | 0.059% | 6.8% | 2517 |
| MWK@2019-06-12 | ATER | 0.059% | 6.8% | 169 |
| FOSL@2004-01-02 | FOSL | -0.056% | -6.4% | 2053 |
| ZGNX@2010-11-23 | ZGNX | -0.055% | -6.3% | 1574 |
| LEAF@2013-10-16 | OMF | -0.048% | -5.5% | 1784 |
| RETA@2016-05-26 | RETA | 0.048% | 5.5% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00344 | 172.2% | -0.5917% | -6.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00369 | 130.4% | -0.4807% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00317 | 134.8% | 0.4276% | 4.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00358 | 103.9% | -0.3720% | -4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00366 | 87.7% | -0.3206% | -3.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00382 | 74.6% | -0.2850% | -3.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00301 | 92.7% | 0.2793% | 3.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00346 | 77.5% | 0.2685% | 3.1% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00467 | 54.5% | 0.2543% | 2.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00379 | 66.3% | -0.2513% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.11 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **23,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
