# r2_fl28_rare_item_reaction_drift__sign

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; only the sign of z0 (large reactions get no extra weight); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 18% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.57 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.50 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.37 |
| residual Sharpe after momentum and reversal | 0.57 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.57 |
| rank IC x 100 | 0.15 | 0.12 |
| IC t-stat | 1.81 | 1.48 |
| P&L t-stat, gross, unsmoothed | 1.30 | 1.14 |
| Sharpe, gross, best-net half-life | -0.00 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.57** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.48 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | 0.02 | 0.02 | -0.04 | -0.05 | 0.02 | 0.06 | -0.01 | -0.04 | -0.01 | 0.00 | -0.00 | 0.02 | -0.01 | 0.01 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | 0.42 | -3.11% | 3.42% | 27.1% |
| 2 | -1.66 | 0.49 | -2.12% | 2.50% | 19.9% |
| 5 | -1.45 | 0.40 | -1.71% | 1.93% | 15.4% |
| 10 | -1.19 | 0.32 | -1.32% | 1.42% | 11.3% |
| 20 | -0.95 | 0.21 | -1.02% | 1.01% | 8.0% |
| 40 | -0.82 | 0.07 | -0.91% | 0.74% | 5.8% |
| 60 | -0.78 | -0.00 | -0.89% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.03 | 0.07 | -0.01 | 0.07 | 0.02 | 0.01 | 0.06 | 0.05 | -0.00 | -0.08 | -0.08 | -0.03 | -0.05 | -0.01 | 0.04 | 0.06 | 0.10 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.78 | -3.26 | -0.78 | -3.92 | -2.46 | -3.38 |
| 2013 | 0.13 | 0.70 | -2.00 | 0.83 | -2.65 | 0.29 | -0.67 |
| 2014 | 0.17 | 0.64 | -2.15 | 0.31 | -3.22 | 0.92 | 0.00 |
| 2015 | -0.26 | -0.98 | -3.27 | -0.94 | -3.83 | -0.19 | -1.02 |
| 2016 | 0.40 | 1.12 | -1.06 | 1.30 | -1.54 | -0.52 | -1.29 |
| 2017 | -0.09 | 0.34 | -1.98 | -0.13 | -3.13 | 0.19 | -0.65 |
| 2018 | 0.08 | 2.52 | 0.44 | 1.80 | -0.83 | 1.09 | 0.22 |
| 2019 | 0.51 | -0.25 | -2.23 | 0.05 | -2.46 | -1.28 | -2.09 |
| 2020 | 0.35 | 0.91 | -0.68 | 0.87 | -1.08 | 0.95 | 0.41 |
| 2021 | 0.15 | 0.42 | -1.60 | 0.53 | -2.00 | 0.26 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: 88% of the gross P&L (18% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.70% against 0.63%).
- Against the market: long side -0.10% a year (Sharpe -0.10), short side 0.73% (Sharpe 0.67; positive = its names lagged the market); long share -17%. Raw: long 7.74%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.03% | -0.04 | 0.30 |
| mid | 108% | 0.68% | 0.80 | 0.32 |
| high | -3% | -0.02% | -0.02 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.054% | 8.6% | 1340 |
| ADS@2004-01-02 | ADS | -0.044% | -7.1% | 2517 |
| GEB@2004-01-02 | INO | 0.043% | 6.9% | 1305 |
| PATK@2004-01-02 | PATK | -0.042% | -6.6% | 1491 |
| TRN@2004-01-02 | TRN | 0.041% | 6.6% | 2517 |
| CHGO@2004-01-02 | BJRI | -0.041% | -6.5% | 2517 |
| HOC@2004-01-02 | HFC | -0.040% | -6.3% | 2517 |
| ARIA@2004-01-02 |  | -0.040% | -6.3% | 1257 |
| CADE@2017-04-13 | CADE | 0.039% | 6.1% | 775 |
| HAL@2004-01-02 | HAL | 0.037% | 6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 230.9% | 0.2805% | 4.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00204 | 130.4% | -0.2666% | -4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00147 | 172.2% | -0.2533% | -4.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00222 | 103.9% | -0.2303% | -3.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00221 | 87.7% | -0.1942% | -3.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00196 | 96.0% | -0.1885% | -3.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00271 | -69.4% | -0.1882% | -3.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00216 | -85.4% | -0.1846% | -2.9% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00226 | 81.6% | 0.1841% | 2.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00198 | 92.6% | -0.1835% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 75% of the gross P&L (19% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.63% against 0.56%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side 0.60% (Sharpe 0.51; positive = its names lagged the market); long share -4%. Raw: long 7.81%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.09% | -0.10 | 0.30 |
| mid | 99% | 0.56% | 0.62 | 0.32 |
| high | 18% | 0.10% | 0.12 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDW@2004-01-02 | TDW | 0.049% | 8.6% | 1465 |
| CWEI@2004-01-02 |  | 0.047% | 8.4% | 1340 |
| PATK@2004-01-02 | PATK | -0.047% | -8.4% | 1491 |
| MU@2004-01-02 | MU | 0.047% | 8.3% | 2517 |
| IHP@2004-01-02 | DIN | 0.044% | 7.9% | 2517 |
| VVUS@2004-01-02 | VVUS | 0.044% | 7.7% | 628 |
| CDE@2004-01-02 | CDE | 0.042% | 7.4% | 1968 |
| MNTA@2004-06-22 |  | 0.041% | 7.3% | 2224 |
| CADE@2017-04-13 | CADE | 0.039% | 7.0% | 775 |
| ADS@2004-01-02 | ADS | -0.039% | -7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00195 | 172.2% | -0.3367% | -6.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00138 | 230.9% | 0.3181% | 5.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00195 | 130.4% | -0.2546% | -4.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00216 | 103.9% | -0.2242% | -4.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00247 | 81.4% | -0.2007% | -3.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00219 | -81.2% | 0.1779% | 3.2% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00183 | 96.0% | -0.1758% | -3.1% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00250 | -69.4% | -0.1733% | -3.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00193 | 87.7% | -0.1696% | -3.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00205 | 81.6% | 0.1673% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.12 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **22,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
