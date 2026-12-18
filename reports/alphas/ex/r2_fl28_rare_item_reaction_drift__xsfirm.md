# r2_fl28_rare_item_reaction_drift__xsfirm

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; rarity measured against the universe's rate (firm surprisal minus the universe-only surprisal: unusual for this firm, not rare in general); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.41 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 18% / -41% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.82 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -1.68 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.32 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.26 | 0.20 |
| residual Sharpe after momentum and reversal | 0.41 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.45 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 1.30 | 1.16 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.64 |
| Sharpe, gross, best-net half-life | -0.09 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.89 | -0.99 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.41** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.31 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.05 | 0.01 | -0.01 | -0.06 | 0.03 | -0.00 | 0.03 | -0.01 | -0.02 | 0.03 | 0.04 | 0.03 | -0.02 | 0.02 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 0.26 | -3.29% | 3.39% | 26.9% |
| 2 | -1.82 | 0.36 | -2.29% | 2.49% | 19.8% |
| 5 | -1.58 | 0.28 | -1.85% | 1.93% | 15.3% |
| 10 | -1.31 | 0.19 | -1.46% | 1.42% | 11.3% |
| 20 | -1.08 | 0.08 | -1.16% | 1.00% | 8.0% |
| 40 | -0.93 | -0.02 | -1.01% | 0.73% | 5.8% |
| 60 | -0.89 | -0.09 | -0.99% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.06 | -0.04 | -0.02 | -0.07 | -0.10 | -0.02 | -0.03 | -0.04 | -0.05 | -0.07 | 0.03 | 0.06 | 0.03 | 0.07 | 0.07 | 0.10 | 0.17 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.95 | -3.48 | -0.93 | -4.07 | -2.36 | -3.33 |
| 2013 | 0.13 | 0.62 | -1.82 | 0.87 | -2.34 | -0.45 | -1.40 |
| 2014 | 0.28 | 0.27 | -2.54 | 0.02 | -3.62 | 0.01 | -0.99 |
| 2015 | -0.46 | -0.50 | -2.91 | -0.78 | -3.86 | -0.68 | -1.50 |
| 2016 | 0.29 | 2.20 | 0.09 | 1.59 | -1.08 | 1.04 | 0.22 |
| 2017 | -0.25 | 0.31 | -2.40 | -0.13 | -3.70 | 0.38 | -0.49 |
| 2018 | 0.09 | 2.00 | -0.15 | 2.02 | -0.74 | 1.20 | 0.28 |
| 2019 | 0.33 | -0.88 | -3.06 | -0.28 | -2.96 | -1.15 | -1.95 |
| 2020 | 0.66 | 0.07 | -1.56 | -0.01 | -1.93 | -0.16 | -0.74 |
| 2021 | 0.05 | 0.28 | -1.48 | 0.12 | -2.05 | 0.77 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: 100% of the gross P&L (18% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.60% against 0.45%).
- Against the market: long side -0.24% a year (Sharpe -0.23), short side 0.68% (Sharpe 0.63; positive = its names lagged the market); long share -55%. Raw: long 7.61%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.03% | 0.04 | 0.30 |
| mid | 124% | 0.56% | 0.66 | 0.32 |
| high | -31% | -0.14% | -0.18 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.114% | -25.2% | 2285 |
| LXU@2004-01-02 | LXU | -0.054% | -12.0% | 1592 |
| MGNX@2013-10-10 | MGNX | -0.052% | -11.6% | 1742 |
| CWEI@2004-01-02 |  | 0.046% | 10.3% | 1340 |
| CHGO@2004-01-02 | BJRI | -0.045% | -9.9% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.041% | -9.2% | 2517 |
| EBS@2006-11-15 | EBS | -0.040% | -8.9% | 2517 |
| CADE@2017-04-13 | CADE | 0.039% | 8.6% | 775 |
| SM@2004-01-02 | SM | 0.038% | 8.4% | 2307 |
| TDW@2004-01-02 | TDW | 0.037% | 8.1% | 1465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00269 | 134.8% | -0.3623% | -8.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2800% | -6.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00212 | 130.4% | -0.2760% | -6.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00280 | 92.7% | -0.2595% | -5.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00222 | 103.9% | -0.2307% | -5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00130 | 172.2% | 0.2246% | 5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00228 | 87.7% | -0.2002% | -4.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00235 | 81.4% | -0.1911% | -4.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00270 | -69.4% | -0.1870% | -4.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00229 | -81.2% | 0.1860% | 4.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 34% of the gross P&L (19% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.50% against 0.35%).
- Against the market: long side -0.18% a year (Sharpe -0.16), short side 0.53% (Sharpe 0.46; positive = its names lagged the market); long share -52%. Raw: long 7.67%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.12% | 0.13 | 0.30 |
| mid | 113% | 0.40% | 0.43 | 0.32 |
| high | -46% | -0.16% | -0.20 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.128% | -36.4% | 2285 |
| SM@2004-01-02 | SM | 0.059% | 16.9% | 2307 |
| IVC@2004-01-02 | IVC | 0.050% | 14.2% | 1761 |
| AAOI@2013-09-26 | AAOI | -0.048% | -13.7% | 1553 |
| CHGO@2004-01-02 | BJRI | -0.047% | -13.5% | 2517 |
| LXU@2004-01-02 | LXU | -0.047% | -13.3% | 1592 |
| CWEI@2004-01-02 |  | 0.045% | 12.9% | 1340 |
| TDW@2004-01-02 | TDW | 0.045% | 12.7% | 1465 |
| ERI@2014-09-22 | CZR | 0.044% | 12.6% | 1177 |
| PATK@2004-01-02 | PATK | -0.044% | -12.6% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 230.9% | -0.3181% | -9.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00185 | 172.2% | 0.3180% | 9.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00216 | 134.8% | -0.2910% | -8.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00212 | 130.4% | -0.2762% | -7.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00257 | 92.7% | -0.2382% | -6.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00214 | 103.9% | -0.2219% | -6.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00229 | 81.4% | -0.1862% | -5.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00229 | -81.2% | 0.1860% | 5.3% | yes |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00307 | 57.4% | -0.1765% | -5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00201 | 87.7% | -0.1759% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **22,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
