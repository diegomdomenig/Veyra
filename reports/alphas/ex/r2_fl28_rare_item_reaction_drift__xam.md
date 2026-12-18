# r2_fl28_rare_item_reaction_drift__xam

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; annual-meeting filings left out (a 5.07 on t0-5 .. t0); held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 20% / -0% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.11 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.40 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.38 |
| residual Sharpe after momentum and reversal | 0.56 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.47 |
| rank IC x 100 | 0.24 | 0.15 |
| IC t-stat | 2.77 | 1.85 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.15 |
| Sharpe, gross, best-net half-life | 0.21 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.56** | -0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.49 | 0.56 | -0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.00 | 0.02 | -0.05 | -0.05 | -0.06 | 0.05 | -0.05 | -0.02 | 0.04 | 0.04 | 0.05 | 0.05 | -0.04 | 0.02 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 0.49 | -2.96% | 3.41% | 27.0% |
| 2 | -1.57 | 0.47 | -2.11% | 2.50% | 19.8% |
| 5 | -1.35 | 0.40 | -1.69% | 1.93% | 15.4% |
| 10 | -1.02 | 0.41 | -1.19% | 1.42% | 11.2% |
| 20 | -0.71 | 0.41 | -0.79% | 1.00% | 7.9% |
| 40 | -0.58 | 0.29 | -0.65% | 0.72% | 5.7% |
| 60 | -0.54 | 0.21 | -0.63% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.10 | 0.11 | -0.00 | 0.09 | 0.06 | 0.04 | 0.07 | 0.06 | -0.00 | -0.04 | -0.03 | -0.02 | 0.00 | 0.04 | 0.09 | 0.05 | 0.09 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.92 | -4.00 | -0.92 | -4.00 | -2.19 | -3.10 |
| 2013 | 0.25 | 1.30 | -2.06 | 1.30 | -2.06 | 0.26 | -0.64 |
| 2014 | 0.19 | 0.30 | -3.08 | 0.30 | -3.08 | 0.40 | -0.49 |
| 2015 | -0.11 | -0.20 | -2.92 | -0.20 | -2.92 | -0.14 | -0.93 |
| 2016 | 0.16 | 0.94 | -1.62 | 0.94 | -1.62 | -0.04 | -0.80 |
| 2017 | 0.27 | 0.69 | -2.10 | 0.69 | -2.10 | 0.94 | 0.10 |
| 2018 | 0.19 | 1.73 | -0.89 | 1.73 | -0.89 | 1.73 | 0.87 |
| 2019 | 0.45 | -0.31 | -2.84 | -0.31 | -2.84 | -0.86 | -1.60 |
| 2020 | 0.52 | 1.18 | -0.67 | 1.18 | -0.67 | 0.70 | 0.17 |
| 2021 | 0.27 | -0.01 | -2.36 | -0.01 | -2.36 | 0.96 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 66% of the gross P&L (20% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.76% against 0.70%).
- Against the market: long side -0.23% a year (Sharpe -0.19), short side 0.95% (Sharpe 0.79; positive = its names lagged the market); long share -32%. Raw: long 7.62%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.07% | -0.07 | 0.30 |
| mid | 69% | 0.48% | 0.51 | 0.32 |
| high | 41% | 0.28% | 0.34 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.052% | 7.5% | 1340 |
| CHGO@2004-01-02 | BJRI | -0.050% | -7.2% | 2517 |
| ANF@2004-01-02 | ANF | 0.049% | 7.1% | 2517 |
| THRX@2004-10-05 | INVA | -0.049% | -7.1% | 2517 |
| HOC@2004-01-02 | HFC | -0.048% | -6.9% | 2517 |
| MU@2004-01-02 | MU | 0.044% | 6.3% | 2517 |
| LNG@2004-01-02 | LNG | 0.043% | 6.2% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.043% | -6.1% | 1574 |
| TDW@2004-01-02 | TDW | 0.043% | 6.1% | 1465 |
| GPS@2004-01-02 | GPS | -0.042% | -6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00186 | 230.9% | 0.4300% | 6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00211 | 172.2% | -0.3628% | -5.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00205 | 130.4% | -0.2679% | -3.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00216 | 103.9% | -0.2242% | -3.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00249 | 81.4% | -0.2025% | -2.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00247 | -81.2% | 0.2004% | 2.9% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00208 | 96.0% | -0.1997% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00220 | 87.7% | -0.1927% | -2.8% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00267 | -69.4% | -0.1851% | -2.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00211 | 81.6% | 0.1724% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.16 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **23,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
