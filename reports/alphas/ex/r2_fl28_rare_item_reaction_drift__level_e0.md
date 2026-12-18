# r2_fl28_rare_item_reaction_drift__level_e0

FL28 rarity level: u - 0.5 summed over non-earnings 8-Ks (no reaction), u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; entered at t0 (no reaction is needed; 2.02 checked on t0-1 .. t0, dropped at t0+1 if one comes then), held sessions t0 .. t0+9.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 19% / -8% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.07% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.86 |
| residual Sharpe after momentum and reversal | 0.80 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.91 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 0.88 | 0.74 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.76 |
| Sharpe, gross, best-net half-life | 0.55 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.80** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.85 | 0.80 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.09 | 0.09 | 0.01 | -0.17 | 0.14 | 0.07 | 0.19 | 0.07 | -0.11 | -0.12 | 0.02 | -0.15 | 0.03 | 0.12 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 0.85 | -2.32% | 3.19% | 25.3% |
| 2 | -1.22 | 0.77 | -1.57% | 2.30% | 18.2% |
| 5 | -1.16 | 0.46 | -1.43% | 1.75% | 13.9% |
| 10 | -0.94 | 0.32 | -1.12% | 1.26% | 10.0% |
| 20 | -0.61 | 0.31 | -0.73% | 0.85% | 6.8% |
| 40 | -0.26 | 0.42 | -0.32% | 0.58% | 4.6% |
| 60 | -0.04 | 0.55 | -0.05% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | -0.01 | -0.03 | -0.06 | -0.06 | -0.06 | -0.05 | -0.06 | -0.08 | -0.09 | -0.04 | -0.00 | -0.01 | 0.00 | 0.01 | 0.03 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.63 | -2.68 | 0.63 | -2.68 | 0.14 | -0.61 |
| 2013 | 0.02 | 1.35 | -2.09 | 1.35 | -2.09 | 0.14 | -0.62 |
| 2014 | 0.39 | 1.01 | -2.29 | 1.01 | -2.29 | 0.09 | -0.60 |
| 2015 | -0.02 | 1.61 | -1.08 | 1.61 | -1.08 | 2.14 | 1.61 |
| 2016 | 0.06 | 0.75 | -1.83 | 0.75 | -1.83 | 0.39 | -0.20 |
| 2017 | -0.27 | 0.19 | -2.79 | 0.19 | -2.79 | -0.97 | -1.67 |
| 2018 | 0.19 | 0.58 | -2.04 | 0.58 | -2.04 | 1.86 | 1.24 |
| 2019 | 0.19 | 0.45 | -2.15 | 0.45 | -2.15 | -0.66 | -1.24 |
| 2020 | 0.02 | 0.51 | -1.31 | 0.51 | -1.31 | 0.92 | 0.42 |
| 2021 | 0.29 | 1.71 | -0.63 | 1.71 | -0.63 | 0.72 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 67% of the gross P&L (19% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.14% against 1.12%).
- Against the market: long side 0.34% a year (Sharpe 0.30), short side 0.80% (Sharpe 0.73; positive = its names lagged the market); long share 30%. Raw: long 8.19%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.40% | 0.47 | 0.30 |
| mid | 11% | 0.13% | 0.14 | 0.32 |
| high | 53% | 0.59% | 0.74 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.076% | -6.8% | 2307 |
| GME@2004-01-02 | GME | 0.062% | 5.5% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.052% | 4.7% | 1951 |
| AXSM@2015-11-19 | AXSM | -0.051% | -4.6% | 695 |
| VVUS@2004-01-02 | VVUS | 0.049% | 4.4% | 628 |
| NAV@2004-01-02 |  | -0.046% | -4.2% | 2411 |
| WFR@2004-01-02 | SUNE | 0.041% | 3.7% | 671 |
| X@2004-01-02 | X | -0.041% | -3.7% | 2517 |
| JBX@2004-01-02 | JACK | -0.040% | -3.5% | 2517 |
| GEB@2004-01-02 | INO | -0.039% | -3.5% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 230.9% | -0.3032% | -2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2537% | 2.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00295 | 81.4% | -0.2404% | -2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00187 | 96.0% | -0.1797% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00218 | -81.2% | 0.1773% | 1.6% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00192 | -85.4% | 0.1638% | 1.5% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00177 | 92.7% | 0.1637% | 1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00180 | 87.7% | 0.1575% | 1.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00214 | 71.5% | -0.1531% | -1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00176 | 86.9% | -0.1525% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.06 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **23,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
