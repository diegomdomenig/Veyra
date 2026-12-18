# r2_fl28_rare_item_reaction_drift__blend05

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x (1 + z0 / 2), u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; the rarity level and half the reaction; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 19% / 13% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.67 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.91 |
| residual Sharpe after momentum and reversal | 0.97 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.95 |
| rank IC x 100 | 0.06 | 0.03 |
| IC t-stat | 0.64 | 0.38 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.89 |
| Sharpe, gross, best-net half-life | 0.63 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.97** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.92 | 0.97 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.07 | 0.09 | -0.02 | -0.16 | 0.14 | 0.10 | 0.18 | 0.06 | -0.11 | -0.12 | -0.01 | -0.15 | 0.05 | 0.11 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.67 | 0.92 | -2.21% | 3.18% | 25.2% |
| 2 | -1.45 | 0.53 | -1.88% | 2.32% | 18.4% |
| 5 | -1.34 | 0.30 | -1.66% | 1.78% | 14.1% |
| 10 | -1.03 | 0.27 | -1.22% | 1.28% | 10.2% |
| 20 | -0.60 | 0.35 | -0.71% | 0.87% | 6.9% |
| 40 | -0.20 | 0.50 | -0.24% | 0.60% | 4.7% |
| 60 | 0.02 | 0.63 | 0.02% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | -0.02 | -0.04 | -0.05 | -0.03 | -0.00 | 0.01 | -0.01 | -0.01 | -0.01 | 0.01 | 0.02 | 0.00 | 0.04 | 0.05 | 0.06 | 0.04 | 0.03 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.14 | -3.09 | 0.14 | -3.09 | -0.74 | -1.48 |
| 2013 | -0.04 | 1.15 | -2.10 | 1.15 | -2.10 | 0.11 | -0.67 |
| 2014 | 0.45 | 1.73 | -1.88 | 1.73 | -1.88 | 0.48 | -0.24 |
| 2015 | -0.08 | 0.88 | -2.09 | 0.88 | -2.09 | 2.08 | 1.53 |
| 2016 | 0.06 | 0.48 | -2.04 | 0.48 | -2.04 | 0.37 | -0.23 |
| 2017 | -0.18 | 0.94 | -1.84 | 0.94 | -1.84 | -0.30 | -1.02 |
| 2018 | 0.20 | 0.98 | -1.63 | 0.98 | -1.63 | 1.87 | 1.24 |
| 2019 | 0.26 | 1.07 | -1.64 | 1.07 | -1.64 | -0.54 | -1.14 |
| 2020 | 0.02 | 0.39 | -1.38 | 0.39 | -1.38 | 1.15 | 0.63 |
| 2021 | 0.09 | 1.87 | -0.31 | 1.87 | -0.31 | 0.95 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 84% of the gross P&L (19% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.23% against 1.22%).
- Against the market: long side 0.44% a year (Sharpe 0.39), short side 0.83% (Sharpe 0.74; positive = its names lagged the market); long share 35%. Raw: long 8.26%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.31% | 0.35 | 0.31 |
| mid | 24% | 0.29% | 0.32 | 0.32 |
| high | 51% | 0.62% | 0.77 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.085% | 7.0% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.063% | 5.2% | 1951 |
| VVUS@2004-01-02 | VVUS | 0.062% | 5.1% | 628 |
| SM@2004-01-02 | SM | -0.056% | -4.6% | 2307 |
| CWEI@2004-01-02 |  | 0.056% | 4.6% | 1340 |
| PATK@2004-01-02 | PATK | -0.046% | -3.8% | 1491 |
| NAV@2004-01-02 |  | -0.046% | -3.8% | 2411 |
| X@2004-01-02 | X | -0.043% | -3.5% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.041% | 3.4% | 1868 |
| ZGNX@2010-11-23 | ZGNX | 0.041% | 3.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3065% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00165 | 172.2% | 0.2846% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00199 | 130.4% | 0.2590% | 2.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00307 | 81.4% | -0.2495% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00176 | 134.8% | 0.2377% | 2.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00206 | 103.9% | 0.2139% | 1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00214 | 92.7% | 0.1986% | 1.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00198 | 96.0% | -0.1903% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00229 | -81.2% | 0.1862% | 1.5% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00208 | 87.0% | 0.1809% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.10 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **23,886**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
