# r2_fl28_rare_item_reaction_drift__blend

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x (1 + z0), u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; the rarity level and the reaction together; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 15% / 19% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.45 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.45 |
| residual Sharpe after momentum and reversal | 0.59 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.54 |
| rank IC x 100 | 0.07 | 0.04 |
| IC t-stat | 0.83 | 0.41 |
| P&L t-stat, gross, unsmoothed | 1.60 | 1.45 |
| Sharpe, gross, best-net half-life | 0.57 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.59** | 0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.49 | 0.55 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.06 | 0.07 | -0.01 | -0.16 | 0.13 | 0.08 | 0.15 | 0.03 | -0.10 | -0.09 | -0.00 | -0.13 | 0.04 | 0.09 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 0.49 | -2.83% | 3.24% | 25.7% |
| 2 | -1.68 | 0.34 | -2.18% | 2.37% | 18.8% |
| 5 | -1.41 | 0.28 | -1.73% | 1.83% | 14.5% |
| 10 | -1.04 | 0.32 | -1.21% | 1.33% | 10.5% |
| 20 | -0.62 | 0.39 | -0.72% | 0.92% | 7.3% |
| 40 | -0.27 | 0.48 | -0.32% | 0.64% | 5.1% |
| 60 | -0.08 | 0.57 | -0.09% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.01 | 0.02 | 0.01 | 0.02 | 0.06 | 0.07 | 0.06 | 0.05 | -0.01 | 0.03 | 0.07 | 0.06 | 0.04 | 0.09 | 0.11 | 0.09 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -1.06 | -1.88 | 0.46 | -2.76 | -1.06 | -1.88 |
| 2013 | 0.04 | 0.45 | -0.36 | 0.74 | -2.44 | 0.45 | -0.36 |
| 2014 | 0.41 | 0.17 | -0.58 | 1.29 | -2.18 | 0.17 | -0.58 |
| 2015 | -0.12 | 1.50 | 0.92 | 0.48 | -2.53 | 1.50 | 0.92 |
| 2016 | 0.11 | 0.69 | 0.02 | -0.08 | -2.62 | 0.69 | 0.02 |
| 2017 | -0.28 | -0.30 | -1.05 | -0.43 | -3.28 | -0.30 | -1.05 |
| 2018 | 0.00 | 2.31 | 1.65 | 1.68 | -1.02 | 2.31 | 1.65 |
| 2019 | 0.55 | -0.98 | -1.63 | 0.59 | -2.00 | -0.98 | -1.63 |
| 2020 | 0.24 | 0.98 | 0.46 | 0.12 | -1.63 | 0.98 | 0.46 |
| 2021 | -0.09 | 1.10 | 0.54 | 0.55 | -1.77 | 1.10 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 16% of the gross P&L (15% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.72% against 0.68%).
- Against the market: long side 0.15% a year (Sharpe 0.20), short side 0.58% (Sharpe 0.62; positive = its names lagged the market); long share 20%. Raw: long 7.98%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.07% | -0.09 | 0.31 |
| mid | 63% | 0.43% | 0.52 | 0.32 |
| high | 47% | 0.32% | 0.44 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.084% | 12.3% | 2285 |
| DW@2004-01-02 | LCII | -0.059% | -8.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.058% | 8.4% | 985 |
| PATK@2004-01-02 | PATK | -0.057% | -8.4% | 1491 |
| STRP@2013-08-01 |  | 0.052% | 7.7% | 565 |
| TDW@2004-01-02 | TDW | 0.050% | 7.4% | 1465 |
| CWEI@2004-01-02 |  | 0.047% | 6.9% | 1340 |
| AXSM@2015-11-19 | AXSM | -0.045% | -6.6% | 695 |
| FOLD@2007-05-31 | FOLD | -0.042% | -6.2% | 1783 |
| SRNE@2013-10-25 | SRNE | 0.042% | 6.1% | 885 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00374 | 86.9% | -0.3253% | -4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00191 | 134.8% | 0.2573% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2132% | 3.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00192 | 108.0% | 0.2070% | 3.0% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00410 | 46.2% | -0.1893% | -2.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00197 | 92.6% | -0.1828% | -2.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00255 | 70.5% | -0.1796% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00188 | 92.7% | 0.1746% | 2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00175 | 98.0% | -0.1713% | -2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00187 | -81.2% | 0.1515% | 2.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 78% of the gross P&L (19% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.75% against 0.66%).
- Against the market: long side 0.14% a year (Sharpe 0.13), short side 0.55% (Sharpe 0.49; positive = its names lagged the market); long share 21%. Raw: long 7.97%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.08% | 0.08 | 0.30 |
| mid | 25% | 0.16% | 0.18 | 0.32 |
| high | 63% | 0.42% | 0.53 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.064% | 9.7% | 1951 |
| GME@2004-01-02 | GME | 0.064% | 9.7% | 2285 |
| VVUS@2004-01-02 | VVUS | 0.062% | 9.4% | 628 |
| ASTE@2004-01-02 | ASTE | -0.054% | -8.3% | 2517 |
| CWEI@2004-01-02 |  | 0.053% | 8.1% | 1340 |
| TGI@2004-01-02 | TGI | -0.049% | -7.4% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.045% | 6.8% | 1029 |
| TALO@2018-05-10 | TALO | -0.045% | -6.8% | 588 |
| YELL@2004-01-02 | YRCW | -0.044% | -6.7% | 1386 |
| PATK@2004-01-02 | PATK | -0.044% | -6.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00139 | 230.9% | -0.3221% | -4.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00171 | 172.2% | -0.2937% | -4.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00203 | 130.4% | 0.2647% | 4.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00291 | 81.4% | -0.2365% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00209 | 103.9% | 0.2176% | 3.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00201 | 96.0% | -0.1928% | -2.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00232 | -81.2% | 0.1886% | 2.9% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00201 | 87.0% | 0.1749% | 2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00190 | 87.7% | -0.1670% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00120 | 134.8% | 0.1622% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **23,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
