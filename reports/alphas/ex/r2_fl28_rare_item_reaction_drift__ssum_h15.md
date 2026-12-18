# r2_fl28_rare_item_reaction_drift__ssum_h15

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's summed item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+15.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 17% / 21% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.74 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.46 |
| residual Sharpe after momentum and reversal | 0.61 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.48 |
| rank IC x 100 | 0.07 | -0.00 |
| IC t-stat | 0.92 | -0.04 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.45 |
| Sharpe, gross, best-net half-life | -0.09 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.91 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.61** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.55 | 0.61 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.01 | -0.01 | -0.02 | -0.03 | 0.02 | -0.02 | 0.00 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.04 | 0.01 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.55 | -2.05% | 2.45% | 19.4% |
| 2 | -1.62 | 0.18 | -1.85% | 1.81% | 14.4% |
| 5 | -1.60 | 0.01 | -1.73% | 1.49% | 11.9% |
| 10 | -1.32 | 0.06 | -1.37% | 1.18% | 9.3% |
| 20 | -1.03 | 0.07 | -1.05% | 0.87% | 6.9% |
| 40 | -0.89 | -0.02 | -0.93% | 0.66% | 5.2% |
| 60 | -0.86 | -0.09 | -0.92% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.02 | -0.02 | -0.06 | -0.06 | -0.11 | -0.11 | -0.05 | -0.03 | -0.03 | -0.04 | -0.01 | -0.01 | 0.03 | 0.05 | 0.08 | 0.12 | 0.13 | 0.09 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.68 | -3.26 | -0.68 | -3.26 | -1.66 | -2.55 |
| 2013 | -0.15 | -0.33 | -3.14 | -0.33 | -3.14 | -0.63 | -1.57 |
| 2014 | 0.22 | 0.67 | -2.12 | 0.67 | -2.12 | 0.69 | -0.12 |
| 2015 | -0.34 | -1.08 | -3.67 | -1.08 | -3.67 | -0.35 | -1.22 |
| 2016 | 0.06 | 1.93 | -0.42 | 1.93 | -0.42 | -0.32 | -1.07 |
| 2017 | 0.24 | 1.42 | -1.14 | 1.42 | -1.14 | 0.77 | -0.06 |
| 2018 | 0.02 | 1.08 | -1.15 | 1.08 | -1.15 | 0.18 | -0.63 |
| 2019 | 0.19 | 0.53 | -1.84 | 0.53 | -1.84 | -1.72 | -2.48 |
| 2020 | 0.35 | 0.84 | -0.80 | 0.84 | -0.80 | 0.78 | 0.20 |
| 2021 | 0.13 | 0.69 | -1.31 | 0.69 | -1.31 | 0.63 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 73% of the gross P&L (17% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.64% against 0.65%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.63% (Sharpe 0.60; positive = its names lagged the market); long share 1%. Raw: long 7.86%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.16% | 0.20 | 0.30 |
| mid | 58% | 0.37% | 0.45 | 0.32 |
| high | 18% | 0.12% | 0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.079% | 12.1% | 2285 |
| CWEI@2004-01-02 |  | 0.047% | 7.2% | 1340 |
| MGNX@2013-10-10 | MGNX | 0.046% | 7.1% | 1742 |
| ADS@2004-01-02 | ADS | -0.043% | -6.7% | 2517 |
| TRN@2004-01-02 | TRN | 0.042% | 6.5% | 2517 |
| GEB@2004-01-02 | INO | 0.041% | 6.3% | 1305 |
| IMGN@2004-01-02 | IMGN | -0.039% | -6.1% | 1508 |
| AAOI@2013-09-26 | AAOI | 0.038% | 5.9% | 1553 |
| END@2004-06-15 | END | -0.037% | -5.7% | 291 |
| CCRN@2004-01-02 | CCRN | -0.036% | -5.6% | 1320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 230.9% | 0.2715% | 4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00145 | 172.2% | -0.2492% | -3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00168 | 134.8% | 0.2260% | 3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 130.4% | 0.1852% | 2.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00187 | 92.6% | -0.1732% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00184 | 87.7% | -0.1612% | -2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00173 | 92.7% | 0.1607% | 2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00197 | -81.2% | 0.1599% | 2.5% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00154 | 103.9% | -0.1598% | -2.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00164 | 96.0% | 0.1578% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.07 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **22,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
