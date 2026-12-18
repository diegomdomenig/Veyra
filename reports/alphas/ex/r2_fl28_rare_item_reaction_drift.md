# r2_fl28_rare_item_reaction_drift

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.62 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 18% / -1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.62 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.49 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.52 | 0.42 |
| residual Sharpe after momentum and reversal | 0.62 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.57 |
| rank IC x 100 | 0.22 | 0.14 |
| IC t-stat | 2.71 | 1.75 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.26 |
| Sharpe, gross, best-net half-life | 0.05 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.54 | **0.62** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.52 | 0.60 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.00 | 0.01 | -0.04 | -0.06 | -0.01 | 0.04 | -0.02 | -0.02 | 0.01 | 0.02 | 0.01 | 0.02 | -0.02 | 0.01 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 0.52 | -2.94% | 3.39% | 26.9% |
| 2 | -1.62 | 0.54 | -2.06% | 2.49% | 19.8% |
| 5 | -1.41 | 0.44 | -1.66% | 1.93% | 15.3% |
| 10 | -1.12 | 0.38 | -1.25% | 1.42% | 11.3% |
| 20 | -0.87 | 0.29 | -0.94% | 1.01% | 8.0% |
| 40 | -0.76 | 0.13 | -0.85% | 0.74% | 5.8% |
| 60 | -0.73 | 0.05 | -0.83% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.07 | 0.08 | -0.01 | 0.07 | 0.01 | 0.03 | 0.05 | -0.00 | -0.05 | -0.08 | -0.08 | -0.04 | -0.04 | 0.01 | 0.05 | 0.05 | 0.12 | 0.18 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.65 | -3.13 | -0.71 | -3.85 | -2.29 | -3.23 |
| 2013 | 0.23 | 0.97 | -1.64 | 1.29 | -2.12 | 0.47 | -0.49 |
| 2014 | 0.22 | 0.54 | -2.21 | 0.65 | -2.92 | 0.70 | -0.20 |
| 2015 | -0.09 | -0.81 | -3.06 | -0.74 | -3.59 | -0.57 | -1.41 |
| 2016 | 0.47 | 1.25 | -0.93 | 1.54 | -1.25 | -0.06 | -0.85 |
| 2017 | 0.14 | 0.81 | -1.54 | 0.24 | -2.75 | 0.43 | -0.41 |
| 2018 | 0.04 | 2.78 | 0.67 | 2.08 | -0.59 | 1.02 | 0.18 |
| 2019 | 0.52 | -0.43 | -2.49 | -0.12 | -2.76 | -1.03 | -1.82 |
| 2020 | 0.43 | 0.72 | -0.88 | 0.77 | -1.20 | 0.74 | 0.20 |
| 2021 | 0.19 | 0.13 | -1.87 | 0.20 | -2.24 | 0.43 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.54

- Top 1% of name-days: 81% of the gross P&L (18% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.76% against 0.68%).
- Against the market: long side -0.10% a year (Sharpe -0.10), short side 0.78% (Sharpe 0.71; positive = its names lagged the market); long share -15%. Raw: long 7.75%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.05% | -0.06 | 0.30 |
| mid | 101% | 0.69% | 0.81 | 0.32 |
| high | 6% | 0.04% | 0.05 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.053% | 7.7% | 1340 |
| LXU@2004-01-02 | LXU | -0.049% | -7.1% | 1592 |
| ADS@2004-01-02 | ADS | -0.044% | -6.5% | 2517 |
| CHGO@2004-01-02 | BJRI | -0.041% | -6.0% | 2517 |
| TRN@2004-01-02 | TRN | 0.041% | 6.0% | 2517 |
| HOC@2004-01-02 | HFC | -0.040% | -5.9% | 2517 |
| GEB@2004-01-02 | INO | 0.040% | 5.8% | 1305 |
| ARIA@2004-01-02 |  | -0.039% | -5.8% | 1257 |
| HAL@2004-01-02 | HAL | 0.038% | 5.5% | 2517 |
| RUN@2015-08-05 | RUN | 0.037% | 5.5% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 230.9% | 0.2811% | 4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00152 | 172.2% | -0.2615% | -3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00200 | 130.4% | -0.2609% | -3.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00211 | 103.9% | -0.2196% | -3.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00236 | 87.7% | -0.2073% | -3.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00215 | 96.0% | -0.2059% | -3.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00245 | -81.2% | 0.1988% | 2.9% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00281 | -69.4% | -0.1947% | -2.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00222 | -85.4% | -0.1897% | -2.8% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00140 | 134.8% | 0.1886% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 50% of the gross P&L (19% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.78% against 0.70%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.72% (Sharpe 0.61; positive = its names lagged the market); long share -2%. Raw: long 7.83%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.05% | -0.06 | 0.30 |
| mid | 80% | 0.56% | 0.62 | 0.32 |
| high | 28% | 0.19% | 0.24 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.046% | 6.6% | 1340 |
| PATK@2004-01-02 | PATK | -0.044% | -6.3% | 1491 |
| THRX@2004-10-05 | INVA | -0.044% | -6.3% | 2517 |
| MNTA@2004-06-22 |  | 0.042% | 6.0% | 2224 |
| CHGO@2004-01-02 | BJRI | -0.042% | -6.0% | 2517 |
| LXU@2004-01-02 | LXU | -0.041% | -5.8% | 1592 |
| TDW@2004-01-02 | TDW | 0.040% | 5.8% | 1465 |
| ZGNX@2010-11-23 | ZGNX | -0.040% | -5.7% | 1574 |
| CZR@2012-02-08 |  | -0.040% | -5.7% | 1827 |
| NXST@2004-01-02 | NXST | -0.040% | -5.7% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00201 | 172.2% | -0.3468% | -5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 230.9% | 0.3205% | 4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00193 | 130.4% | -0.2523% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00204 | 103.9% | -0.2121% | -3.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00237 | -81.2% | 0.1927% | 2.8% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00201 | 96.0% | -0.1925% | -2.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00237 | 81.4% | -0.1925% | -2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00208 | 87.7% | -0.1824% | -2.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00258 | -69.4% | -0.1790% | -2.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00203 | 81.6% | 0.1657% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.18 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **21,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
